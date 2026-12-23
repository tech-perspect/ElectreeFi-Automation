"""
Device Lab API
==============
Server side of the Device Node model used for REAL Appium execution on physical
Android / iOS devices.

A *Device Node* is any machine (the Linux server itself or a QA Windows PC) that has
phones attached over USB / Wi-Fi ADB / go-ios and runs `Appium/device_agent/agent.py`.
The agent POLLS this server (outbound HTTPS only), so nodes behind NAT work.

Agent endpoints  (header  X-Agent-Token: <node_id>.<secret>)
    POST /api/agent/heartbeat                -> report devices, receive pending commands
    POST /api/agent/commands/<id>/result     -> report command outcome
    POST /api/agent/jobs/next                -> claim next queued job for this node
    POST /api/agent/jobs/<id>/log            -> append live log chunk (response carries abort flag)
    POST /api/agent/jobs/<id>/result         -> upload results.json (+ junit.xml, shots.zip)

Admin endpoints (Admin / Super Admin only)
    GET/POST /api/admin/device-nodes, DELETE /api/admin/device-nodes/<id>
    POST     /api/admin/device-nodes/<id>/rotate-token
    GET      /api/admin/devices
    POST     /api/admin/devices/command
    GET      /api/admin/device-commands/<id>

Scoped endpoint (any logged-in user)
    GET /api/devices/available?platform=android|ios
"""

import io
import ipaddress
import json
import re
import secrets
import zipfile
from datetime import datetime, timedelta
from pathlib import Path

from flask import Blueprint, request, jsonify, current_app
from werkzeug.security import generate_password_hash, check_password_hash

try:
    import db_manager
    import auth_service
except Exception:  # pragma: no cover
    from utils import db_manager, auth_service

device_bp = Blueprint("device_lab", __name__)

NODE_OFFLINE_AFTER_SEC = 60          # node considered offline when no heartbeat for this long
ALLOWED_COMMANDS = {
    "android_usb_to_wifi", "android_wifi_pair", "android_wifi_connect",
    "android_disconnect", "android_stay_awake", "ios_prepare", "refresh",
}
MAX_LOG_CHARS = 2_000_000            # cap stored log per job


def _now():
    return datetime.now().isoformat(timespec="seconds")


def _reports_dir() -> Path:
    return Path(current_app.config["REPORTS_DIR"]).resolve()


def _is_node_online(last_seen_iso):
    if not last_seen_iso:
        return False
    try:
        return datetime.now() - datetime.fromisoformat(last_seen_iso) < timedelta(seconds=NODE_OFFLINE_AFTER_SEC)
    except Exception:
        return False


# ------------------------------------------------------------------------------
# Agent authentication
# ------------------------------------------------------------------------------
_agent_version_cache = {"mtime": None, "version": None}


def _latest_agent_version():
    """AGENT_VERSION of the agent.py deployed with this Cockpit (nodes auto-update to it)."""
    p = Path(__file__).resolve().parent.parent.parent / "Appium" / "device_agent" / "agent.py"
    try:
        mtime = p.stat().st_mtime
        if _agent_version_cache["mtime"] != mtime:
            import re as _re
            m = _re.search(r'^AGENT_VERSION\s*=\s*"([\d.]+)"', p.read_text(encoding="utf-8"), _re.M)
            _agent_version_cache.update(mtime=mtime, version=m.group(1) if m else None)
        return _agent_version_cache["version"]
    except Exception:
        return None


def _authenticate_agent():
    """Returns node row dict for a valid X-Agent-Token, else None."""
    token = request.headers.get("X-Agent-Token", "")
    if "." not in token:
        return None
    node_id, _, secret = token.partition(".")
    if not node_id.isdigit() or not secret:
        return None
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT * FROM device_nodes WHERE id = ? AND is_active = 1", (int(node_id),)).fetchone()
    finally:
        conn.close()
    if not row or not check_password_hash(row["token_hash"], secret):
        return None
    return dict(row)


def _agent_required(f):
    from functools import wraps

    @wraps(f)
    def wrapper(*args, **kwargs):
        node = _authenticate_agent()
        if not node:
            return jsonify({"success": False, "error": "Invalid or missing agent token."}), 401
        return f(node, *args, **kwargs)
    return wrapper


