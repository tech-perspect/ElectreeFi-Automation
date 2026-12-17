"""
Pre-requisite Test Data
=======================
The logins every run depends on, kept per client (project) and platform:

    web      -> portal URL, user id, password, 2FA flag   (Robot Framework, Web CMS)
    android  -> login mobile number + login PIN           (Appium, Android app)
    ios      -> login mobile number + login PIN           (Appium, iOS app)

Stored in the `test_data_profiles` table. Rows are seeded once from test_env_config.json and
every save is mirrored back into that file, so the legacy runners (Robot `config/clients.py`,
the old cockpit) keep seeing the same values.

The Execution Orchestrator shows this data and the user must confirm it before each run;
`execution_engine` injects it into Robot (--variable) and into the device job env (Appium).

Endpoints (logged-in users with access to the client):
    GET  /api/test-data?project_key=<key>                 -> profiles, secrets masked
    POST /api/test-data/reveal  {project_key, platform}   -> secrets in clear (audited)
    POST /api/test-data         {project_key, platform, data}  -> update (blank secret = keep)
"""
import json
import re
from datetime import datetime
from pathlib import Path

from flask import Blueprint, request, jsonify

try:
    import db_manager
    import auth_service
except Exception:  # pragma: no cover
    from utils import db_manager, auth_service

test_data_bp = Blueprint("test_data_bp", __name__)

PLATFORMS = ("web", "android", "ios")

# (key, label, secret, required, hint)
SCHEMA = {
    "web": [
        ("url", "Portal URL", False, True, "https://..."),
        ("user_id", "User ID", False, True, "CMS login id"),
        ("password", "Password", True, True, ""),
        ("two_factor_auth", "2FA enabled", False, False, "Yes / No"),
        ("notes", "Notes", False, False, "e.g. CPO, role, anything testers must know"),
    ],
    "android": [
        ("login_mobile", "Login mobile number", False, True, "10-digit registered number"),
        ("login_pin", "Login PIN", True, True, "4-6 digits"),
        ("notes", "Notes", False, False, "e.g. wallet balance, vehicle added"),
    ],
    "ios": [
        ("login_mobile", "Login mobile number", False, True, "10-digit registered number"),
        ("login_pin", "Login PIN", True, True, "4-6 digits"),
        ("notes", "Notes", False, False, "e.g. wallet balance, vehicle added"),
    ],
}

# project key -> environments[...] key in test_env_config.json
_WEB_ENV_KEY = {"chargein": "chargein_web", "electreefi": "electreefi_cms", "vida": "vida_prod"}
# only these projects' apps share the json "mobile_apps" login (Charge_IN test account)
_MOBILE_JSON_PROJECTS = {"chargein"}


def _now():
    return datetime.now().isoformat(timespec="seconds")


def _json_paths():
    utils_dir = Path(__file__).resolve().parent
    return [p for p in (utils_dir / "test_env_config.json", utils_dir.parent.parent / "test_env_config.json") if p.exists()]


def _load_json():
    for p in _json_paths():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
    return {}


def _seed_from_json(project_key, platform):
    cfg = _load_json()
    if platform == "web":
        env = (cfg.get("environments") or {}).get(_WEB_ENV_KEY.get(project_key, project_key)) or {}
        return {k: str(env.get(k, "") or "") for k in ("url", "user_id", "password", "two_factor_auth")} if env else {}
    if project_key in _MOBILE_JSON_PROJECTS:
        app = (cfg.get("mobile_apps") or {}).get(platform) or {}
        if app:
            return {"login_mobile": str(app.get("login_number", "") or ""), "login_pin": str(app.get("login_pin", "") or "")}
    return {}


def _mirror_to_json(project_key, platform, data):
    """Keep test_env_config.json (both copies) in step so legacy runners use the same logins."""
    for p in _json_paths():
        try:
            cfg = json.loads(p.read_text(encoding="utf-8"))
            if platform == "web":
                key = _WEB_ENV_KEY.get(project_key, project_key)
                env = cfg.setdefault("environments", {}).setdefault(key, {"type": "web", "name": project_key})
                for k in ("url", "user_id", "password", "two_factor_auth"):
                    if data.get(k) not in (None, ""):
                        env[k] = data[k]
            elif project_key in _MOBILE_JSON_PROJECTS:
                app = cfg.setdefault("mobile_apps", {}).setdefault(platform, {"platform": platform})
                app["login_number"] = data.get("login_mobile", "")
                app["login_pin"] = data.get("login_pin", "")
            else:
                continue
            p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
        except Exception as e:  # never block a save on the mirror
            print(f"[WARN] test data mirror to {p} failed: {e}")


# ------------------------------------------------------------------------------
# Store
# ------------------------------------------------------------------------------
def owner_for(user):
    """Whose test data a user works with: None = the shared profile (admins, cron runs);
    a user id = that team member's own profile, which starts blank (they enter their own login)."""
    if not user or auth_service.is_admin_role(user):
        return None
    return user.get("id")