# ------------------------------------------------------------------------------
# Agent: heartbeat + commands
# ------------------------------------------------------------------------------
@device_bp.route("/api/agent/heartbeat", methods=["POST"])
@_agent_required
def agent_heartbeat(node):
    data = request.get_json(silent=True) or {}
    now = _now()
    reported = data.get("devices") or []
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    try:
        c.execute("""UPDATE device_nodes SET last_seen_at = ?, host_os = ?, appium_status = ?, agent_version = ?
                     WHERE id = ?""",
                  (now, str(data.get("host_os", ""))[:60], str(data.get("appium_status", "unknown"))[:30],
                   str(data.get("agent_version", ""))[:60], node["id"]))

        busy_ids = {r["device_id"] for r in c.execute(
            "SELECT device_id FROM device_jobs WHERE node_id = ? AND status IN ('running','abort_requested')",
            (node["id"],)).fetchall()}

        seen_udids = set()
        for d in reported:
            udid = str(d.get("udid") or "").strip()[:120]
            platform = str(d.get("platform") or "").lower()
            if not udid or platform not in ("android", "ios", "web"):
                continue
            seen_udids.add(udid)
            c.execute("""INSERT INTO devices (node_id, udid, platform, model, os_version, connection, status, last_seen_at)
                         VALUES (?, ?, ?, ?, ?, ?, 'online', ?)
                         ON CONFLICT(node_id, udid) DO UPDATE SET
                           platform = excluded.platform, model = excluded.model, os_version = excluded.os_version,
                           connection = excluded.connection, last_seen_at = excluded.last_seen_at""",
                      (node["id"], udid, platform, str(d.get("model") or "")[:120], str(d.get("os_version") or "")[:40],
                       str(d.get("connection") or "usb")[:10], now))
            dev_id = c.execute("SELECT id FROM devices WHERE node_id = ? AND udid = ?", (node["id"], udid)).fetchone()["id"]
            batt = d.get("battery_level")
            c.execute("UPDATE devices SET battery_level = ?, charging = ?, screen = ?, wda_status = ? WHERE id = ?",
                      (int(batt) if isinstance(batt, (int, float)) and 0 <= batt <= 100 else None,
                       None if d.get("charging") is None else (1 if d.get("charging") else 0),
                       str(d.get("screen"))[:10] if d.get("screen") else None,
                       str(d.get("wda"))[:20] if platform == "ios" and d.get("wda") else None, dev_id))
            c.execute("UPDATE devices SET status = ? WHERE id = ?", ("busy" if dev_id in busy_ids else "online", dev_id))

        # Everything this node did not report is offline
        for r in c.execute("SELECT id, udid FROM devices WHERE node_id = ?", (node["id"],)).fetchall():
            if r["udid"] not in seen_udids:
                c.execute("UPDATE devices SET status = 'offline' WHERE id = ?", (r["id"],))

        # Hand out pending commands
        cmds = [dict(r) for r in c.execute(
            "SELECT id, type, device_udid, args_json FROM device_commands WHERE node_id = ? AND status = 'pending' ORDER BY id",
            (node["id"],)).fetchall()]
        for cmd in cmds:
            c.execute("UPDATE device_commands SET status = 'sent' WHERE id = ?", (cmd["id"],))
            cmd["args"] = json.loads(cmd.pop("args_json") or "{}")
        conn.commit()
    finally:
        conn.close()
    return jsonify({"success": True, "commands": cmds, "server_time": now,
                    "latest_agent_version": _latest_agent_version()})


@device_bp.route("/api/agent/commands/<int:cmd_id>/result", methods=["POST"])
@_agent_required
def agent_command_result(node, cmd_id):
    data = request.get_json(silent=True) or {}
    status = "done" if data.get("ok") else "failed"
    conn = db_manager.get_db_connection()
    try:
        conn.execute("""UPDATE device_commands SET status = ?, result_json = ?, finished_at = ?
                        WHERE id = ? AND node_id = ?""",
                     (status, json.dumps(data)[:20000], _now(), cmd_id, node["id"]))
        conn.commit()
    finally:
        conn.close()
    return jsonify({"success": True})


# ------------------------------------------------------------------------------
# Agent: jobs
# ------------------------------------------------------------------------------
@device_bp.route("/api/agent/jobs/next", methods=["POST"])
@_agent_required
def agent_next_job(node):
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    try:
        c.execute("BEGIN IMMEDIATE")
        row = c.execute("""
            SELECT j.*, d.udid, d.unlock_pin FROM device_jobs j JOIN devices d ON d.id = j.device_id
            WHERE j.node_id = ? AND j.status = 'queued'
              AND NOT EXISTS (SELECT 1 FROM device_jobs r WHERE r.device_id = j.device_id
                              AND r.status IN ('running','abort_requested'))
            ORDER BY j.id LIMIT 1""", (node["id"],)).fetchone()
        if not row:
            conn.commit()
            return jsonify({"success": True, "job": None})
        c.execute("UPDATE device_jobs SET status = 'running', started_at = ? WHERE id = ?", (_now(), row["id"]))
        c.execute("UPDATE devices SET status = 'busy' WHERE id = ?", (row["device_id"],))
        conn.commit()
        payload = json.loads(row["payload_json"])
        if payload.get("kind") == "robot":
            # the agent gets the login variables once; the stored copy keeps no password
            stored = dict(payload)
            stored["variables"] = [v if not v.split(":", 1)[0].upper().endswith("PASSWORD") else v.split(":", 1)[0] + ":***"
                                   for v in payload.get("variables", [])]
            c.execute("UPDATE device_jobs SET payload_json = ? WHERE id = ?", (json.dumps(stored), row["id"]))
            conn.commit()
        payload.update({"job_id": row["id"], "run_id": row["run_id"], "platform": row["platform"], "udid": row["udid"]})
        if row["unlock_pin"]:
            payload.setdefault("env", {})["DEVICE_UNLOCK_PIN"] = row["unlock_pin"]
        return jsonify({"success": True, "job": payload})
    finally:
        conn.close()


@device_bp.route("/api/agent/jobs/<int:job_id>/bundle.zip", methods=["GET"])
@_agent_required
def agent_job_bundle(node, job_id):
    """Robot code for a headed web job (built by execution_engine for this job only)."""
    from flask import send_file
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT payload_json, status FROM device_jobs WHERE id = ? AND node_id = ? AND platform = 'web'",
                           (job_id, node["id"])).fetchone()
    finally:
        conn.close()
    if not row or row["status"] not in ("running", "abort_requested"):
        return jsonify({"success": False, "error": "Unknown or finished job"}), 404
    name = Path(json.loads(row["payload_json"]).get("bundle", "")).name
    bdir = (Path(current_app.config.get("AUTOMATION_DIR") or _reports_dir().parent) / ".agent_bundles").resolve()
    path = (bdir / name).resolve()
    if not name or not path.is_relative_to(bdir) or not path.is_file():
        return jsonify({"success": False, "error": "Bundle not found"}), 404
    return send_file(str(path), mimetype="application/zip", as_attachment=True, download_name="bundle.zip")


@device_bp.route("/api/agent/jobs/<int:job_id>/log", methods=["POST"])
@_agent_required
def agent_job_log(node, job_id):
    data = request.get_json(silent=True) or {}
    chunk = str(data.get("text", ""))[:200_000]
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT status, length(log_text) AS n FROM device_jobs WHERE id = ? AND node_id = ?",
                           (job_id, node["id"])).fetchone()
        if not row:
            return jsonify({"success": False, "error": "Unknown job"}), 404
        if chunk and (row["n"] or 0) < MAX_LOG_CHARS:
            conn.execute("UPDATE device_jobs SET log_text = COALESCE(log_text,'') || ? WHERE id = ?", (chunk, job_id))
            conn.commit()
        return jsonify({"success": True, "abort": row["status"] == "abort_requested"})
    finally:
        conn.close()


@device_bp.route("/api/agent/jobs/<int:job_id>/result", methods=["POST"])
@_agent_required
def agent_job_result(node, job_id):
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT * FROM device_jobs WHERE id = ? AND node_id = ?", (job_id, node["id"])).fetchone()
        if not row:
            return jsonify({"success": False, "error": "Unknown job"}), 404
        payload = json.loads(row["payload_json"])

        # Resolve and confine the artifact folder to Reports/<Client>/<DDMMYYYY_HHMMSS>/appium_<platform>
        # (web jobs: the robot_NN_<suite> folder the engine reads output.xml from)
        reports_root = _reports_dir()
        if row["platform"] == "web":
            return _web_job_result(conn, row, payload, reports_root)
        target = (reports_root / payload.get("report_folder", "") / f"appium_{row['platform']}").resolve()
        if not target.is_relative_to(reports_root):
            return jsonify({"success": False, "error": "Invalid report folder"}), 400
        target.mkdir(parents=True, exist_ok=True)

        results_raw = request.form.get("results") or (request.files["results"].read().decode("utf-8")
                                                        if "results" in request.files else "{}")
        try:
            results = json.loads(results_raw)
        except Exception:
            results = {"error": "Malformed results.json", "tests": []}

        if "junit" in request.files:
            (target / "junit.xml").write_bytes(request.files["junit"].read()[:20_000_000])

        if "shots" in request.files:
            with zipfile.ZipFile(io.BytesIO(request.files["shots"].read())) as zf:
                for member in zf.infolist():
                    name = Path(member.filename).name          # flatten, no directories / traversal
                    if member.is_dir() or not name.lower().endswith((".png", ".jpg", ".jpeg")):
                        continue
                    if member.file_size > 15_000_000:
                        continue
                    (target / name).write_bytes(zf.read(member))

        final_status = "failed" if results.get("error") and not results.get("tests") else "done"
        if row["status"] == "abort_requested":
            final_status = "aborted"
        conn.execute("""UPDATE device_jobs SET status = ?, result_json = ?, error = ?, finished_at = ? WHERE id = ?""",
                     (final_status, json.dumps(results), results.get("error"), _now(), job_id))
        conn.execute("UPDATE devices SET status = 'online' WHERE id = ? AND status = 'busy'", (row["device_id"],))
        conn.commit()
        return jsonify({"success": True, "status": final_status})
    finally:
        conn.close()