def _get_personal(project_key, platform, owner_id):
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT * FROM user_test_data WHERE user_id = ? AND project_key = ? AND platform = ?",
                           (owner_id, project_key, platform)).fetchone()
        uname = conn.execute("SELECT name FROM users WHERE id = ?", (owner_id,)).fetchone()
    finally:
        conn.close()
    out = {"data": {}, "updated_by": None, "updated_at": None, "verified_by": None, "verified_at": None}
    if row:
        try:
            out["data"] = json.loads(row["data_json"] or "{}")
        except Exception:
            out["data"] = {}
        who = uname["name"] if uname else None
        out.update(updated_at=row["updated_at"], verified_at=row["verified_at"],
                   updated_by=who if row["updated_at"] else None, verified_by=who if row["verified_at"] else None)
    return out


def _save_personal(project_key, platform, owner_id, data):
    conn = db_manager.get_db_connection()
    try:
        conn.execute("""INSERT INTO user_test_data (user_id, project_key, platform, data_json, updated_at, verified_at)
                        VALUES (?, ?, ?, ?, ?, NULL)
                        ON CONFLICT(user_id, project_key, platform)
                        DO UPDATE SET data_json = excluded.data_json, updated_at = excluded.updated_at, verified_at = NULL""",
                     (owner_id, project_key, platform, json.dumps(data), _now()))
        conn.commit()
    finally:
        conn.close()


def get_profile(project_key, platform, owner_id=None):
    """Returns {"data": {...}, "updated_by", "updated_at", "verified_by", "verified_at"}; seeds on first use.
    owner_id: a team member's own profile (see owner_for); None = the shared profile."""
    project_key, platform = str(project_key or "").lower(), str(platform or "").lower()
    if owner_id:
        return _get_personal(project_key, platform, owner_id)
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT * FROM test_data_profiles WHERE project_key = ? AND platform = ?",
                           (project_key, platform)).fetchone()
        if not row:
            seed = _seed_from_json(project_key, platform)
            conn.execute("""INSERT OR IGNORE INTO test_data_profiles (project_key, platform, data_json, updated_by, updated_at)
                            VALUES (?, ?, ?, ?, ?)""",
                         (project_key, platform, json.dumps(seed), "seeded from test_env_config.json" if seed else None,
                          _now() if seed else None))
            conn.commit()
            row = conn.execute("SELECT * FROM test_data_profiles WHERE project_key = ? AND platform = ?",
                               (project_key, platform)).fetchone()
        out = dict(row)
        try:
            out["data"] = json.loads(out.pop("data_json") or "{}")
        except Exception:
            out["data"] = {}
        return out
    finally:
        conn.close()


def missing_fields(platform, data):
    return [label for key, label, _s, req, _h in SCHEMA.get(platform, []) if req and not str(data.get(key, "")).strip()]


def is_complete(project_key, platform, owner_id=None):
    return not missing_fields(platform, get_profile(project_key, platform, owner_id)["data"])


def mark_verified(project_key, platforms, user_name, owner_id=None):
    conn = db_manager.get_db_connection()
    try:
        for plat in platforms:
            if owner_id:
                conn.execute("UPDATE user_test_data SET verified_at = ? WHERE user_id = ? AND project_key = ? AND platform = ?",
                             (_now(), owner_id, project_key, plat))
            else:
                conn.execute("UPDATE test_data_profiles SET verified_by = ?, verified_at = ? WHERE project_key = ? AND platform = ?",
                             (user_name, _now(), project_key, plat))
        conn.commit()
    finally:
        conn.close()


def _mask(v):
    v = str(v or "")
    return "" if not v else "•" * min(len(v), 8)


def public_view(project_key, platform, owner_id=None):
    prof = get_profile(project_key, platform, owner_id)
    data = prof["data"]
    fields = []
    for key, label, secret, req, hint in SCHEMA[platform]:
        val = str(data.get(key, "") or "")
        fields.append({"key": key, "label": label, "secret": secret, "required": req, "hint": hint,
                       "value": _mask(val) if secret else val, "is_set": bool(val)})
    return {"platform": platform, "fields": fields, "missing": missing_fields(platform, data),
            "updated_by": prof.get("updated_by"), "updated_at": prof.get("updated_at"),
            "verified_by": prof.get("verified_by"), "verified_at": prof.get("verified_at"),
            "personal": bool(owner_id)}


def summary_line(project_key, platform, owner_id=None):
    """One log line describing which test data a run uses (no secrets)."""
    d = get_profile(project_key, platform, owner_id)["data"]
    if platform == "web":
        return (f"Web login: user '{d.get('user_id') or '-'}' @ {d.get('url') or '-'} "
                f"(password {'set' if d.get('password') else 'MISSING'}, 2FA {d.get('two_factor_auth') or 'No'})")
    return (f"{'iOS' if platform == 'ios' else 'Android'} app login: mobile {d.get('login_mobile') or 'MISSING'} "
            f"(PIN {'set' if d.get('login_pin') else 'MISSING'})")