_WEB_ARTIFACT_EXT = (".xml", ".html", ".png", ".jpg", ".jpeg")


def _web_job_result(conn, row, payload, reports_root):
    target = (reports_root / payload.get("report_folder", "")).resolve()
    if not target.is_relative_to(reports_root) or target == reports_root:
        return jsonify({"success": False, "error": "Invalid report folder"}), 400
    target.mkdir(parents=True, exist_ok=True)
    try:
        results = json.loads(request.form.get("results") or "{}")
    except Exception:
        results = {"error": "Malformed results"}
    got_xml = False
    if "artifacts" in request.files:
        with zipfile.ZipFile(io.BytesIO(request.files["artifacts"].read())) as zf:
            for member in zf.infolist():
                name = Path(member.filename).name
                if member.is_dir() or not name.lower().endswith(_WEB_ARTIFACT_EXT) or member.file_size > 60_000_000:
                    continue
                (target / name).write_bytes(zf.read(member))
                got_xml = got_xml or name == "output.xml"
    ledger = request.form.get("ledger")
    if ledger and len(ledger) < 2_000_000:
        results["ledger"] = ledger
    tickets = request.form.get("support_tickets")       # E2E runs: test tickets created on the PC
    if tickets and len(tickets) < 2_000_000:
        results["support_tickets"] = tickets
    final_status = "done" if got_xml else "failed"
    if not got_xml and not results.get("error"):
        results["error"] = "The PC produced no output.xml (see log)"
    if row["status"] == "abort_requested":
        final_status = "aborted"
    conn.execute("UPDATE device_jobs SET status = ?, result_json = ?, error = ?, finished_at = ? WHERE id = ?",
                 (final_status, json.dumps(results), results.get("error"), _now(), row["id"]))
    conn.execute("UPDATE devices SET status = 'online' WHERE id = ? AND status = 'busy'", (row["device_id"],))
    conn.commit()
    return jsonify({"success": True, "status": final_status})


# ------------------------------------------------------------------------------
# Admin: nodes, devices, commands
# ------------------------------------------------------------------------------
def _new_token(node_id):
    secret = secrets.token_urlsafe(32)
    return f"{node_id}.{secret}", generate_password_hash(secret, method="pbkdf2:sha256:600000")


@device_bp.route("/api/admin/device-nodes", methods=["GET"])
@auth_service.super_admin_required
def list_nodes():
    conn = db_manager.get_db_connection()
    try:
        nodes = [dict(r) for r in conn.execute(
            "SELECT n.id, n.name, n.host_os, n.appium_status, n.agent_version, n.last_seen_at, n.is_active, n.created_by, "
            "n.created_at, n.owner_user_id, u.name AS owner_name FROM device_nodes n "
            "LEFT JOIN users u ON u.id = n.owner_user_id ORDER BY n.id").fetchall()]
        for n in nodes:
            n["online"] = _is_node_online(n["last_seen_at"])
            n["device_count"] = conn.execute("SELECT COUNT(*) FROM devices WHERE node_id = ? AND status != 'offline'",
                                             (n["id"],)).fetchone()[0]
    finally:
        conn.close()
    return jsonify({"success": True, "nodes": nodes})


@device_bp.route("/api/admin/device-nodes", methods=["POST"])
@auth_service.super_admin_required
def create_node():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()[:60]
    if not name:
        return jsonify({"success": False, "error": "Node name is required."}), 400
    user = auth_service.get_current_user()
    raw_owner = data.get("owner_user_id")
    owner_id = int(raw_owner) if str(raw_owner or "").isdigit() else user["id"]
    conn = db_manager.get_db_connection()
    try:
        if not conn.execute("SELECT 1 FROM users WHERE id = ?", (owner_id,)).fetchone():
            return jsonify({"success": False, "error": "Owner user not found."}), 400
        if conn.execute("SELECT 1 FROM device_nodes WHERE name = ?", (name,)).fetchone():
            return jsonify({"success": False, "error": "A node with this name already exists."}), 409
        cur = conn.execute("INSERT INTO device_nodes (name, token_hash, created_by, created_at, owner_user_id) "
                           "VALUES (?, '', ?, ?, ?)", (name, user.get("email"), _now(), owner_id))
        node_id = cur.lastrowid
        token, token_hash = _new_token(node_id)
        conn.execute("UPDATE device_nodes SET token_hash = ? WHERE id = ?", (token_hash, node_id))
        conn.commit()
    finally:
        conn.close()
    db_manager.log_audit("DEVICE_NODE_CREATED", user=user, entity_type="device_node", entity_id=str(node_id),
                         details=f"Device node '{name}' registered", ip_address=request.remote_addr)
    return jsonify({"success": True, "node_id": node_id, "token": token,
                    "note": "Copy this token now. It is shown only once."})


@device_bp.route("/api/admin/device-nodes/<int:node_id>/rotate-token", methods=["POST"])
@auth_service.super_admin_required
def rotate_node_token(node_id):
    token, token_hash = _new_token(node_id)
    conn = db_manager.get_db_connection()
    try:
        cur = conn.execute("UPDATE device_nodes SET token_hash = ? WHERE id = ?", (token_hash, node_id))
        conn.commit()
        if cur.rowcount == 0:
            return jsonify({"success": False, "error": "Node not found."}), 404
    finally:
        conn.close()
    db_manager.log_audit("DEVICE_NODE_TOKEN_ROTATED", user=auth_service.get_current_user(), entity_type="device_node",
                         entity_id=str(node_id), ip_address=request.remote_addr)
    return jsonify({"success": True, "token": token})


@device_bp.route("/api/admin/device-nodes/<int:node_id>", methods=["DELETE"])
@auth_service.super_admin_required
def delete_node(node_id):
    conn = db_manager.get_db_connection()
    try:
        conn.execute("DELETE FROM device_nodes WHERE id = ?", (node_id,))
        conn.commit()
    finally:
        conn.close()
    db_manager.log_audit("DEVICE_NODE_DELETED", user=auth_service.get_current_user(), entity_type="device_node",
                         entity_id=str(node_id), ip_address=request.remote_addr)
    return jsonify({"success": True})


def device_owned_by(device_id, user_id):
    """True when the device sits on a Device Agent node (PC) that belongs to this user."""
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT n.owner_user_id FROM devices d JOIN device_nodes n ON n.id = d.node_id "
                           "WHERE d.id = ?", (device_id,)).fetchone()
    finally:
        conn.close()
    return bool(row) and row["owner_user_id"] == user_id


def _list_devices(platform=None, only_online=False, owner_user_id=None):
    conn = db_manager.get_db_connection()
    try:
        q = """SELECT d.*, n.name AS node_name, n.last_seen_at AS node_last_seen, n.appium_status,
                      n.owner_user_id, u.name AS owner_name
               FROM devices d JOIN device_nodes n ON n.id = d.node_id
               LEFT JOIN users u ON u.id = n.owner_user_id WHERE n.is_active = 1"""
        params = []
        if owner_user_id is not None:
            q += " AND n.owner_user_id = ?"
            params.append(owner_user_id)
        if platform:
            q += " AND d.platform = ?"
            params.append(platform)
        q += " ORDER BY n.name, d.platform, d.model"
        rows = [dict(r) for r in conn.execute(q, params).fetchall()]
    finally:
        conn.close()
    for r in rows:
        r["has_pin"] = bool(r.pop("unlock_pin", None))       # never expose the PIN itself
        if not _is_node_online(r["node_last_seen"]):
            r["status"] = "offline"
    if only_online:
        rows = [r for r in rows if r["status"] in ("online", "busy")]
    return rows


@device_bp.route("/api/admin/devices", methods=["GET"])
@auth_service.super_admin_required
def admin_list_devices():
    return jsonify({"success": True, "devices": _list_devices()})


@device_bp.route("/api/devices/available", methods=["GET"])
@auth_service.login_required
def available_devices():
    platform = (request.args.get("platform") or "").lower() or None
    # everyone (admins included) is offered only the PCs / phones on their own Device Agent
    devs = _list_devices(platform=platform, only_online=True, owner_user_id=auth_service.get_current_user()["id"])
    return jsonify({"success": True, "devices": [
        {"id": d["id"], "label": (f"{d['model'] or 'Chrome'} on PC '{d['node_name']}'" if d["platform"] == "web" else
                                  f"{d['model'] or d['udid']} ({d['platform']}, {d['connection']}) @ {d['node_name']}"),
         "platform": d["platform"], "status": d["status"], "node_name": d["node_name"]} for d in devs]})