def _validate(platform, data):
    if platform == "web":
        url = data.get("url", "")
        if url and not re.match(r"^https?://[^\s]+$", url):
            return "Portal URL must start with http:// or https://"
        tfa = data.get("two_factor_auth", "")
        if tfa and tfa not in ("Yes", "No"):
            return "2FA must be Yes or No"
    else:
        if data.get("login_mobile") and not re.fullmatch(r"\d{10,13}", data["login_mobile"]):
            return "Login mobile number must be 10-13 digits (no +91, spaces or dashes)"
        if data.get("login_pin") and not re.fullmatch(r"\d{4,6}", data["login_pin"]):
            return "Login PIN must be 4-6 digits"
    return None


# ------------------------------------------------------------------------------
# API
# ------------------------------------------------------------------------------
def _authorise(project_key):
    """Returns (user, project_row, error_response)."""
    user = auth_service.get_current_user()
    if not user:
        return None, None, (jsonify({"success": False, "error": "Authentication required."}), 401)
    project_key = str(project_key or "").strip().lower()
    conn = db_manager.get_db_connection()
    try:
        prow = conn.execute("SELECT id, key, name FROM projects WHERE LOWER(key) = ?", (project_key,)).fetchone()
    finally:
        conn.close()
    if not prow:
        return user, None, (jsonify({"success": False, "error": "Client not found."}), 404)
    if not auth_service.is_admin_role(user) and not db_manager.is_user_assigned_to_project(user["id"], project_key):
        return user, None, (jsonify({"success": False, "error": f"Access denied for client '{project_key}'."}), 403)
    return user, dict(prow), None


@test_data_bp.route("/api/test-data", methods=["GET"])
def api_get_test_data():
    pk = request.args.get("project_key", "")
    user, prow, err = _authorise(pk)
    if err:
        return err
    owner = owner_for(user)
    return jsonify({"success": True, "project_key": prow["key"], "project_name": prow["name"],
                    "personal": bool(owner),
                    "profiles": {p: public_view(prow["key"], p, owner) for p in PLATFORMS}})


@test_data_bp.route("/api/test-data/reveal", methods=["POST"])
def api_reveal_test_data():
    body = request.get_json(silent=True) or {}
    user, prow, err = _authorise(body.get("project_key"))
    if err:
        return err
    plat = str(body.get("platform", "")).lower()
    if plat not in PLATFORMS:
        return jsonify({"success": False, "error": "Unknown platform."}), 400
    data = get_profile(prow["key"], plat, owner_for(user))["data"]
    secrets ={k: str(data.get(k, "") or "") for k, _l, secret, _r, _h in SCHEMA[plat] if secret}
    db_manager.log_audit("TEST_DATA_REVEALED", user=user, project_name=prow["name"], entity_type="test_data_profiles",
                         details=f"{plat} secrets viewed")
    return jsonify({"success": True, "secrets": secrets})


@test_data_bp.route("/api/test-data", methods=["POST"])
def api_save_test_data():
    body = request.get_json(silent=True) or {}
    user, prow, err = _authorise(body.get("project_key"))
    if err:
        return err
    plat = str(body.get("platform", "")).lower()
    if plat not in PLATFORMS:
        return jsonify({"success": False, "error": "Unknown platform."}), 400
    incoming = body.get("data") or {}
    owner = owner_for(user)
    current = get_profile(prow["key"], plat, owner)["data"]
    new = {}
    changed = []
    for key, label, secret, _req, _h in SCHEMA[plat]:
        val = str(incoming.get(key, "") if incoming.get(key) is not None else "").strip()
        if secret and not val:
            val = str(current.get(key, "") or "")       # blank secret = keep the stored one
        if key == "two_factor_auth" and val:
            val = "Yes" if val.lower() in ("yes", "y", "true", "1") else "No"
        if key == "login_mobile":
            val = re.sub(r"[\s-]", "", val)
        if val != str(current.get(key, "") or ""):
            changed.append(label)
        new[key] = val
    problem = _validate(plat, new)
    if problem:
        return jsonify({"success": False, "error": problem}), 400

    if owner:   # a team member's own login: never touches the shared profile or test_env_config.json
        _save_personal(prow["key"], plat, owner, new)
    else:
        conn = db_manager.get_db_connection()
        try:
            conn.execute("""UPDATE test_data_profiles SET data_json = ?, updated_by = ?, updated_at = ?,
                            verified_by = NULL, verified_at = NULL WHERE project_key = ? AND platform = ?""",
                         (json.dumps(new), user.get("name") or user.get("email"), _now(), prow["key"], plat))
            conn.commit()
        finally:
            conn.close()
        _mirror_to_json(prow["key"], plat, new)
    db_manager.log_audit("TEST_DATA_UPDATED", user=user, project_name=prow["name"], entity_type="test_data_profiles",
                         details=f"{plat}{' (own login)' if owner else ''}: changed {', '.join(changed) or 'nothing'}")
    return jsonify({"success": True, "profile": public_view(prow["key"], plat, owner)})