@device_bp.route("/api/my/device-node", methods=["POST"])
@auth_service.login_required
def my_device_node():
    """Self-service for any signed-in user: registers their own PC as a Device Agent node (or issues a
    fresh token for the node they already own, which disconnects the old agent). Only this user is
    offered that PC's Chrome and phones in the Orchestrator."""
    user = auth_service.get_current_user()
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT id, name FROM device_nodes WHERE owner_user_id = ? ORDER BY id LIMIT 1",
                           (user["id"],)).fetchone()
        if row:
            node_id, name = row["id"], row["name"]
            created = False
        else:
            base = re.sub(r"[^a-z0-9]+", "-", str(user.get("name") or user.get("email") or "user").lower()).strip("-")[:40]
            name, n = f"{base or 'user'}-pc", 2
            while conn.execute("SELECT 1 FROM device_nodes WHERE name = ?", (name,)).fetchone():
                name, n = f"{base}-pc{n}", n + 1
            cur = conn.execute("INSERT INTO device_nodes (name, token_hash, created_by, created_at, owner_user_id) "
                               "VALUES (?, '', ?, ?, ?)", (name, user.get("email"), _now(), user["id"]))
            node_id, created = cur.lastrowid, True
        token, token_hash = _new_token(node_id)
        conn.execute("UPDATE device_nodes SET token_hash = ?, is_active = 1 WHERE id = ?", (token_hash, node_id))
        conn.commit()
    finally:
        conn.close()
    db_manager.log_audit("DEVICE_NODE_CREATED" if created else "DEVICE_NODE_TOKEN_ROTATED", user=user,
                         entity_type="device_node", entity_id=str(node_id),
                         details=f"Own PC node '{name}' {'registered' if created else 'new token issued'}",
                         ip_address=request.remote_addr)
    return jsonify({"success": True, "node_id": node_id, "name": name, "token": token, "created": created,
                    "note": "Copy this token now. It is shown only once."})


@device_bp.route("/api/admin/devices/<int:device_id>", methods=["DELETE"])
@auth_service.super_admin_required
def delete_device(device_id):
    """Removes a phone row completely (and its job history). If the phone is still plugged into an
    online node, the next heartbeat adds it back as a fresh row (new id, no PIN)."""
    conn = db_manager.get_db_connection()
    try:
        dev = conn.execute("SELECT d.id, d.model, d.udid, d.connection, n.name AS node_name FROM devices d "
                           "JOIN device_nodes n ON n.id = d.node_id WHERE d.id = ?", (device_id,)).fetchone()
        if not dev:
            return jsonify({"success": False, "error": "Device not found."}), 404
        busy = conn.execute("SELECT COUNT(*) FROM device_jobs WHERE device_id = ? AND status IN "
                            "('queued', 'running', 'abort_requested')", (device_id,)).fetchone()[0]
        if busy:
            return jsonify({"success": False, "error": "This phone has a test run in progress. Abort it or wait, then remove."}), 409
        conn.execute("UPDATE cron_jobs SET device_id = NULL WHERE device_id = ?", (device_id,))
        conn.execute("DELETE FROM devices WHERE id = ?", (device_id,))
        conn.commit()
    finally:
        conn.close()
    db_manager.log_audit("DEVICE_REMOVED", user=auth_service.get_current_user(), entity_type="device",
                         entity_id=str(device_id), ip_address=request.remote_addr,
                         details=f"{dev['model'] or dev['udid']} ({dev['connection']}) on {dev['node_name']}")
    return jsonify({"success": True})


@device_bp.route("/api/admin/devices/<int:device_id>/settings", methods=["POST"])
@auth_service.super_admin_required
def save_device_settings(device_id):
    """Per-phone settings. Currently: unlock_pin (4-8 digits, empty = remove)."""
    data = request.get_json(silent=True) or {}
    pin = str(data.get("unlock_pin") or "").strip()
    if pin and not (pin.isdigit() and 4 <= len(pin) <= 8):
        return jsonify({"success": False, "error": "The PIN must be 4 to 8 digits."}), 400
    conn = db_manager.get_db_connection()
    try:
        cur = conn.execute("UPDATE devices SET unlock_pin = ? WHERE id = ?", (pin or None, device_id))
        conn.commit()
        if cur.rowcount == 0:
            return jsonify({"success": False, "error": "Device not found."}), 404
    finally:
        conn.close()
    db_manager.log_audit("DEVICE_PIN_UPDATED" if pin else "DEVICE_PIN_REMOVED", user=auth_service.get_current_user(),
                         entity_type="device", entity_id=str(device_id), ip_address=request.remote_addr)
    return jsonify({"success": True, "has_pin": bool(pin)})


@device_bp.route("/api/admin/devices/command", methods=["POST"])
@auth_service.super_admin_required
def queue_device_command():
    data = request.get_json(silent=True) or {}
    cmd_type = str(data.get("type", ""))
    node_id = data.get("node_id")
    if cmd_type not in ALLOWED_COMMANDS or not isinstance(node_id, int):
        return jsonify({"success": False, "error": "Invalid command or node."}), 400
    args = data.get("args") or {}
    # whitelist + basic validation of args (they become adb/go-ios argv on the node, never a shell string)
    clean = {}
    for k in ("ip", "port", "pair_port", "code"):
        if k in args and args[k] not in (None, ""):
            v = str(args[k]).strip()
            if k == "ip":
                try:
                    ipaddress.IPv4Address(v)
                except ValueError:
                    return jsonify({"success": False, "error": "Invalid IP address."}), 400
            if k in ("port", "pair_port") and not (v.isdigit() and 1 <= int(v) <= 65535):
                return jsonify({"success": False, "error": f"Invalid {k}."}), 400
            if k == "code" and not (v.isdigit() and 6 <= len(v) <= 8):
                return jsonify({"success": False, "error": "Pairing code must be 6 digits."}), 400
            clean[k] = v
    user = auth_service.get_current_user()
    conn = db_manager.get_db_connection()
    try:
        if not conn.execute("SELECT 1 FROM device_nodes WHERE id = ?", (node_id,)).fetchone():
            return jsonify({"success": False, "error": "Node not found."}), 404
        if cmd_type == "android_stay_awake" and data.get("udid"):
            row = conn.execute("SELECT unlock_pin FROM devices WHERE node_id = ? AND udid = ?",
                               (node_id, str(data["udid"]))).fetchone()
            if row and row["unlock_pin"]:
                clean["pin"] = row["unlock_pin"]
        cur = conn.execute("""INSERT INTO device_commands (node_id, device_udid, type, args_json, created_by, created_at)
                              VALUES (?, ?, ?, ?, ?, ?)""",
                           (node_id, str(data.get("udid") or "")[:120] or None, cmd_type, json.dumps(clean),
                            user.get("email"), _now()))
        conn.commit()
        cmd_id = cur.lastrowid
    finally:
        conn.close()
    db_manager.log_audit("DEVICE_COMMAND_QUEUED", user=user, entity_type="device_command", entity_id=str(cmd_id),
                         details=f"{cmd_type} on node {node_id}", ip_address=request.remote_addr)
    return jsonify({"success": True, "command_id": cmd_id})


@device_bp.route("/api/admin/device-commands/<int:cmd_id>", methods=["GET"])
@auth_service.super_admin_required
def get_device_command(cmd_id):
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT * FROM device_commands WHERE id = ?", (cmd_id,)).fetchone()
    finally:
        conn.close()
    if not row:
        return jsonify({"success": False, "error": "Not found"}), 404
    d = dict(row)
    d["result"] = json.loads(d.pop("result_json") or "null")
    return jsonify({"success": True, "command": d})


# ------------------------------------------------------------------------------
# One-click node setup: public setup script + token-protected agent code bundle
# ------------------------------------------------------------------------------
_APPIUM_DIR = Path(__file__).resolve().parent.parent.parent / "Appium"
_BUNDLE_DIRS = ["config", "utils", "pages", "tests", "device_agent", "tools"]
_BUNDLE_FILES = ["pytest.ini", "requirements.txt", "docs/DEVICE_LAB_SETUP.md"]
_BUNDLE_SKIP_DIRS = {"__pycache__", ".pytest_cache", ".agent_runs", "archive_drafts", "live"}


@device_bp.route("/device-agent/setup.ps1", methods=["GET"])
def device_agent_setup_script():
    """Windows node installer (no secrets inside; the token is passed by the downloaded .bat)."""
    p = _APPIUM_DIR / "device_agent" / "setup.ps1"
    if not p.exists():
        return jsonify({"success": False, "error": "setup.ps1 not deployed"}), 404
    from flask import Response
    return Response(p.read_text(encoding="utf-8"), mimetype="text/plain; charset=utf-8")


@device_bp.route("/api/admin/device-nodes/setup-file", methods=["POST"])
@auth_service.login_required   # team members download it for their own PC (the file only holds the token they pass)
def device_node_setup_file():
    """The Windows setup .bat for a node, built here and sent as a download (form POST).

    It used to be assembled by JavaScript in the page; antivirus heuristics (Kaspersky HEUR:Trojan.Script.Generic)
    then flagged the whole Cockpit page because its script contained a PowerShell download-and-run command."""
    import re as _re
    from flask import Response
    name = _re.sub(r"[^A-Za-z0-9 _.\-]", "", request.form.get("name") or "").strip()[:60] or "Device-Node"
    token = _re.sub(r"[^A-Za-z0-9_.\-]", "", request.form.get("token") or "")[:200]
    origin = (request.form.get("origin") or "").strip().rstrip("/")
    if not token:
        return jsonify({"success": False, "error": "Token missing. Click Add Node (or New token) first."}), 400
    if not _re.fullmatch(r"https?://[A-Za-z0-9.\-]+(:\d{1,5})?", origin):
        return jsonify({"success": False, "error": "Invalid Cockpit address."}), 400
    ps = ("$ErrorActionPreference='Stop'; [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; "
          "$f=Join-Path $env:TEMP 'electreefi-node-setup.ps1'; "
          f"Invoke-WebRequest -UseBasicParsing '{origin}/device-agent/setup.ps1' -OutFile $f; "
          f"& $f -Cockpit '{origin}' -Token '{token}' -Name '{name}'")
    bat = "\r\n".join([
        "@echo off",
        "title ElectreeFi Device Node Setup",
        f'echo Setting up this PC as ElectreeFi device node "{name}" ...',
        "echo Keep this window open until it says Done.",
        f'powershell -NoProfile -ExecutionPolicy Bypass -Command "{ps}"',
        "pause",
    ]) + "\r\n"
    fname = "ElectreeFi-Node-Setup-" + _re.sub(r"\s+", "-", name) + ".bat"
    db_manager.log_audit("DEVICE_NODE_SETUP_FILE", user=auth_service.get_current_user(), entity_type="device_node",
                         entity_id=name, details="setup file downloaded", ip_address=request.remote_addr)
    return Response(bat, mimetype="application/octet-stream",
                    headers={"Content-Disposition": f'attachment; filename="{fname}"', "Cache-Control": "no-store"})


@device_bp.route("/api/agent/bundle.zip", methods=["GET"])
def device_agent_bundle():
    """Agent + Appium test code for a node. Requires a valid node token or an admin session."""
    if not _authenticate_agent():
        user = auth_service.get_current_user()
        if not (user and auth_service.is_admin_role(user)):
            return jsonify({"success": False, "error": "Valid agent token required."}), 401
    from flask import send_file
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for d in _BUNDLE_DIRS:
            base = _APPIUM_DIR / d
            if not base.exists():
                continue
            for f in base.rglob("*"):
                rel_parts = f.relative_to(_APPIUM_DIR).parts
                if not f.is_file() or _BUNDLE_SKIP_DIRS.intersection(rel_parts):
                    continue
                if f.name == ".env" or f.suffix in (".pyc", ".log", ".png", ".apk", ".ipa", ".zip"):
                    continue
                if rel_parts[0] == "tools" and (len(rel_parts) != 2 or f.suffix != ".py"):
                    continue    # only top-level helper scripts (no go-ios/wda binaries, no venvs)
                if f.stat().st_size > 5 * 1024 * 1024:
                    continue
                zf.write(f, "/".join(rel_parts))
        for rel in _BUNDLE_FILES:
            f = _APPIUM_DIR / rel
            if f.exists():
                zf.write(f, rel)
    buf.seek(0)
    return send_file(buf, mimetype="application/zip", as_attachment=True, download_name="electreefi-device-agent.zip")


@device_bp.route("/api/agent/tools/go-ios", methods=["GET"])
def device_agent_go_ios():
    """go-ios binary (iPhone support) for Windows nodes; downloaded once by the agent, not part of the bundle."""
    if not _authenticate_agent():
        return jsonify({"success": False, "error": "Valid agent token required."}), 401
    f = _APPIUM_DIR / "tools" / "go-ios" / "ios.exe"
    if not f.is_file():
        return jsonify({"success": False, "error": "go-ios is not deployed on the Cockpit."}), 404
    from flask import send_file
    return send_file(f, mimetype="application/octet-stream", as_attachment=True, download_name="ios.exe")


@device_bp.route("/api/admin/test-cases/sync-appium", methods=["POST"])
@auth_service.super_admin_required
def sync_appium_catalog():
    """Re-builds the Charge_IN Appium catalog from the real pytest code (?dry_run=1 to preview)."""
    try:
        from appium_catalog_sync import sync
    except Exception:
        from utils.appium_catalog_sync import sync
    user = auth_service.get_current_user()
    dry = str(request.args.get("dry_run", "")).lower() in ("1", "true", "yes")
    try:
        summary = sync(dry_run=dry, actor=user.get("email", "admin"))
    except Exception as e:
        return jsonify({"success": False, "error": str(e)[:2000]}), 500
    summary.pop("sample", None)
    return jsonify({"success": True, "summary": summary})


# ------------------------------------------------------------------------------
# Helpers used by execution_engine (server side, no HTTP)
# ------------------------------------------------------------------------------
def get_device(device_id):
    rows = [d for d in _list_devices() if d["id"] == device_id]
    return rows[0] if rows else None
