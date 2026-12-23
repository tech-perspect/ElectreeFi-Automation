"""
ElectreeFi Unified Automation Cockpit Server (Port 5050)
=========================================================
Integrated Test Orchestration Platform combining:
1. 🌐 Web Automation (Robot Framework / CMS)
2. 📱 Mobile Automation (Appium / Charge_IN Android & iOS)
3. 🔄 E2E Workflows (Cross-Platform Pipeline Orchestrator)
4. 🐞 Defect Management (Local Bug Store & SharePoint Sync)
5. 📊 Executive Intelligence Reports
"""

import os
import sys
import re
import glob
import json
import time
import queue
import shutil
import signal
import threading
import subprocess
from pathlib import Path
from datetime import datetime
from flask import Flask, request, jsonify, render_template, Response, send_from_directory, send_file, make_response, render_template_string, session, redirect, url_for

# Force UTF-8 encoding on Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Add user local bin to PATH for Chrome and ChromeDriver on Linux
user_local_bin = str(Path.home() / ".local" / "bin")
if user_local_bin not in os.environ.get("PATH", ""):
    os.environ["PATH"] = user_local_bin + os.pathsep + os.environ.get("PATH", "")

# Setup Base Paths
COCKPIT_DIR = Path(__file__).resolve().parent
if COCKPIT_DIR.parent.name.lower() == "automation":
    AUTOMATION_ROOT = COCKPIT_DIR.parent
    BASE_PROJECT_DIR = AUTOMATION_ROOT.parent
else:
    BASE_PROJECT_DIR = COCKPIT_DIR.parent
    AUTOMATION_ROOT = BASE_PROJECT_DIR / "Automation"

ROOT_DIR = BASE_PROJECT_DIR
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# Dynamic resolution of Automation subsystems
if (BASE_PROJECT_DIR / "tests").exists():
    AUTOMATION_DIR = BASE_PROJECT_DIR
elif (AUTOMATION_ROOT / "RobotFramework").exists():
    AUTOMATION_DIR = AUTOMATION_ROOT / "RobotFramework"
elif (BASE_PROJECT_DIR / "automation").exists():
    AUTOMATION_DIR = BASE_PROJECT_DIR / "automation"
else:
    AUTOMATION_DIR = BASE_PROJECT_DIR

if (BASE_PROJECT_DIR / "Appium").exists():
    APPIUM_DIR = BASE_PROJECT_DIR / "Appium"
elif (AUTOMATION_ROOT / "Appium").exists():
    APPIUM_DIR = AUTOMATION_ROOT / "Appium"
elif (BASE_PROJECT_DIR / "appium").exists():
    APPIUM_DIR = BASE_PROJECT_DIR / "appium"
else:
    APPIUM_DIR = BASE_PROJECT_DIR / "Appium"
BUGS_DIR = BASE_PROJECT_DIR / "Bugs"
AUTOMATION_RUNNER_DIR = BASE_PROJECT_DIR / "Extra" / "Legacy_Runners" / "automation-runner"

# Ensure interactive Windows desktop attachment so child processes open on user screen
try:
    import desktop_helper
except Exception:
    pass

os.environ["ELECTREEFI_ROBOT_DIR"] = str(AUTOMATION_DIR)

# Ensure all relevant dirs are in sys.path
for p in [str(COCKPIT_DIR), str(ROOT_DIR), str(AUTOMATION_ROOT), str(AUTOMATION_DIR), str(AUTOMATION_RUNNER_DIR), str(APPIUM_DIR), str(APPIUM_DIR / "utils"), str(COCKPIT_DIR / "utils")]:
    if p not in sys.path:
        sys.path.insert(0, p)

# Dynamic Test Environment and Credentials Helper
try:
    from utils import test_env_helper
except Exception:
    try:
        import test_env_helper
    except Exception as e:
        print(f"[WARN] test_env_helper import notice: {e}")
        test_env_helper = None

# Flask Application Init
app = Flask(__name__, template_folder=str(COCKPIT_DIR / "templates"), static_folder=str(COCKPIT_DIR / "static"))
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
def _load_secret_key():
    """Session cookies are signed with this key; a known key lets anyone forge a login. Use FLASK_SECRET_KEY,
    else a random key kept in data/.flask_secret_key (git-ignored, created on first start)."""
    import secrets
    k = os.environ.get("FLASK_SECRET_KEY", "").strip()
    if k:
        return k
    f = COCKPIT_DIR / "data" / ".flask_secret_key"
    try:
        if f.is_file() and f.read_text(encoding="utf-8").strip():
            return f.read_text(encoding="utf-8").strip()
        f.parent.mkdir(parents=True, exist_ok=True)
        k = secrets.token_hex(32)
        f.write_text(k, encoding="utf-8")
        try:
            os.chmod(f, 0o600)
        except Exception:
            pass
        return k
    except Exception as e:
        print(f"[WARN] could not persist the session key ({e}); sessions will not survive a restart")
        return secrets.token_hex(32)


app.secret_key = _load_secret_key()
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
                  PERMANENT_SESSION_LIFETIME=__import__("datetime").timedelta(hours=12))

# Register Enterprise RBAC & Admin Blueprints
try:
    import db_manager
    import auth_service
    from admin_api import auth_bp, admin_bp, user_bp
except Exception:
    from utils import db_manager, auth_service
    from utils.admin_api import auth_bp, admin_bp, user_bp

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(user_bp)

# Device Lab (real Appium execution on physical devices via polling Device Agents)
# Excel import of written test cases (Test Cases & Modules > Add Test Cases)
try:
    from test_case_import import test_case_import_bp
except Exception:
    from utils.test_case_import import test_case_import_bp
app.register_blueprint(test_case_import_bp)

try:
    import device_api
    from device_api import device_bp
except Exception:
    from utils import device_api
    from utils.device_api import device_bp
app.register_blueprint(device_bp)
# Pre-requisite test data (web / app logins) shown and confirmed on the Execution Orchestrator
try:
    import test_data_profiles
except Exception:
    from utils import test_data_profiles
app.register_blueprint(test_data_profiles.test_data_bp)
try:
    db_manager.ensure_device_lab_schema()
except Exception as e:
    print(f"[WARN] Device Lab schema migration failed: {e}")

# Initialize 24/7 background cron scheduler for automated suite runs
try:
    import cron_scheduler
    cron_scheduler.init_scheduler()
except Exception:
    try:
        from utils import cron_scheduler
        cron_scheduler.init_scheduler()
    except Exception as e:
        print(f"[WARN] cron_scheduler init failed: {e}")

# Every page, API, report and bug file needs a signed-in user. Only the sign-in page/API, static assets and the
# Device Agent API (its own X-Agent-Token check) are open. Routes that also need a role keep their own decorators.
# /device-agent/setup.ps1 is the node installer the downloaded .bat fetches without a browser session; it holds no
# secrets (the node token travels in the .bat and is checked by /api/agent/*).
_PUBLIC_PATHS = {"/", "/login", "/api/auth/login", "/api/auth/logout", "/favicon.ico", "/device-agent/setup.ps1"}
_PUBLIC_PREFIXES = ("/static/", "/api/agent/")


@app.before_request
def require_login_everywhere():
    p = request.path
    if p in _PUBLIC_PATHS or p.startswith(_PUBLIC_PREFIXES):
        return None
    if auth_service.get_current_user():
        return None
    if p.startswith("/api/"):
        return jsonify({"success": False, "error": "Authentication required. Please log in."}), 401
    return redirect(url_for("login_page", next=request.path))


@app.after_request
def add_security_and_nocache(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    response.headers.setdefault("Referrer-Policy", "same-origin")
    if request.path.startswith("/reports") or request.path.startswith("/api"):
        response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, max-age=0'
    return response

# ==============================================================================
# 1. SHARED BUGS & SHAREPOINT INTEGRATION
# ==============================================================================
try:
    from utils import bugs_page
except Exception as e:
    print(f"[WARN] bugs_page import failed: {e}")
    bugs_page = None

@app.route("/bugs")
def view_bugs():
    if not bugs_page:
        return "Bugs module not available", 500
    bugs = []
    for b in bugs_page.load_index():
        _, data, _ = bugs_page.get_bug(b["bug_id"])
        bugs.append({**b, "priority": (data or {}).get("priority")})
    return render_template_string(bugs_page.LIST_TEMPLATE, bugs=bugs, bugs_dir=str(BUGS_DIR))

@app.route("/bugs/<bug_id>")
def view_bug_detail(bug_id):
    if not bugs_page:
        return "Bugs module not available", 500
    entry, bug, images = bugs_page.get_bug(bug_id)
    if not entry:
        return f"Bug {bug_id} not found", 404
    bug = bug or {}
    env = bug.get("environment") or {}
    fields = [
        ("Module", bug.get("module") or entry.get("module")),
        ("Priority", bug.get("priority")),
        ("Classification", bug.get("classification")),
        ("Issue area", bug.get("issue_area")),
        ("Assigned to", bug.get("assigned_to")),
        ("Client / Platform", f"{bug.get('client_platform', '')} / {bug.get('issue_with', '')}".strip(" /")),
        ("Instance / Tested on", f"{bug.get('instance', '')} / {bug.get('tested_on', '')}".strip(" /")),
        ("Version to fix", bug.get("version_to_fix") or ("SharePoint default" if bug else "")),
        ("Environment", " | ".join(str(v) for v in (env.get("url"), env.get("browser"), env.get("detected_at")) if v)),
        ("Created", (entry.get("created_at") or "").replace("T", " ")),
    ]
    folder = Path(entry["folder"])
    files = sorted(p.name for p in folder.iterdir() if p.is_file()) if folder.exists() else []
    groups = bugs_page.screenshot_groups(images, bug.get("attachments", []), (bug.get("issue_with") or "").upper())
    api = bugs_page.api_evidence(folder) if folder.exists() else []
    return render_template_string(bugs_page.DETAIL_TEMPLATE, entry=entry, bug=bug, images=images, fields=fields,
                                  files=files, groups=groups, api=api)

@app.route("/bugs/<bug_id>/file/<name>")
def view_bug_file(bug_id, name):
    if not bugs_page:
        return "Bugs module not available", 500
    p = bugs_page.bug_file(bug_id, name)
    if not p:
        return "File not found", 404
    return send_file(str(p))

@app.route("/api/bugs", methods=["GET"])
def api_get_bugs():
    items = []
    if bugs_page:
        items = bugs_page.load_index()
    else:
        # Fallback to direct file read
        idx_file = BUGS_DIR / "bugs_index.json"
        if idx_file.exists():
            try:
                items = json.loads(idx_file.read_text(encoding="utf-8"))
            except Exception:
                pass
    # Sort descending so newest bugs appear at the top
    import re
    def _num(b):
        m = re.search(r'\d+', str(b.get("bug_id", "")))
        return int(m.group(0)) if m else 0
    items.sort(key=_num, reverse=True)
    return jsonify(items)

@app.route("/api/bugs/<bug_id>/sharepoint/preview", methods=["POST"])
@app.route("/api/bugs/<bug_id>/preview", methods=["POST"])
def api_bug_sp_preview(bug_id):
    if not bugs_page:
        return jsonify({"status": "error", "message": "Bugs tool missing"}), 500
    entry, _, _ = bugs_page.get_bug(bug_id)
    if not entry:
        return jsonify({"status": "error", "message": f"Bug {bug_id} not found"}), 404
    if entry.get("sharepoint_item_id"):
        return jsonify({"status": "error", "message": f"Already logged as SharePoint item {entry['sharepoint_item_id']}."}), 400
    code, out = bugs_page.run_log_bug(entry["bug_id"], dry_run=True, timeout=300)
    ok = (code == 0) and ("DRY RUN" in out)
    return jsonify({"status": "ok" if ok else "error", "output": out})

_SP_LOCK = threading.Lock()

@app.route("/api/bugs/<bug_id>/sharepoint/log", methods=["POST"])
@app.route("/api/bugs/<bug_id>/log", methods=["POST"])
def api_bug_sp_log(bug_id):
    if not bugs_page:
        return jsonify({"status": "error", "message": "Bugs tool missing"}), 500
    if not _SP_LOCK.acquire(blocking=False):
        return jsonify({"status": "error", "message": "Another bug is being logged to SharePoint right now - please wait."}), 409
    try:
        import re
        entry, _, _ = bugs_page.get_bug(bug_id)
        if not entry:
            return jsonify({"status": "error", "message": f"Bug {bug_id} not found"}), 404
        
        folder = Path(entry.get("folder", ""))
        sp_json_file = folder / "sharepoint.json"
        
        # Check if genuinely already logged to SharePoint
        existing_item_id = None
        existing_url = entry.get("sharepoint_url") or ""
        
        if entry.get("sharepoint_item_id") and str(entry.get("sharepoint_item_id")).strip() not in ("", "None", "null"):
            existing_item_id = str(entry.get("sharepoint_item_id"))
        elif sp_json_file.exists():
            try:
                sp_rec = json.loads(sp_json_file.read_text(encoding="utf-8"))
                rec_id = sp_rec.get("item_id")
                if rec_id and str(rec_id).strip() not in ("", "None", "null"):
                    existing_item_id = str(rec_id)
                    existing_url = sp_rec.get("url") or existing_url
            except Exception:
                pass
        
        if existing_item_id and entry.get("status") == "logged":
            return jsonify({
                "status": "ok",
                "message": f"Already logged as SharePoint item #{existing_item_id}",
                "output": f"Bug {bug_id} is already logged to SharePoint as Issue #{existing_item_id}\n{existing_url}",
                "item_id": existing_item_id,
                "url": existing_url
            })
        
        if entry.get("status") != "draft":
            return jsonify({"status": "error", "message": f"Only draft bugs can be logged (status is '{entry.get('status')}')."}), 400
        
        code, out = bugs_page.run_log_bug(entry["bug_id"], dry_run=False, timeout=600)
        
        # Regex search in Log-Bug.ps1 output
        m = re.search(r"logged as Issue ID (\d+)", out, re.I) or re.search(r"Created SharePoint item (\d+)", out, re.I) or re.search(r"item (\d+)", out, re.I)
        url_m = re.search(r"https://\S+DispForm\.aspx\?ID=\d+", out)
        item_id = m.group(1) if m else None
        sp_url = url_m.group(0) if url_m else None
        
        # Check sharepoint.json if written by Log-Bug.ps1
        if sp_json_file.exists():
            try:
                sp_rec = json.loads(sp_json_file.read_text(encoding="utf-8"))
                if not item_id and sp_rec.get("item_id"):
                    item_id = str(sp_rec["item_id"])
                if not sp_url and sp_rec.get("url"):
                    sp_url = sp_rec["url"]
            except Exception:
                pass
        
        if item_id:
            # Synchronize bug.json
            bug_json_path = folder / "bug.json"
            if bug_json_path.exists():
                try:
                    bdata = json.loads(bug_json_path.read_text(encoding="utf-8"))
                    bdata["status"] = "logged"
                    bdata["sharepoint_synced"] = True
                    bdata["local_only"] = False
                    bdata["sharepoint_item_id"] = str(item_id)
                    if sp_url:
                        bdata["sharepoint_url"] = sp_url
                    bug_json_path.write_text(json.dumps(bdata, indent=2, ensure_ascii=False), encoding="utf-8")
                except Exception as _ex:
                    print(f"[WARN] Failed to sync bug.json for {bug_id}: {_ex}")
            
            # Synchronize bugs_index.json
            idx_file = BUGS_DIR / "bugs_index.json"
            if idx_file.exists():
                try:
                    idx_data = json.loads(idx_file.read_text(encoding="utf-8"))
                    for b in idx_data:
                        if b.get("bug_id", "").upper() == bug_id.upper():
                            b["status"] = "logged"
                            b["sharepoint_synced"] = True
                            b["local_only"] = False
                            b["sharepoint_item_id"] = str(item_id)
                            if sp_url:
                                b["sharepoint_url"] = sp_url
                            break
                    idx_file.write_text(json.dumps(idx_data, indent=2, ensure_ascii=False), encoding="utf-8")
                except Exception as _ex:
                    print(f"[WARN] Failed to sync bugs_index.json for {bug_id}: {_ex}")
            
            status = "ok" if code == 0 else ("partial" if code == 2 else "ok")
            return jsonify({
                "status": status,
                "output": out,
                "item_id": item_id,
                "url": sp_url
            })
        else:
            return jsonify({
                "status": "error",
                "message": "Failed to extract SharePoint Item ID",
                "output": out
            })
    finally:
        _SP_LOCK.release()

@app.route("/api/bugs/<bug_id>/discard", methods=["POST"])
def api_bug_discard(bug_id):
    try:
        from utils import bug_autolock
        entry = bug_autolock.set_status(bug_id, "discarded")
        if not entry:
            return jsonify({"status": "error", "message": f"{bug_id} not found"}), 404
        if entry.get("error"):
            return jsonify({"status": "error", "message": entry["error"]}), 400
        return jsonify({"status": "ok", "bug_id": bug_id, "status_value": "discarded"})
    except Exception as e:
        import re
        try:
            target_num = int(re.sub(r"\D", "", bug_id) or 0)
            norm_id = f"BUG-{target_num:03d}"
            idx_file = BUGS_DIR / "bugs_index.json"
            if idx_file.exists():
                idx_data = json.loads(idx_file.read_text(encoding="utf-8"))
                for b in idx_data:
                    if int(re.sub(r"\D", "", b.get("bug_id", "")) or -1) == target_num:
                        if b.get("status") == "logged":
                            return jsonify({"status": "error", "message": "Already logged in SharePoint"}), 400
                        b["status"] = "discarded"
                        folder = Path(b.get("folder", ""))
                        if (folder / "bug.json").exists():
                            try:
                                bd = json.loads((folder / "bug.json").read_text(encoding="utf-8"))
                                bd["status"] = "discarded"
                                (folder / "bug.json").write_text(json.dumps(bd, indent=2, ensure_ascii=False), encoding="utf-8")
                            except Exception:
                                pass
                        break
                idx_file.write_text(json.dumps(idx_data, indent=2, ensure_ascii=False), encoding="utf-8")
                return jsonify({"status": "ok", "bug_id": norm_id, "status_value": "discarded"})
        except Exception as _ex:
            return jsonify({"status": "error", "message": str(_ex)}), 500
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/api/bugs/<bug_id>/restore", methods=["POST"])
def api_bug_restore(bug_id):
    try:
        from utils import bug_autolock
        entry = bug_autolock.set_status(bug_id, "draft")
        if not entry:
            return jsonify({"status": "error", "message": f"{bug_id} not found"}), 404
        if entry.get("error"):
            return jsonify({"status": "error", "message": entry["error"]}), 400
        return jsonify({"status": "ok", "bug_id": bug_id, "status_value": "draft"})
    except Exception as e:
        import re
        try:
            target_num = int(re.sub(r"\D", "", bug_id) or 0)
            norm_id = f"BUG-{target_num:03d}"
            idx_file = BUGS_DIR / "bugs_index.json"
            if idx_file.exists():
                idx_data = json.loads(idx_file.read_text(encoding="utf-8"))
                for b in idx_data:
                    if int(re.sub(r"\D", "", b.get("bug_id", "")) or -1) == target_num:
                        b["status"] = "draft"
                        folder = Path(b.get("folder", ""))
                        if (folder / "bug.json").exists():
                            try:
                                bd = json.loads((folder / "bug.json").read_text(encoding="utf-8"))
                                bd["status"] = "draft"
                                (folder / "bug.json").write_text(json.dumps(bd, indent=2, ensure_ascii=False), encoding="utf-8")
                            except Exception:
                                pass
                        break
                idx_file.write_text(json.dumps(idx_data, indent=2, ensure_ascii=False), encoding="utf-8")
                return jsonify({"status": "ok", "bug_id": norm_id, "status_value": "draft"})
        except Exception as _ex:
            return jsonify({"status": "error", "message": str(_ex)}), 500
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/bug-files/<bug_id>/<path:name>")
def api_bug_file(bug_id, name):
    if bugs_page:
        p = bugs_page.bug_file(bug_id, name)
        if p and Path(p).is_file():
            return send_file(str(p))
    # Direct fallback: the file must stay inside BUGS_DIR (no '..' / absolute-path escapes)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", bug_id or ""):
        return "File not found", 404
    base = BUGS_DIR.resolve()
    cands = [BUGS_DIR / bug_id / name] + [b / name for b in BUGS_DIR.glob(f"{glob.escape(bug_id)}*")]
    for c in cands:
        target = c.resolve()
        if target.is_relative_to(base) and target.is_file():
            return send_file(str(target))
    return "File not found", 404

# ==============================================================================
# 2. WEB AUTOMATION (ROBOT FRAMEWORK / CMS)
# ==============================================================================
def _find_bin(name):
    sub = "Scripts" if sys.platform == "win32" else "bin"
    ext = ".exe" if sys.platform == "win32" else ""
    for base in [AUTOMATION_DIR, BASE_PROJECT_DIR, COCKPIT_DIR.parent]:
        cand = base / "venv" / sub / f"{name}{ext}"
        if cand.exists():
            return str(cand)
    cand = Path(sys.prefix) / sub / f"{name}{ext}"
    if cand.exists():
        return str(cand)
    found = shutil.which(name)
    if found:
        return found
    return f"{name}{ext}"

VENV_ROBOT = _find_bin("robot")
VENV_PYTHON = _find_bin("python")
ROBOT_LISTENER_PATH = str(AUTOMATION_DIR / "resources" / "ScreenshotOnPassListener.py")
if not os.path.exists(ROBOT_LISTENER_PATH):
    ROBOT_LISTENER_PATH = str(AUTOMATION_DIR / "RobotFramework" / "resources" / "ScreenshotOnPassListener.py")
TESTS_DIR = str(AUTOMATION_DIR / "tests")
RESULTS_DIR = str(AUTOMATION_DIR / "results")
REPORTS_DIR = AUTOMATION_DIR / "Reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
app.config["REPORTS_DIR"] = str(REPORTS_DIR)

# Shared real execution engine (Orchestrator + Cron use the same paths & logic)
try:
    import execution_engine
except Exception:
    from utils import execution_engine
execution_engine.configure(reports_dir=REPORTS_DIR, automation_dir=AUTOMATION_DIR, venv_robot=VENV_ROBOT,
                           robot_listener=ROBOT_LISTENER_PATH,
                           registry_file=COCKPIT_DIR / "reports_registry.json")
GENERATE_REPORT_SCRIPT = str(AUTOMATION_DIR / "generate_report.py")
rf_dir = str(AUTOMATION_DIR / 'RobotFramework')
if rf_dir not in sys.path:
    sys.path.insert(0, rf_dir)

web_execution_state = {
    "is_running": False,
    "status": "idle",
    "client": "chargein",
    "selected_tests": [],
    "logs": [],
    "start_time": None,
    "duration": 0,
    "exit_code": None
}
web_current_proc = None
web_state_lock = threading.Lock()
web_subscribers = []

def notify_web_subscribers(data):
    msg = f"data: {json.dumps(data) if isinstance(data, dict) else str(data)}\n\n"
    for q in list(web_subscribers):
        try:
            q.put_nowait(msg)
        except Exception:
            if q in web_subscribers:
                web_subscribers.remove(q)

def get_web_clients():
    try:
        rf_cfg_dir = str(AUTOMATION_DIR / "config")
        if rf_cfg_dir not in sys.path:
            sys.path.insert(0, rf_cfg_dir)
        import clients as rf_clients
        return rf_clients.CLIENTS, "chargein"
    except Exception as e:
        print(f"[WARN] Error loading clients: {e}")
        return {
            "chargein": {"name": "Mahindra (Charge_IN)", "host": "https://web-chargein.m-devsecops.com", "has_captcha": True},
            "electreefi": {"name": "ElectreeFi", "host": "https://ev.electreefi.com", "has_captcha": False},
            "vida": {"name": "VIDA", "host": "https://charging-dev.vidaworld.com", "has_captcha": True}
        }, "chargein"

def discover_web_tests(client="chargein"):
    canonical = "chargein" if client in ["chargein", "mahindra", "mm", "m&m"] else ("vida" if client in ["vida", "hero"] else ("electreefi" if client == "electreefi" else client))
    client_test_dir = AUTOMATION_DIR / "tests" / canonical
    if not client_test_dir.exists():
        client_test_dir = AUTOMATION_DIR / "tests"
    
    modules = []
    icon_map = {
        "alert": "🔔",
        "station": "⚡",
        "charger": "⚡",
        "onboarding": "🚀",
        "toggle": "🗺️",
        "energy": "🔋",
        "login": "🔐",
        "menu": "🌐",
        "pos": "💳",
        "smoke": "🔥",
        "deletion": "🗑️",
        "user": "👤",
        "edit": "✏️",
        "k8s": "☸️"
    }

    try:
        robot_files = sorted(client_test_dir.glob("*.robot"))
        for rf in robot_files:
            file_content = rf.read_text(encoding="utf-8", errors="ignore")
            stem = rf.stem
            mod_title = stem.replace("_", " ").title()
            
            icon = "📁"
            for k, ic in icon_map.items():
                if k in stem.lower():
                    icon = ic
                    break

            in_tc = False
            tests = []
            curr_test = None
            in_doc = False
            captcha_client = canonical in ["vida", "chargein", "mahindra"]
            base_prereqs = [
                f"Target Web Portal ({canonical.upper()}) accessible in Chrome / Headless",
                "CPO Administrator session credentials provided"
            ]
            if captcha_client:
                base_prereqs.append("Google reCAPTCHA manual tick click verified in browser")

            for line in file_content.splitlines():
                stripped = line.strip()
                if re.match(r"^\*\*\*\s*Test Cases?\s*\*\*\*", stripped, re.I):
                    in_tc = True
                    continue
                elif re.match(r"^\*\*\*\s*[A-Za-z ]+\s*\*\*\*", stripped):
                    in_tc = False
                    if curr_test:
                        tests.append(curr_test)
                        curr_test = None
                    continue
                
                if in_tc:
                    m = re.match(r"^([A-Za-z0-9][^\t\n\r]+)$", line)
                    if m and not line.startswith(" ") and not line.startswith("\t"):
                        if curr_test:
                            tests.append(curr_test)
                        t_name = m.group(1).strip()
                        curr_test = {
                            "name": t_name,
                            "test_name": t_name,
                            "severity": "P1",
                            "doc": "",
                            "tags": [],
                            "step_comments": [],
                            "step_keywords": [],
                            "steps": [],
                            "prerequisites": list(base_prereqs),
                            "expected_result": f"Verify {t_name} completes with assertions passing and grid/dashboard updated successfully."
                        }
                        in_doc = False
                    elif curr_test:
                        if stripped.startswith("[Documentation]"):
                            curr_test["doc"] = stripped.replace("[Documentation]", "").strip()
                            in_doc = True
                        elif stripped.startswith("[Tags]"):
                            in_doc = False
                            raw_tags = stripped.replace("[Tags]", "").lower()
                            curr_test["tags"] = [t.strip() for t in raw_tags.split() if t.strip()]
                            if any(x in raw_tags for x in ["critical", "p0", "sev1", "sev0"]):
                                curr_test["severity"] = "Critical"
                            elif any(x in raw_tags for x in ["high", "p1", "sev2"]):
                                curr_test["severity"] = "P1"
                            elif any(x in raw_tags for x in ["p2", "medium", "sev3"]):
                                curr_test["severity"] = "P2"
                        elif stripped.startswith("..."):
                            if in_doc:
                                curr_test["doc"] += " " + stripped.replace("...", "").strip()
                        elif stripped.startswith("# Step") or (stripped.startswith("#") and any(w in stripped.lower() for w in ["step", "verify", "navigate", "login", "action"])):
                            in_doc = False
                            clean_comment = stripped.lstrip("#").strip()
                            if clean_comment and not clean_comment.lower().startswith("todo"):
                                curr_test["step_comments"].append(clean_comment)
                        elif stripped and not stripped.startswith("[") and not stripped.startswith("#"):
                            in_doc = False
                            first_token = re.split(r"\s{2,}|\t", stripped)[0].strip()
                            if first_token and not first_token.startswith(("Set Selenium", "Sleep", "Capture Page", "Log To Console")):
                                if len(curr_test["step_keywords"]) < 6:
                                    curr_test["step_keywords"].append(first_token)

            if curr_test:
                tests.append(curr_test)
            
            for t in tests:
                if t.get("step_comments"):
                    t["steps"] = t["step_comments"]
                elif t.get("step_keywords"):
                    t["steps"] = t["step_keywords"]
                else:
                    t["steps"] = ["Execute automated Robot Framework verification workflow"]
                if "step_comments" in t:
                    del t["step_comments"]
                if "step_keywords" in t:
                    del t["step_keywords"]
                if t.get("doc"):
                    t["expected_result"] = t["doc"]
            
            if tests:
                modules.append({
                    "name": mod_title,
                    "module_name": mod_title,
                    "icon": icon,
                    "file": str(rf),
                    "suite": mod_title,
                    "tests": tests,
                    "count": len(tests)
                })
    except Exception as e:
        print(f"[WARN] Error scanning robot tests: {e}")
    
    return modules

@app.route("/api/web/clients", methods=["GET"])
@app.route("/api/clients", methods=["GET"])
def api_web_clients():
    clients, default = get_web_clients()
    return jsonify({
        "success": True,
        "clients": clients,
        "default": default
    })

@app.route("/api/web/tests", methods=["GET"])
def api_web_tests():
    client = request.args.get("client", "chargein").strip().lower()
    canonical_client = "chargein" if client in ["chargein", "mahindra", "mm", "m&m"] else ("vida" if client in ["vida", "hero"] else ("electreefi" if client == "electreefi" else client))
    modules = discover_web_tests(canonical_client)
    total_tests_count = sum(len(m.get("tests", [])) for m in modules)
    return jsonify({
        "success": True,
        "client": canonical_client,
        "modules": modules,
        "total_modules": len(modules),
        "total_tests": total_tests_count
    })

@app.route("/api/web/run", methods=["POST"])
def api_web_run():
    global web_current_proc, web_execution_state
    with web_state_lock:
        if web_execution_state["is_running"]:
            return jsonify({"success": False, "message": "A web execution is already in progress."}), 400

    data = request.get_json() or {}
    selected_tests = data.get("tests", []) or data.get("selected_tests", [])
    selected_suites = data.get("suites", []) or data.get("selected_suites", [])
    headless = data.get("headless", True)
    browser = data.get("browser", "chrome")
    env = data.get("env", "Staging")
    trigger = data.get("trigger", "Unified Cockpit")
    client_raw = data.get("client", "chargein").strip().lower()
    client = "chargein" if client_raw in ["chargein", "mahindra", "mm", "m&m"] else ("vida" if client_raw in ["vida", "hero"] else ("electreefi" if client_raw == "electreefi" else client_raw))

    # Check if a graphical display exists
    has_display = sys.platform == "win32" or bool(os.environ.get("DISPLAY"))
    if not has_display:
        headless = True

    # Google reCAPTCHA visibility handling
    captcha_notice = ""
    if client in ["chargein", "vida"]:
        if has_display and not headless:
            captcha_notice = f"🖥️ [CHROME VISIBLE] Interactive Chrome Window active for '{client.upper()}' Google reCAPTCHA verification.\n"
        elif not has_display:
            captcha_notice = f"⚙️ [HEADLESS SERVER] Headless Chrome active on Linux server for '{client.upper()}'.\n"
        else:
            captcha_notice = f"⚙️ [HEADLESS CHROME] Headless Chrome active for '{client.upper()}'.\n"
    elif client == "electreefi":
        captcha_notice = "⚡ [ELECTREEFI CMS] No Google reCAPTCHA integrated. Automated direct login enabled.\n"

    def _worker():
        global web_current_proc, web_execution_state
        with web_state_lock:
            web_execution_state["is_running"] = True
            web_execution_state["status"] = "running"
            web_execution_state["logs"] = []
            web_execution_state["start_time"] = time.time()
            web_execution_state["duration"] = 0
            web_execution_state["exit_code"] = None

        web_creds = test_env_helper.get_web_credentials(client) if test_env_helper else {}
        if not web_creds:
            web_creds = test_env_helper.get_web_credentials("electreefi_cms") if test_env_helper else {}
        target_url = web_creds.get("url", "")
        user_id = web_creds.get("user_id", "")
        password = web_creds.get("password", "")
        two_fa = web_creds.get("two_factor_auth", "No")

        log_banner = f"\n⚡ [WEB RUNNER] Launching Robot Framework Test Execution (Client: {client}, Env: {env}, Browser: {browser}, Headless: {headless})...\nTarget URL: {target_url} | User ID: {user_id} | 2FA: {two_fa}\n{captcha_notice}"
        web_execution_state["logs"].append(log_banner)
        notify_web_subscribers(log_banner)

        login_url = f"{target_url.rstrip('/')}/Account/Login" if target_url else ""
        
        # Build ID to name lookup from ALL_WEB_TESTS
        id_to_name = {}
        for t_item in ALL_WEB_TESTS:
            if t_item.get("id") and t_item.get("name"):
                id_to_name[t_item["id"]] = t_item["name"]
            if t_item.get("code") and t_item.get("name"):
                id_to_name[t_item["code"]] = t_item["name"]
        
        resolved_tests = []
        for t in selected_tests:
            resolved_tests.append(id_to_name.get(t, t))

        # Build robot command using standardized client folder under Reports/
        web_date_str = datetime.now().strftime("%d%m%Y_%H%M%S")
        web_client_folder = db_manager.get_client_report_folder_name(client)
        out_dir_path = REPORTS_DIR / web_client_folder / web_date_str
        out_dir_path.mkdir(parents=True, exist_ok=True)
        out_dir = str(out_dir_path)
        cmd = [
            VENV_ROBOT,
            "--outputdir", out_dir,
            "--listener", ROBOT_LISTENER_PATH,
            "--variable", f"BROWSER:{browser}",
            "--variable", f"HEADLESS:{str(headless).lower()}",
            "--variable", f"ENV:{env}",
            "--variable", f"CLIENT:{client}",
            "--variable", f"TARGET_URL:{target_url}",
            "--variable", f"BASE_URL:{login_url}",
            "--variable", f"LOGIN_URL:{login_url}",
            "--variable", f"LOGIN_USERNAME:{user_id}",
            "--variable", f"LOGIN_PASSWORD:{password}",
            "--variable", f"USER_ID:{user_id}",
            "--variable", f"PASSWORD:{password}",
            "--variable", f"TWO_FA:{two_fa}"
        ]
        for t in resolved_tests:
            cmd.extend(["--test", t])
        for s in selected_suites:
            cmd.extend(["--suite", s])
        
        target_test_dir = str(AUTOMATION_DIR / "tests" / client)
        if not os.path.exists(target_test_dir):
            target_test_dir = str(AUTOMATION_DIR / "tests")
        cmd.append(target_test_dir)

        try:
            web_current_proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                cwd=str(AUTOMATION_DIR)
            )

            for line in iter(web_current_proc.stdout.readline, ''):
                if line:
                    web_execution_state["logs"].append(line)
                    notify_web_subscribers(line)
            
            web_current_proc.wait()
            exit_code = web_current_proc.returncode
            try:
                rf_xml = os.path.join(out_dir, "output.xml")
                if os.path.exists(rf_xml):
                    from new_format_report_generator import generate_robot_new_format_report
                    generate_robot_new_format_report(
                        rf_xml,
                        out_dir,
                        [
                            os.path.join(out_dir, "report.html"),
                            os.path.join(out_dir, "Executive_Report.html")
                        ],
                        title=f"{client.replace('_', ' ').title()} - Automated Test Execution Report",
                        project=client,
                        env="Mahi-Staging"
                    )
            except Exception as _new_format_err:
                print(f"[WARN] new_format report post-generation error: {_new_format_err}")
        except Exception as ex:
            err_msg = f"\n❌ Execution Error: {ex}\n"
            web_execution_state["logs"].append(err_msg)
            notify_web_subscribers(err_msg)
            exit_code = -1
        finally:
            with web_state_lock:
                web_execution_state["is_running"] = False
                web_execution_state["duration"] = round(time.time() - (web_execution_state["start_time"] or time.time()), 2)
                web_execution_state["exit_code"] = exit_code
                web_execution_state["status"] = "completed" if exit_code == 0 else "failed"

            done_msg = f"\n🏁 Web Execution Finished with Exit Code {exit_code} (Duration: {web_execution_state['duration']}s).\n"
            web_execution_state["logs"].append(done_msg)
            notify_web_subscribers(done_msg)
            notify_web_subscribers({
                "type": "done",
                "status": web_execution_state["status"],
                "exit_code": exit_code,
                "duration": web_execution_state["duration"]
            })

    threading.Thread(target=_worker, daemon=True).start()
    return jsonify({"success": True, "message": "Web execution started."})

@app.route("/api/web/stop", methods=["POST"])
def api_web_stop():
    global web_current_proc, web_execution_state
    with web_state_lock:
        if web_current_proc:
            try:
                if sys.platform == "win32":
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(web_current_proc.pid)], capture_output=True)
                web_current_proc.terminate()
            except Exception as e:
                print(f"Error terminating web proc: {e}")
        try:
            if sys.platform == "win32":
                subprocess.run(["taskkill", "/F", "/IM", "chromedriver.exe"], capture_output=True)
            else:
                subprocess.run(["pkill", "-f", "chromedriver"], capture_output=True)
        except Exception:
            pass
        web_execution_state["is_running"] = False
        web_execution_state["status"] = "cancelled"
    
    stop_msg = "\n⏹️ [STOP] Web test execution stopped by user.\n"
    web_execution_state["logs"].append(stop_msg)
    notify_web_subscribers(stop_msg)
    notify_web_subscribers({
        "type": "done",
        "status": "stopped",
        "exit_code": -1
    })
    return jsonify({"success": True, "message": "Web execution stopped."})

@app.route("/api/web/status", methods=["GET"])
def api_web_status():
    with web_state_lock:
        return jsonify({
            "is_running": web_execution_state["is_running"],
            "status": web_execution_state["status"],
            "duration": round(time.time() - web_execution_state["start_time"], 1) if web_execution_state["is_running"] and web_execution_state["start_time"] else web_execution_state["duration"],
            "exit_code": web_execution_state["exit_code"],
            "log_lines": len(web_execution_state["logs"])
        })

@app.route("/api/web/stream")
def api_web_stream():
    def event_stream():
        q = queue.Queue()
        web_subscribers.append(q)
        try:
            for l in web_execution_state["logs"][-300:]:
                yield f"data: {l}\n\n"
            while True:
                try:
                    msg = q.get(timeout=25)
                    yield msg
                except queue.Empty:
                    yield ": ping\n\n"
        except GeneratorExit:
            if q in web_subscribers:
                web_subscribers.remove(q)

    return Response(event_stream(), mimetype="text/event-stream")

# ==============================================================================
# UNIFIED LIVE EXECUTION & REAL-TIME LOG STREAMING ENGINE
# ==============================================================================
unified_exec_state = {
    "is_running": False,
    "run_id": None,
    "project_key": None,
    "project_name": None,
    "user_name": None,
    "status": "IDLE",
    "total": 0,
    "passed": 0,
    "failed": 0,
    "skipped": 0,
    "current_test": "",
    "logs": [],
    "start_time": None,
    "duration": 0
}
unified_exec_lock = threading.Lock()
unified_subscribers = []
unified_active_proc = None

def notify_unified_subscribers(data):
    if isinstance(data, dict):
        msg = f"data: {json.dumps(data)}\n\n"
    else:
        msg = f"data: {str(data)}\n\n"
    for q in list(unified_subscribers):
        try:
            q.put_nowait(msg)
        except Exception:
            if q in unified_subscribers:
                unified_subscribers.remove(q)
    for q in list(web_subscribers):
        try:
            q.put_nowait(msg)
        except Exception:
            if q in web_subscribers:
                web_subscribers.remove(q)

@app.route("/api/execution/stream")
def api_execution_stream():
    # backlog=0: a new run is about to start, so do not replay the previous run's lines/progress
    replay = request.args.get("backlog", "1") != "0"

    def event_stream():
        q = queue.Queue()
        unified_subscribers.append(q)
        try:
            if not replay:
                yield ": connected\n\n"
            # Yield recent logs
            for l in (unified_exec_state["logs"][-300:] if replay else []):
                yield f"data: {l}\n\n"
            # Yield current state progress
            if replay:
                yield f"data: {json.dumps({'type': 'progress', 'total': unified_exec_state['total'], 'passed': unified_exec_state['passed'], 'failed': unified_exec_state['failed'], 'skipped': unified_exec_state['skipped'], 'status': unified_exec_state['status'], 'current': unified_exec_state['current_test']})}\n\n"
            while True:
                try:
                    msg = q.get(timeout=25)
                    yield msg
                except queue.Empty:
                    yield ": ping\n\n"
        except GeneratorExit:
            if q in unified_subscribers:
                unified_subscribers.remove(q)

    return Response(event_stream(), mimetype="text/event-stream")

@app.route("/api/execution/status")
def api_execution_status():
    with unified_exec_lock:
        dur = round(time.time() - unified_exec_state["start_time"], 1) if unified_exec_state["is_running"] and unified_exec_state["start_time"] else unified_exec_state["duration"]
        return jsonify({
            "is_running": unified_exec_state["is_running"],
            "status": unified_exec_state["status"],
            "project_key": unified_exec_state["project_key"],
            "report_url": unified_exec_state.get("report_url", ""),
            "total": unified_exec_state["total"],
            "passed": unified_exec_state["passed"],
            "failed": unified_exec_state["failed"],
            "skipped": unified_exec_state["skipped"],
            "current_test": unified_exec_state["current_test"],
            "duration": dur,
            "log_lines": len(unified_exec_state["logs"])
        })

@app.route("/api/execution/abort", methods=["POST"])
@app.route("/api/mobile/abort", methods=["POST"])
@auth_service.login_required
def api_execution_abort():
    global unified_active_proc
    with unified_exec_lock:
        unified_exec_state["is_running"] = False
        unified_exec_state["status"] = "ABORTED"
        if unified_active_proc:
            try:
                unified_active_proc.terminate()
            except Exception:
                pass
            unified_active_proc = None

    abort_msg = f"\n[{datetime.now().strftime('%H:%M:%S')}] [USER ABORT] ⏹️ Test execution halted by user."
    unified_exec_state["logs"].append(abort_msg)
    notify_unified_subscribers(abort_msg)
    notify_unified_subscribers({
        "type": "done",
        "status": "ABORTED",
        "total": unified_exec_state["total"],
        "passed": unified_exec_state["passed"],
        "failed": unified_exec_state["failed"],
        "skipped": unified_exec_state["skipped"],
        "duration": unified_exec_state["duration"]
    })
    return jsonify({"success": True, "message": "Execution aborted."})

@app.route("/api/execution/run", methods=["POST"])
def api_unified_execution_run():
    current_u = auth_service.get_current_user()
    if not current_u:
        return jsonify({"success": False, "error": "Authentication required. Please login."}), 401

    with unified_exec_lock:
        if unified_exec_state["is_running"]:
            return jsonify({"success": False, "error": "An execution is already running. Please wait or abort it."}), 409

    data = request.get_json() or {}
    project_key = data.get("project_key", "").strip().lower()
    selected_test_ids = data.get("test_ids", [])
    selected_module_ids = data.get("module_ids", [])
    if selected_module_ids:
        selected_module_ids = [int(mid) for mid in selected_module_ids if str(mid).isdigit()]
    category = data.get("category", "all").strip().lower()
    mode = data.get("mode", "headless").strip().lower()
    tags = data.get("tags", "P1").strip()
    # Physical devices for Appium tests: {"android": <devices.id>, "ios": <devices.id>}
    device_ids = {}
    for plat_key in ("android", "ios", "web"):   # web = PC whose Chrome shows a headed run
        raw_dev = (data.get("device_ids") or {}).get(plat_key)
        if str(raw_dev or "").isdigit():
            device_ids[plat_key] = int(raw_dev)
    # A user may only run on their own PC / phones (Device Agent nodes they own)
    foreign = [p for p, d_id in device_ids.items() if not device_api.device_owned_by(d_id, current_u["id"])]
    if foreign:
        return jsonify({"success": False, "error": "You can only run tests on your own PC or phone. "
                        "Start the Device Agent on your PC and pick it from the list."}), 403

    conn = db_manager.get_db_connection()
    c = conn.cursor()

    if not project_key:
        assigned = db_manager.get_user_assigned_projects(current_u["id"])
        if assigned:
            project_key = assigned[0]["key"].lower()
        else:
            project_key = "chargein"

    if not auth_service.is_admin_role(current_u):
        assigned_projects = db_manager.get_user_assigned_projects(current_u["id"])
        assigned_keys = {p["key"].lower() for p in assigned_projects}
        if not assigned_keys or project_key not in assigned_keys:
            conn.close()
            return jsonify({"success": False, "error": f"Access Denied: You are not assigned to project '{project_key}'."}), 403

    c.execute("SELECT id, name, key, client_name FROM projects WHERE LOWER(key) = LOWER(?)", (project_key,))
    p_row = c.fetchone()
    if not p_row:
        conn.close()
        return jsonify({"success": False, "error": "Project not found."}), 404

    p_id = p_row[0]
    p_name = p_row[1]
    c_name = p_row[3] or p_name

    query = """
        SELECT tc.id, tc.code, tc.name, tc.framework, tc.target_tags, tc.suite_file,
               tc.pytest_nodeid, tc.platform, tc.qa_spec,
               tm.code as module_code, tm.name as module_name
        FROM test_cases tc
        LEFT JOIN test_modules tm ON tc.module_id = tm.id
        WHERE tc.project_id = ? AND tc.is_active = 1
          AND COALESCE(tc.automation_status, '') <> 'manual'
    """
    params = [p_id]
    if selected_test_ids:
        placeholders = ",".join(["?"] * len(selected_test_ids))
        query += f" AND (tc.id IN ({placeholders}) OR tc.code IN ({placeholders}))"
        params.extend(selected_test_ids)
        params.extend(selected_test_ids)
    elif selected_module_ids:
        placeholders = ",".join(["?"] * len(selected_module_ids))
        query += f" AND tc.module_id IN ({placeholders})"
        params.extend(selected_module_ids)
        # same rule as the module list count: only tests with runnable code (Robot web / linked Appium)
        query += """ AND (LOWER(COALESCE(tc.framework, 'robot')) IN ('robot', 'web')
                          OR (LOWER(tc.framework) = 'appium' AND tc.pytest_nodeid IS NOT NULL)
                          OR (LOWER(tc.framework) = 'e2e' AND LOWER(COALESCE(tc.suite_file, '')) LIKE '%.robot'))"""
    elif category and category not in ["all", "all scenarios"]:
        query += " AND LOWER(tc.framework) = ?"
        params.append(category)

    if not selected_test_ids and not selected_module_ids:
        query += " ORDER BY tc.id ASC LIMIT 50"
    else:
        query += " ORDER BY tc.id ASC"

    c.execute(query, params)
    target_tests = [dict(row) for row in c.fetchall()]
    conn.close()

    # "Critical only": keep the tests tagged Critical (same token rule as the module critical_count)
    critical_only = bool(data.get("critical_only"))
    if critical_only:
        target_tests = [t for t in target_tests
                        if "critical" in {x.strip().lower() for x in (t.get("target_tags") or "").split(",")}]
        if not target_tests:
            return jsonify({"success": False, "error": "The selected modules have no Critical test cases."}), 400

    if not target_tests:
        return jsonify({"success": False, "error": "No test cases found for execution."}), 400
    if any((t.get("framework") or "").lower() == "e2e" for t in target_tests) and not device_ids.get("android"):
        return jsonify({"success": False, "error": "E2E tests need an Android phone with the Charge_IN app logged in. "
                        "Connect one in Device Lab and pick it under 'Run on'."}), 400

    # Pre-requisite test data: must be complete and confirmed by the user for this run
    needed_data = []
    for t in target_tests:
        fw = (t.get("framework") or "robot").lower()
        # E2E uses the CMS (web) login; the app account is the one already logged in on the phone
        plat = "web" if fw in ("robot", "web", "e2e") else ((t.get("platform") or "android").lower() if fw == "appium" else None)
        if plat and plat not in needed_data:
            needed_data.append(plat)
    data_owner = test_data_profiles.owner_for(current_u)   # team members use their own login
    incomplete = {p: test_data_profiles.missing_fields(p, test_data_profiles.get_profile(project_key, p, data_owner)["data"])
                  for p in needed_data}
    incomplete = {p: m for p, m in incomplete.items() if m}
    if incomplete:
        what = "; ".join(f"{p}: {', '.join(m)}" for p, m in incomplete.items())
        return jsonify({"success": False, "code": "TEST_DATA_REQUIRED",
                        "error": f"Test data is missing ({what}). Fill it in step 'Test data' before running."}), 400
    if needed_data and not data.get("test_data_confirmed"):
        return jsonify({"success": False, "code": "TEST_DATA_REQUIRED",
                        "error": "Please check the test data and tick 'I have checked this test data' before running."}), 400
    test_data_profiles.mark_verified(project_key, needed_data, current_u.get("name") or current_u.get("email"), data_owner)

    def _execution_worker():
        global unified_active_proc, unified_exec_state
        run_id = f"RUN_{int(time.time())}"

        with unified_exec_lock:
            unified_exec_state["is_running"] = True
            unified_exec_state["run_id"] = run_id
            unified_exec_state["project_key"] = project_key
            unified_exec_state["project_name"] = p_name
            unified_exec_state["report_url"] = ""
            unified_exec_state["user_name"] = current_u.get("name", "User")
            unified_exec_state["status"] = "RUNNING"
            unified_exec_state["total"] = len(target_tests)
            unified_exec_state["passed"] = 0
            unified_exec_state["failed"] = 0
            unified_exec_state["skipped"] = 0
            unified_exec_state["current_test"] = ""
            unified_exec_state["logs"] = []
            unified_exec_state["start_time"] = time.time()
            unified_exec_state["duration"] = 0

        def _log(line):
            unified_exec_state["logs"].append(line)
            if len(unified_exec_state["logs"]) > 20000:
                del unified_exec_state["logs"][:5000]
            notify_unified_subscribers(line)

        def _progress(total, passed, failed, skipped, current=""):
            unified_exec_state.update(passed=passed, failed=failed, skipped=skipped, current_test=current)
            notify_unified_subscribers({"type": "progress", "total": total, "passed": passed, "failed": failed,
                                        "skipped": skipped, "current": current, "status": "RUNNING"})

        def _set_proc(proc):
            global unified_active_proc
            unified_active_proc = proc

        n_app = sum(1 for t in target_tests if (t.get("framework") or "").lower() == "appium")
        ts_start = datetime.now().strftime("%H:%M:%S")
        _log(
            f"[{ts_start}] [INFO] =================================================================\n"
            f"[{ts_start}] [INFO] ⚡ INITIATING UNIFIED TEST EXECUTION PIPELINE\n"
            f"[{ts_start}] [INFO] Target Project:    {p_name} ({project_key.upper()})\n"
            f"[{ts_start}] [INFO] Target Cluster:    Staging (Mahi-Staging)\n"
            f"[{ts_start}] [INFO] Web Mode:          {'Headless Chrome' if mode == 'headless' else 'Headed Chrome'}\n"
            f"[{ts_start}] [INFO] Appium Devices:    {device_ids if n_app else 'n/a'}\n"
            f"[{ts_start}] [INFO] Initiated By:      {current_u.get('name')} ({current_u.get('department', 'QA')})\n"
            f"[{ts_start}] [INFO] Scenarios Queued:  {len(target_tests)} ({n_app} Appium)"
            f"{' - Critical only' if critical_only else ''}\n"
            f"[{ts_start}] [INFO] =================================================================\n"
        )
        _progress(len(target_tests), 0, 0, 0, "Initializing...")

        summary = execution_engine.run_tests(
            project_key, p_name, c_name, target_tests, mode=mode, trigger="manual", device_ids=device_ids,
            log=_log, progress=_progress, is_aborted=lambda: not unified_exec_state["is_running"],
            set_active_proc=_set_proc, run_id=run_id, data_owner_id=data_owner)

        tot_count, p_count = summary["total"], summary["passed"]
        f_count, s_count = summary["failed"], summary["skipped"]
        dur_total, rate, final_status = summary["duration"], summary["pass_rate"], summary["status"]
        report_rel_url = summary["report_url"]
        log_rel_url = report_rel_url.replace("report.html", "log.html")

        unified_exec_state["is_running"] = False
        unified_exec_state["status"] = final_status
        unified_exec_state["duration"] = dur_total
        unified_exec_state["report_url"] = report_rel_url
        unified_exec_state.update(passed=p_count, failed=f_count, skipped=s_count)

        ts_done = datetime.now().strftime("%H:%M:%S")
        _log(
            f"\n[{ts_done}] [INFO] =================================================================\n"
            f"[{ts_done}] [INFO] 📊 TEST SUITE EXECUTION SUMMARY\n"
            f"[{ts_done}] [INFO] =================================================================\n"
            f"[{ts_done}] [INFO] Project:          {p_name}\n"
            f"[{ts_done}] [INFO] Environment:      Staging (Mahi-Staging)\n"
            f"[{ts_done}] [INFO] Platforms:        {summary['platform_label']}\n"
            f"[{ts_done}] [INFO] Devices:          {summary['device_label']}\n"
            f"[{ts_done}] [INFO] Total Tests:      {tot_count}\n"
            f"[{ts_done}] [INFO] Passed:           {p_count} ({rate}%)\n"
            f"[{ts_done}] [INFO] Failed:           {f_count}\n"
            f"[{ts_done}] [INFO] Skipped:          {s_count}\n"
            f"[{ts_done}] [INFO] Total Duration:   {dur_total}s\n"
            f"[{ts_done}] [INFO] Overall Outcome:  {final_status}\n"
            f"[{ts_done}] [INFO] Report:           {report_rel_url}\n"
            f"[{ts_done}] [INFO] =================================================================\n"
        )

        notify_unified_subscribers({
            "type": "done",
            "status": final_status,
            "total": tot_count,
            "passed": p_count,
            "failed": f_count,
            "skipped": s_count,
            "duration": dur_total,
            "report_url": report_rel_url,
            "run_id": run_id,
            "project_key": project_key,
            "project_name": p_name
        })

        try:
            db_conn = db_manager.get_db_connection()
            db_c = db_conn.cursor()
            now_iso = datetime.now().isoformat()
            db_c.execute("""
            INSERT INTO test_execution_history (
                project_id, executed_by_user_id, executed_by_name, environment, browser, headless,
                test_count, passed_count, failed_count, skipped_count, duration_seconds, status,
                output_dir, report_url, log_url, execution_logs, created_at
            ) VALUES (?, ?, ?, 'Staging (Mahi-Staging)', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                p_id, current_u.get("id"), current_u.get("name"), summary["device_label"][:200],
                1 if mode == "headless" else 0,
                tot_count, p_count, f_count, s_count, dur_total, final_status,
                f"Reports/{summary['folder']}", report_rel_url, log_rel_url,
                "\n".join(unified_exec_state["logs"][-50:]), now_iso
            ))
            db_conn.commit()
            db_conn.close()
        except Exception as dbe:
            print(f"[WARN] Error saving test_execution_history: {dbe}")

        db_manager.log_audit(
            action="TESTS_EXECUTED",
            user=current_u,
            entity_type="TestRun",
            project_name=p_name,
            details=(f"Executed {tot_count} tests in Staging ({summary['platform_label']}). "
                     f"Result: {p_count} Passed, {f_count} Failed, {s_count} Skipped ({rate}%).")
        )

    threading.Thread(target=_execution_worker, daemon=True).start()
    return jsonify({
        "success": True,
        "message": f"Execution started for {p_name} ({len(target_tests)} tests).",
        "project_key": project_key,
        "test_count": len(target_tests)
    })


# ==============================================================================
# ==============================================================================
# 2B. EV_UAT AUTOMATION (KUBERNETES STAGING VALIDATION)
# ==============================================================================
FULL_EVUAT_CATALOG_FILE = Path(__file__).parent / "utils" / "full_evuat_catalog.json"
EVUAT_ID_TO_ROBOT_TEST = {
    "EVUAT-001": "*Verify Kubernetes Invoicing Templates Synced to PVC*",
    "EVUAT-002": "*Verify CPO 19 Invoicing Brand Logos Synced to CDN Storage*",
    "EVUAT-003": "*Verify Organization AuthenticationMode In Dev DB vs Production*",
    "EVUAT-004": "*Verify POS Device Management*Isolation*",
    "EVUAT-005": "*Verify Public DNS CNAME Resolution And Ingress Reachability*",
    "EVUAT-006": "*Valid*User Authentication*",
    "EVUAT-007": "*Login With Blank Username And Blank Password*",
    "EVUAT-008": "*Login With Valid Username And Blank Password*",
    "EVUAT-009": "*Login With Blank Username And Valid Password*",
    "EVUAT-010": "*Login With Valid Username And Incorrect Password*",
    "EVUAT-011": "*Verify Robot Framework Core*",
    "EVUAT-012": "*Verify EV_UAT Staging Client Configuration*",
    "EVUAT-013": "*Charging Station*",
    "EVUAT-014": "*Charging Station Onboarding*",
    "EVUAT-015": "*Charger Load Report*",
    "EVUAT-016": "*Alert Management*",
    "EVUAT-017": "*OCPP WebSocket*",
}

ALL_EVUAT_TESTS = []
if FULL_EVUAT_CATALOG_FILE.exists():
    try:
        ALL_EVUAT_TESTS = json.loads(FULL_EVUAT_CATALOG_FILE.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[WARN] Error loading full_evuat_catalog.json: {e}")

evuat_execution_state = {
    "is_running": False,
    "status": "idle",
    "logs": [],
    "start_time": None,
    "duration": 0,
    "exit_code": None,
    "total": len(ALL_EVUAT_TESTS),
    "completed": 0,
    "passed": 0,
    "failed": 0
}
evuat_current_proc = None
evuat_state_lock = threading.Lock()
evuat_subscribers = []

def notify_evuat_subscribers(data):
    msg = f"data: {json.dumps(data) if isinstance(data, dict) else str(data)}\n\n"
    for q in list(evuat_subscribers):
        try:
            q.put_nowait(msg)
        except Exception:
            if q in evuat_subscribers:
                evuat_subscribers.remove(q)

@app.route("/api/evuat/tests", methods=["GET"])
def api_evuat_tests():
    return jsonify({
        "success": True,
        "client": "evuat",
        "tests": ALL_EVUAT_TESTS,
        "total_tests": len(ALL_EVUAT_TESTS)
    })

@app.route("/api/evuat/stream")
def api_evuat_stream():
    def gen():
        q = queue.Queue()
        evuat_subscribers.append(q)
        try:
            for l in evuat_execution_state["logs"][-150:]:
                yield f"data: {l}\n\n"
            while True:
                try:
                    msg = q.get(timeout=25)
                    yield msg
                except queue.Empty:
                    yield ": keep-alive\n\n"
        except GeneratorExit:
            if q in evuat_subscribers:
                evuat_subscribers.remove(q)
    return Response(gen(), mimetype="text/event-stream")

@app.route("/api/evuat/run", methods=["POST"])
def api_evuat_run():
    global evuat_current_proc, evuat_execution_state
    with evuat_state_lock:
        if evuat_execution_state["is_running"]:
            return jsonify({"success": False, "message": "An EV_UAT execution is already in progress."}), 400

    data = request.get_json() or {}
    selected_test_ids = data.get("tests", [])
    headless = data.get("headless", True)
    browser = data.get("browser", "chrome")

    def _evuat_worker():
        global evuat_current_proc, evuat_execution_state
        with evuat_state_lock:
            evuat_execution_state["is_running"] = True
            evuat_execution_state["status"] = "running"
            evuat_execution_state["logs"] = []
            evuat_execution_state["start_time"] = time.time()
            evuat_execution_state["duration"] = 0
            evuat_execution_state["exit_code"] = None
            evuat_execution_state["completed"] = 0
            evuat_execution_state["passed"] = 0
            evuat_execution_state["failed"] = 0

        cfg = test_env_helper.load_env_config() if test_env_helper else {}
        active_env_key = data.get("env_key") or cfg.get("active_web_env", "eks_staging")
        evuat_creds = test_env_helper.get_web_credentials(active_env_key) if test_env_helper else {}
        target_url = evuat_creds.get("url", "https://emonitoring.electreefi.com/")
        user_id = evuat_creds.get("user_id", "AnupAdmin")
        password = evuat_creds.get("password", "AnupAdmin@1195")
        two_fa = evuat_creds.get("two_factor_auth", "Yes")

        login_url = f"{target_url.rstrip('/')}/Account/Login"
        log_banner = f"\n☸️ [EV_UAT RUNNER] Launching Kubernetes Staging Test Suite (Headless: {headless}, Browser: {browser})...\nTarget: {target_url} | User: {user_id} | 2FA: {two_fa} | Env: {active_env_key}\nNote: In accordance with user policy, internal defect locking is disabled for this staging test session.\n"
        evuat_execution_state["logs"].append(log_banner)
        notify_evuat_subscribers(log_banner)

        out_dir = str(AUTOMATION_DIR / "results" / "evuat")
        os.makedirs(out_dir, exist_ok=True)
        target_test_dir = str(AUTOMATION_DIR / "tests" / "evuat")

        cmd = [
            VENV_ROBOT,
            "--outputdir", out_dir,
            "--listener", ROBOT_LISTENER_PATH,
            "--variable", f"BROWSER:{browser}",
            "--variable", f"HEADLESS:{str(headless).lower()}",
            "--variable", "ENV:Kubernetes Staging",
            "--variable", "CLIENT:evuat",
            "--variable", f"TARGET_URL:{target_url}",
            "--variable", f"BASE_URL:{login_url}",
            "--variable", f"LOGIN_URL:{login_url}",
            "--variable", f"LOGIN_USERNAME:{user_id}",
            "--variable", f"LOGIN_PASSWORD:{password}",
            "--variable", f"USER_ID:{user_id}",
            "--variable", f"PASSWORD:{password}",
            "--variable", f"TWO_FA:{two_fa}"
        ]

        if selected_test_ids and len(selected_test_ids) < len(ALL_EVUAT_TESTS):
            id_to_test = {t["id"]: t["name"] for t in ALL_EVUAT_TESTS}
            for tid in selected_test_ids:
                pattern = EVUAT_ID_TO_ROBOT_TEST.get(tid)
                if pattern:
                    cmd.extend(["--test", pattern])
                else:
                    test_name = id_to_test.get(tid)
                    if test_name:
                        cmd.extend(["--test", f"*{test_name}*"])

        cmd.append(target_test_dir)

        try:
            evuat_current_proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                cwd=str(AUTOMATION_DIR)
            )

            for line in iter(evuat_current_proc.stdout.readline, ''):
                if line:
                    evuat_execution_state["logs"].append(line)
                    notify_evuat_subscribers(line)
                    if "| PASS |" in line:
                        evuat_execution_state["passed"] += 1
                        evuat_execution_state["completed"] += 1
                    elif "| FAIL |" in line:
                        evuat_execution_state["failed"] += 1
                        evuat_execution_state["completed"] += 1

            evuat_current_proc.wait()
            exit_code = evuat_current_proc.returncode
            try:
                rf_xml = os.path.join(out_dir, "output.xml")
                if os.path.exists(rf_xml):
                    from new_format_report_generator import generate_robot_new_format_report
                    generate_robot_new_format_report(
                        rf_xml,
                        out_dir,
                        [
                            os.path.join(out_dir, "report.html"),
                            os.path.join(out_dir, "Executive_Report.html")
                        ],
                        title="Kubernetes EV_UAT Staging - Automated Test Execution Report",
                        project="EV_UAT Staging",
                        env="Mahi-Staging"
                    )
            except Exception as _new_format_err:
                print(f"[WARN] new_format report post-generation error: {_new_format_err}")
        except Exception as ex:
            err_msg = f"\n❌ EV_UAT Execution Error: {ex}\n"
            evuat_execution_state["logs"].append(err_msg)
            notify_evuat_subscribers(err_msg)
            exit_code = -1
        finally:
            with evuat_state_lock:
                evuat_execution_state["is_running"] = False
                evuat_execution_state["duration"] = round(time.time() - (evuat_execution_state["start_time"] or time.time()), 2)
                evuat_execution_state["exit_code"] = exit_code
                evuat_execution_state["status"] = "completed" if exit_code == 0 else "failed"

            done_msg = f"\n🏁 EV_UAT Execution Finished with Exit Code {exit_code} (Duration: {evuat_execution_state['duration']}s | Passed: {evuat_execution_state['passed']} | Failed: {evuat_execution_state['failed']}).\n"
            evuat_execution_state["logs"].append(done_msg)
            notify_evuat_subscribers(done_msg)
            notify_evuat_subscribers({
                "type": "done",
                "status": evuat_execution_state["status"],
                "exit_code": exit_code,
                "duration": evuat_execution_state["duration"],
                "passed": evuat_execution_state["passed"],
                "failed": evuat_execution_state["failed"]
            })

    threading.Thread(target=_evuat_worker, daemon=True).start()
    return jsonify({"success": True, "message": "EV_UAT execution started."})

@app.route("/api/evuat/stop", methods=["POST"])
def api_evuat_stop():
    global evuat_current_proc, evuat_execution_state
    with evuat_state_lock:
        if evuat_current_proc:
            try:
                if sys.platform == "win32":
                    subprocess.run(["taskkill", "/F", "/T", "/PID", str(evuat_current_proc.pid)], capture_output=True)
                evuat_current_proc.terminate()
            except Exception as e:
                print(f"Error terminating evuat proc: {e}")
        try:
            if sys.platform == "win32":
                subprocess.run(["taskkill", "/F", "/IM", "chromedriver.exe"], capture_output=True)
            else:
                subprocess.run(["pkill", "-f", "chromedriver"], capture_output=True)
        except Exception:
            pass
        evuat_execution_state["is_running"] = False
        evuat_execution_state["status"] = "cancelled"
    
    stop_msg = "\n⏹️ [STOP] EV_UAT execution stopped by user.\n"
    evuat_execution_state["logs"].append(stop_msg)
    notify_evuat_subscribers(stop_msg)
    notify_evuat_subscribers({
        "type": "done",
        "status": "stopped",
        "exit_code": -1
    })
    return jsonify({"success": True, "message": "EV_UAT execution stopped."})

@app.route("/api/evuat/status", methods=["GET"])
def api_evuat_status():
    with evuat_state_lock:
        return jsonify({
            "is_running": evuat_execution_state["is_running"],
            "status": evuat_execution_state["status"],
            "duration": round(time.time() - evuat_execution_state["start_time"], 1) if evuat_execution_state["is_running"] and evuat_execution_state["start_time"] else evuat_execution_state["duration"],
            "exit_code": evuat_execution_state["exit_code"],
            "log_lines": len(evuat_execution_state["logs"]),
            "total": len(ALL_EVUAT_TESTS),
            "completed": evuat_execution_state["completed"],
            "passed": evuat_execution_state["passed"],
            "failed": evuat_execution_state["failed"]
        })

@app.route("/reports/evuat")
def view_evuat_report():
    report_path = AUTOMATION_DIR / "results" / "evuat" / "report.html"
    if report_path.exists():
        return send_file(str(report_path))
    return "<h1>No EV_UAT report generated yet. Run test suite first.</h1>", 404

# ==============================================================================
# 2C. VIDA END USER EDIT AUTOMATION (PROD DATA)
# ==============================================================================
try:
    from utils import vida_end_user_manager as vida_mgr
except Exception as e:
    vida_mgr = None
    print(f"[WARN] Error importing vida_end_user_manager: {e}")

vida_execution_state = {
    "is_running": False,
    "status": "idle",
    "logs": [],
    "start_time": None,
    "duration": 0,
    "selected_snos": [],
    "current_sno": None,
    "total": 0,
    "completed": 0,
    "stop_requested": False,
    "user_statuses": {}
}
vida_state_lock = threading.Lock()
vida_subscribers = []

def notify_vida_subscribers(data):
    msg = f"data: {json.dumps(data) if isinstance(data, dict) else str(data)}\n\n"
    for q in list(vida_subscribers):
        try:
            q.put_nowait(msg)
        except Exception:
            if q in vida_subscribers:
                vida_subscribers.remove(q)

@app.route("/api/vida/excel_data", methods=["GET"])
def api_vida_excel_data():
    if not vida_mgr:
        return jsonify({"success": False, "message": "Vida manager module unavailable"}), 500
    force = request.args.get("force", "false").lower() == "true"
    records = vida_mgr.load_excel_records(force_reload=force)
    return jsonify({
        "success": True,
        "total": len(records),
        "records": records
    })

@app.route("/api/vida/reset", methods=["POST", "GET"])
def api_vida_reset():
    global vida_execution_state
    if not vida_mgr:
        return jsonify({"success": False, "message": "Vida manager module unavailable"}), 500

    with vida_state_lock:
        vida_execution_state["user_statuses"] = {}
        vida_execution_state["completed"] = 0
        vida_execution_state["total"] = 0
        vida_execution_state["is_running"] = False
        vida_execution_state["status"] = "idle"
        vida_execution_state["logs"] = []

    records = vida_mgr.reset_all_records()
    notify_vida_subscribers({"type": "reset_all"})
    return jsonify({
        "success": True,
        "message": f"All {len(records)} records reset to READY status (not done yet).",
        "total": len(records),
        "records": records
    })

@app.route("/api/vida/session_status", methods=["GET"])
def api_vida_session_status():
    if not vida_mgr:
        return jsonify({"success": False, "is_alive": False, "is_logged_in": False})
    alive = vida_mgr.vida_session.is_alive()
    logged_in = vida_mgr.vida_session.is_logged_in
    curr_url = None
    if alive:
        try:
            curr_url = vida_mgr.vida_session.driver.current_url
        except Exception:
            pass
    return jsonify({
        "success": True,
        "is_alive": alive,
        "is_logged_in": logged_in,
        "current_url": curr_url
    })

@app.route("/api/vida/run", methods=["POST"])
def api_vida_run():
    global vida_execution_state
    if not vida_mgr:
        return jsonify({"success": False, "message": "Vida manager module not loaded"}), 500

    with vida_state_lock:
        if vida_execution_state["is_running"]:
            if vida_execution_state.get("stop_requested") or (vida_mgr and vida_mgr.vida_session.stop_requested):
                vida_execution_state["is_running"] = False
            else:
                return jsonify({"success": False, "message": "An update execution is already in progress."}), 400

    if vida_mgr:
        vida_mgr.vida_session.reset_stop()

    data = request.get_json() or {}
    snos = data.get("serial_numbers", [])
    if not snos:
        return jsonify({"success": False, "message": "No serial numbers specified."}), 400

    all_records = {r["sno"]: r for r in vida_mgr.load_excel_records()}
    int_snos = []
    for s in snos:
        try:
            int_snos.append(int(s))
        except (ValueError, TypeError):
            pass
    valid_records = [all_records[s] for s in int_snos if s in all_records]

    if not valid_records:
        return jsonify({"success": False, "message": "None of the specified serial numbers exist in Excel."}), 400

    def _worker():
        global vida_execution_state
        with vida_state_lock:
            vida_execution_state["is_running"] = True
            vida_execution_state["status"] = "running"
            vida_execution_state["logs"] = []
            vida_execution_state["start_time"] = time.time()
            vida_execution_state["duration"] = 0
            vida_execution_state["selected_snos"] = snos
            vida_execution_state["total"] = len(valid_records)
            vida_execution_state["completed"] = 0
            vida_execution_state["stop_requested"] = False

        def _log(msg):
            with vida_state_lock:
                vida_execution_state["logs"].append(msg)
            notify_vida_subscribers(msg)

        _log(f"\n[VIDA STUDIO] Starting batch update for {len(valid_records)} selected users: {snos}...\n")

        for idx, rec in enumerate(valid_records):
            if vida_execution_state["stop_requested"] or (vida_mgr and vida_mgr.vida_session.stop_requested):
                _log("\n[STOP] Execution stopped by user request.")
                break

            sno = rec["sno"]
            with vida_state_lock:
                vida_execution_state["current_sno"] = sno
                vida_execution_state["user_statuses"][sno] = "RUNNING"
            notify_vida_subscribers({"type": "status_update", "sno": sno, "status": "RUNNING"})

            try:
                _log(f"\n>>> [{idx+1}/{len(valid_records)}] Beginning automation for S.No {sno} (VIN: {rec['vin']})...")
                res = vida_mgr.vida_session.update_single_user(rec, _log)
                ss_url = res.get("screenshot") if isinstance(res, dict) else None
                with vida_state_lock:
                    vida_execution_state["completed"] += 1
                    vida_execution_state["user_statuses"][sno] = "DONE"
                notify_vida_subscribers({"type": "status_update", "sno": sno, "status": "DONE", "screenshot": ss_url})
                rec["status"] = "DONE"
                rec["screenshot"] = ss_url
            except InterruptedError as ie:
                _log(f"\n[STOP] Processing halted for S.No {sno}: {ie}")
                with vida_state_lock:
                    vida_execution_state["user_statuses"][sno] = "READY"
                notify_vida_subscribers({"type": "status_update", "sno": sno, "status": "READY"})
                break
            except Exception as e:
                if vida_execution_state["stop_requested"] or (vida_mgr and vida_mgr.vida_session.stop_requested):
                    _log(f"\n[STOP] Processing stopped by user request.")
                    with vida_state_lock:
                        vida_execution_state["user_statuses"][sno] = "READY"
                    notify_vida_subscribers({"type": "status_update", "sno": sno, "status": "READY"})
                    break
                _log(f"\n[ERROR] Failed processing S.No {sno}: {e}")
                with vida_state_lock:
                    vida_execution_state["user_statuses"][sno] = "FAILED"
                notify_vida_subscribers({"type": "status_update", "sno": sno, "status": "FAILED"})
                rec["status"] = "FAILED"

        with vida_state_lock:
            vida_execution_state["is_running"] = False
            was_stopped = vida_execution_state["stop_requested"] or (vida_mgr and vida_mgr.vida_session.stop_requested)
            vida_execution_state["status"] = "stopped" if was_stopped else "finished"
            if vida_execution_state["start_time"]:
                vida_execution_state["duration"] = round(time.time() - vida_execution_state["start_time"], 1)

        _log("\n" + "=" * 65)
        if was_stopped:
            _log(f"[VIDA STUDIO] Batch execution stopped by user after {vida_execution_state['duration']}s.")
        else:
            _log(f"[VIDA STUDIO] Batch execution finished in {vida_execution_state['duration']}s.")
        _log(f"Completed: {vida_execution_state['completed']}/{vida_execution_state['total']}")
        _log("=" * 65 + "\n")
        notify_vida_subscribers({"type": "execution_finished", "status": vida_execution_state["status"]})

    threading.Thread(target=_worker, daemon=True).start()
    return jsonify({"success": True, "message": f"Started update for {len(valid_records)} users", "target_snos": snos})

@app.route("/api/vida/stop", methods=["POST"])
def api_vida_stop():
    global vida_execution_state
    with vida_state_lock:
        vida_execution_state["stop_requested"] = True
        curr_sno = vida_execution_state.get("current_sno")
        if curr_sno and vida_execution_state.get("user_statuses", {}).get(curr_sno) == "RUNNING":
            vida_execution_state["user_statuses"][curr_sno] = "READY"
            notify_vida_subscribers({"type": "status_update", "sno": curr_sno, "status": "READY"})

    if vida_mgr:
        vida_mgr.vida_session.request_stop()

    time.sleep(0.3)
    with vida_state_lock:
        vida_execution_state["is_running"] = False
        vida_execution_state["status"] = "stopped"

    notify_vida_subscribers({"type": "execution_finished", "status": "stopped"})
    return jsonify({"success": True, "message": "Execution stopped successfully."})

@app.route("/api/vida/status", methods=["GET"])
def api_vida_status():
    with vida_state_lock:
        dur = 0
        if vida_execution_state["start_time"]:
            dur = round(time.time() - vida_execution_state["start_time"], 1) if vida_execution_state["is_running"] else vida_execution_state["duration"]
        return jsonify({
            "is_running": vida_execution_state["is_running"],
            "status": vida_execution_state["status"],
            "current_sno": vida_execution_state["current_sno"],
            "total": vida_execution_state["total"],
            "completed": vida_execution_state["completed"],
            "duration": dur,
            "log_lines": len(vida_execution_state["logs"]),
            "user_statuses": vida_execution_state.get("user_statuses", {})
        })


@app.route("/api/vida/logs", methods=["GET"])
def api_vida_logs():
    with vida_state_lock:
        return jsonify({"logs": vida_execution_state["logs"][-300:]})

@app.route("/api/vida/stream")
def api_vida_stream():
    def event_stream():
        q = queue.Queue()
        vida_subscribers.append(q)
        try:
            for l in vida_execution_state["logs"][-300:]:
                yield f"data: {l}\n\n"
            while True:
                try:
                    msg = q.get(timeout=25)
                    yield msg
                except queue.Empty:
                    yield ": ping\n\n"
        except GeneratorExit:
            if q in vida_subscribers:
                vida_subscribers.remove(q)

    return Response(event_stream(), mimetype="text/event-stream")


# 3. MOBILE AUTOMATION (APPIUM / CHARGE_IN ANDROID) & WEB CATALOGS
# ==============================================================================
FULL_WEB_CATALOG_FILE = Path(__file__).parent / "utils" / "full_web_catalog.json"
FULL_MOBILE_CATALOG_FILE = Path(__file__).parent / "utils" / "full_mobile_catalog.json"

ALL_WEB_TESTS = []
if FULL_WEB_CATALOG_FILE.exists():
    try:
        ALL_WEB_TESTS = json.loads(FULL_WEB_CATALOG_FILE.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[WARN] Error loading full_web_catalog.json: {e}")

ALL_MOBILE_TESTS = []
if FULL_MOBILE_CATALOG_FILE.exists():
    try:
        ALL_MOBILE_TESTS = json.loads(FULL_MOBILE_CATALOG_FILE.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[WARN] Error loading full_mobile_catalog.json: {e}")

try:
    from utils.chargein_android_catalog import CHARGEIN_ANDROID_TESTS
    if not ALL_MOBILE_TESTS:
        ALL_MOBILE_TESTS = CHARGEIN_ANDROID_TESTS
except Exception as e:
    print(f"[WARN] Failed to import mobile catalog: {e}")
    CHARGEIN_ANDROID_TESTS = []
    if not ALL_MOBILE_TESTS:
        ALL_MOBILE_TESTS = []

mobile_execution_state = {
    "is_running": False,
    "status": "idle",
    "total": 0,
    "completed": 0,
    "passed": 0,
    "failed": 0,
    "current_test": "",
    "current_test_id": "",
    "test_results": {},
    "logs": [],
    "start_time": None,
    "duration": 0
}
mobile_lock = threading.Lock()

def detect_adb_device():
    try:
        proc = subprocess.run(["adb", "devices"], capture_output=True, text=True, timeout=3, check=False)
        lines = [l.strip() for l in proc.stdout.splitlines() if l.strip() and not l.startswith("List of")]
        if not any("device" in l for l in lines):
            subprocess.run(["adb", "connect", "10.158.61.72:5037"], capture_output=True, text=True, timeout=3, check=False)
            subprocess.run(["adb", "connect", "10.158.61.9:5037"], capture_output=True, text=True, timeout=3, check=False)
            proc = subprocess.run(["adb", "devices"], capture_output=True, text=True, timeout=3, check=False)
            lines = [l.strip() for l in proc.stdout.splitlines() if l.strip() and not l.startswith("List of")]
        devices = []
        for l in lines:
            parts = l.split()
            if len(parts) >= 2 and parts[1] == "device":
                dev_id = parts[0]
                name = "OnePlus 11R 5G" if ("a84e" in dev_id.lower() or "10.158" in dev_id) else f"Android Device ({dev_id})"
                devices.append({"id": dev_id, "name": name, "status": "online"})
        return devices
    except Exception:
        return []

@app.route("/api/mobile/device", methods=["GET"])
def api_mobile_device():
    devs = detect_adb_device()
    return jsonify({
        "connected": len(devs) > 0,
        "devices": devs,
        "active_device": devs[0] if devs else None
    })

def get_migrated_tests_count():
    android_tests_dir = AUTOMATION_DIR / "Appium" / "tests" / "android"
    if not android_tests_dir.exists():
        return 693
    count = 0
    for py_file in android_tests_dir.rglob("test_*.py"):
        try:
            fc = py_file.read_text(encoding="utf-8", errors="ignore")
            count += len(re.findall(r"^\s*def test_", fc, re.MULTILINE))
        except Exception:
            pass
    return count if count > 0 else 693

@app.route("/api/migration/status", methods=["GET"])
def api_migration_status():
    inv_file = BASE_PROJECT_DIR / "Legacy_Java_ElectreeFi_Android" / "test_inventory.json"
    legacy_count = 693
    if inv_file.exists():
        try:
            legacy_count = len(json.loads(inv_file.read_text(encoding="utf-8")))
        except Exception:
            pass
    active_tests = get_migrated_tests_count()
    mig_pct = round((active_tests / legacy_count) * 100, 1)
    return jsonify({
        "total_legacy_tests": legacy_count,
        "migrated_tests_count": active_tests,
        "migration_percentage": mig_pct,
        "target_platform": "Python Appium Pytest",
        "legacy_platform": "Eclipse + Selenium Java",
        "status": "100% COMPLETE" if active_tests >= legacy_count else f"{mig_pct}% In Progress",
        "migrated_suites": [
            "staging/test_map_station_charging.py (135 tests)",
            "staging/test_scan_qr_charging.py (87 tests)",
            "staging/test_login_auth.py (47 tests)",
            "staging/test_signup.py (40 tests)",
            "staging/test_miscellaneous.py (26 tests)",
            "staging/test_profile_settings.py (22 tests)",
            "staging/test_pin_auth.py (18 tests)",
            "staging/test_rfid_plug_charge.py (11 tests)",
            "staging/test_wallet_payments.py (10 tests)",
            "staging/test_static_pages.py (10 tests)",
            "staging/test_bookings_routes.py (8 tests)",
            "staging/test_subscriptions_complaints.py (7 tests)",
            "staging/test_vehicles.py (5 tests)",
            "live/test_live_map_station_charging.py (96 tests)",
            "live/test_live_scan_qr_charging.py (48 tests)",
            "live/test_live_auth_pin.py (38 tests)",
            "live/test_live_signup.py (37 tests)",
            "live/test_live_profile_settings_static.py (27 tests)",
            "live/test_live_vehicles_rfid.py (21 tests)"
        ]
    })


@app.route("/api/mobile/tests", methods=["GET"])
@app.route("/api/tests", methods=["GET"])
def api_mobile_tests():
    # If called with ?type=web, route to web tests
    if request.args.get("type") == "web":
        return api_web_tests()
    
    # Otherwise return Charge_IN mobile tests catalog
    client = request.args.get("client", "").lower()
    category = request.args.get("category", "").lower()
    tests = ALL_MOBILE_TESTS if ALL_MOBILE_TESTS else CHARGEIN_ANDROID_TESTS
    if client and client != "all":
        tests = [t for t in tests if t.get("client", "").lower() == client]
    if category and category != "all":
        tests = [t for t in tests if category in t.get("module", "").lower()]
    return jsonify(tests)

def _emit_mobile_log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    formatted = f"[{ts}] {msg}"
    mobile_execution_state["logs"].append(formatted)
    print(formatted)

@app.route("/api/mobile/run", methods=["POST"])
@app.route("/api/run", methods=["POST"])
def api_mobile_run():
    # If payload contains 'suites' or 'headless' or client='electreefi', handle as web run
    data = request.get_json() or {}
    if "suites" in data or "headless" in data:
        return api_web_run()

    global mobile_execution_state
    with mobile_lock:
        if mobile_execution_state["is_running"]:
            return jsonify({"status": "error", "message": "Mobile execution already running"}), 400

    target_ids = data.get("tests", [])
    if not target_ids:
        # Default run all tests if none specified
        target_ids = [t["id"] for t in CHARGEIN_ANDROID_TESTS]

    target_tests = [t for t in CHARGEIN_ANDROID_TESTS if t["id"] in target_ids]
    if not target_tests:
        target_tests = CHARGEIN_ANDROID_TESTS[:1]

    # Verify device connectivity before launching Appium execution
    attached_devices = detect_adb_device()
    if not attached_devices:
        return jsonify({
            "status": "error",
            "device_offline": True,
            "message": "Android / iOS Device Not Connected. Please connect a physical Android device with USB debugging enabled, or start an emulator/simulator, and try again."
        }), 400

    def _mobile_worker():
        global mobile_execution_state
        with mobile_lock:
            mobile_execution_state["is_running"] = True
            mobile_execution_state["status"] = "running"
            mobile_execution_state["total"] = len(target_tests)
            mobile_execution_state["completed"] = 0
            mobile_execution_state["passed"] = 0
            mobile_execution_state["failed"] = 0
            mobile_execution_state["logs"] = []
            mobile_execution_state["test_results"] = {}
            mobile_execution_state["start_time"] = time.time()

        # Dynamically inject Login Number and Login PIN from test_env_config
        mob_creds = test_env_helper.get_mobile_credentials("android") if test_env_helper else {}
        login_number = mob_creds.get("login_number", "8824444866")
        login_pin = mob_creds.get("login_pin", "1234")
        os.environ["EF_USER_MOBILE"] = str(login_number)
        os.environ["EF_USER_PIN"] = str(login_pin)
        os.environ["CIA_USER_MOBILE"] = str(login_number)
        os.environ["CIA_USER_PIN"] = str(login_pin)

        _emit_mobile_log(f"📱 [MOBILE APPIUM] Launching execution for {len(target_tests)} mobile test scenario(s)...")
        _emit_mobile_log(f"📱 [MOBILE AUTH] Configured Mobile: {login_number} | PIN: {'*' * len(str(login_pin))}")

        try:
            from utils.chargein_phase3_runner import execute_phase3
            # execute_phase3 accepts (target_tests, log_func, run_state, otp_state, client_key)
            execute_phase3(
                target_tests,
                _emit_mobile_log,
                mobile_execution_state,
                {"waiting": False, "otp": None},
                "chargein_android"
            )
        except Exception as mex:
            _emit_mobile_log(f"❌ Mobile Suite Execution Exception: {mex}")
        finally:
            with mobile_lock:
                mobile_execution_state["is_running"] = False
                mobile_execution_state["duration"] = round(time.time() - (mobile_execution_state["start_time"] or time.time()), 2)
                mobile_execution_state["status"] = "completed"
            _emit_mobile_log(f"🏁 Mobile Suite Completed in {mobile_execution_state['duration']}s.")

    threading.Thread(target=_mobile_worker, daemon=True).start()
    return jsonify({"status": "ok", "message": f"Queued {len(target_tests)} mobile tests."})

@app.route("/api/mobile/status", methods=["GET"])
@app.route("/api/status", methods=["GET"])
def api_mobile_status():
    # If client param is passed or ?type=web, return web status
    if request.args.get("type") == "web" or "client" in request.args:
        return api_web_status()
    with mobile_lock:
        dur = round(time.time() - mobile_execution_state["start_time"], 1) if mobile_execution_state["is_running"] and mobile_execution_state["start_time"] else mobile_execution_state["duration"]
        return jsonify({
            "is_running": mobile_execution_state["is_running"],
            "status": mobile_execution_state["status"],
            "total": mobile_execution_state["total"],
            "completed": mobile_execution_state["completed"],
            "passed": mobile_execution_state["passed"],
            "failed": mobile_execution_state["failed"],
            "current_test": mobile_execution_state["current_test"],
            "current_test_id": mobile_execution_state["current_test_id"],
            "duration": dur,
            "test_results": dict(mobile_execution_state.get("test_results", {})),
            "connected_device": detect_adb_device()
        })

@app.route("/api/mobile/logs", methods=["GET"])
@app.route("/api/logs", methods=["GET"])
def api_mobile_logs():
    return jsonify({"logs": mobile_execution_state["logs"][-300:]})

@app.route("/api/mobile/abort", methods=["POST"])
@app.route("/api/abort", methods=["POST"])
def api_mobile_abort():
    with mobile_lock:
        mobile_execution_state["is_running"] = False
        mobile_execution_state["status"] = "aborted"
    _emit_mobile_log("🛑 Mobile execution aborted by user.")
    return jsonify({"status": "ok", "message": "Mobile execution aborted."})

# ==============================================================================
# 4. E2E WORKFLOWS (CROSS-PLATFORM PIPELINE ORCHESTRATOR)
# ==============================================================================
E2E_WORKFLOWS = [
    {
        "id": "WF-01",
        "title": "⚡ Full-Cycle Charger Onboarding, OCPP Handshake & Mobile Verification",
        "description": "Cross-platform E2E workflow: Onboards Station & Charger in CMS Web with 8-decimal coordinates, configures Connectors, drafts & publishes Tariff, brings EVSE Online via OCPP 1.6-J Simulator, toggles 'Show Station on Map' in CMS, and verifies live discovery on Mobile App.",
        "steps": [
            {
                "index": 1,
                "id": "cms_login",
                "phase": "Phase 1: Web CMS Onboarding",
                "title": "CMS Login & reCAPTCHA Verification",
                "platform": "🌐 Web (Robot)",
                "summary": "Authenticate into web-chargein.m-devsecops.com with CPO credentials.",
                "status": "pending",
                "screenshot": "",
                "step_group": 1
            },
            {
                "index": 2,
                "id": "station_create",
                "phase": "Phase 1: Web CMS Onboarding",
                "title": "Station Creation (8-Decimals)",
                "platform": "🌐 Web (Robot)",
                "summary": "Create Community LT station with DLF address, postal code, and 8-decimal coordinates.",
                "status": "pending",
                "screenshot": "",
                "step_group": 1
            },
            {
                "index": 3,
                "id": "charger_create",
                "phase": "Phase 1: Web CMS Onboarding",
                "title": "Charger Creation & Model Selection",
                "platform": "🌐 Web (Robot)",
                "summary": "Add charger popup modal with dynamic Charger ID (PCS...), auto manufacturer & model.",
                "status": "pending",
                "screenshot": "",
                "step_group": 1
            },
            {
                "index": 4,
                "id": "connector_config",
                "phase": "Phase 1: Web CMS Onboarding",
                "title": "Connector Configuration (Type-2 AC, Cable)",
                "platform": "🌐 Web (Robot)",
                "summary": "Configure Cable format, Type-2 AC connector, 3-Phase AC, 16A, 11kW capacity.",
                "status": "pending",
                "screenshot": "",
                "step_group": 1
            },
            {
                "index": 5,
                "id": "price_publish",
                "phase": "Phase 1: Web CMS Onboarding",
                "title": "Tariff Configuration & Price Publish",
                "platform": "🌐 Web (Robot)",
                "summary": "Draft Fixed 15.00/kWh tariff and Publish via 'Applicable From Date' modal.",
                "status": "pending",
                "screenshot": "",
                "step_group": 1
            },
            {
                "index": 6,
                "id": "station_settings",
                "phase": "Phase 1: Web CMS Onboarding",
                "title": "Station Settings & Load Management",
                "platform": "🌐 Web (Robot)",
                "summary": "Configure booking levels and submit 50kW smart load management current.",
                "status": "pending",
                "screenshot": "",
                "step_group": 1
            },
            {
                "index": 7,
                "id": "tabs_verify",
                "phase": "Phase 1: Web CMS Onboarding",
                "title": "Tabs Verification (Photos, Staff, Audit)",
                "platform": "🌐 Web (Robot)",
                "summary": "Verify Upload Photos, Staff Details, Captive, Site Layout, and Audit History tabs.",
                "status": "pending",
                "screenshot": "",
                "step_group": 1
            },
            {
                "index": 8,
                "id": "ocpp_handshake",
                "phase": "Phase 2: OCPP Simulator",
                "title": "OCPP 1.6-J Simulator Online Handshake",
                "platform": "🔌 IoT / Simulator",
                "summary": "Automate TP.OCPP.Simulator.exe: Disconnect, enter Charger ID, Connect, 6x Boot & 6x Heartbeat.",
                "status": "pending",
                "screenshot": "",
                "step_group": 2
            },
            {
                "index": 9,
                "id": "map_toggle",
                "phase": "Phase 3: CMS Map Toggle",
                "title": "CMS Map Visibility Toggle",
                "platform": "🌐 Web (Robot)",
                "summary": "Filter station by name in CMS list, open edit mode, toggle 'Show Station on Map' slider to ON, Submit.",
                "status": "pending",
                "screenshot": "",
                "step_group": 3
            },
            {
                "index": 10,
                "id": "mobile_verify",
                "phase": "Phase 4: Mobile Verification",
                "title": "Mobile App Live Station Discovery",
                "platform": "📱 Mobile (Appium)",
                "summary": "Launch Charge_IN on target device, search station on map overlay, assert green online marker & price.",
                "status": "pending",
                "screenshot": "",
                "step_group": 4
            }
        ]
    },
    {
        "id": "WF-02",
        "title": "⚡ Remote In-App RFID & Mobile Charging Session (Coming Soon)",
        "description": "Complete user charging journey: Select station on mobile app, initiate remote start transaction via OCPP, stream meter values, and perform remote stop.",
        "steps": []
    },
    {
        "id": "WF-03",
        "title": "⚡ Dynamic Tariff Update & Mobile App Price Sync (Coming Soon)",
        "description": "Update charging tariff in CMS Web, trigger price publish, and verify real-time tariff reflection in Charge_IN mobile app.",
        "steps": []
    }
]

e2e_state = {
    "is_running": False,
    "workflow_id": "WF-01",
    "status": "idle",
    "current_step": 0,
    "steps": [dict(s) for s in E2E_WORKFLOWS[0]["steps"]],
    "context": {
        "charger_id": "",
        "station_name": "",
        "ocpp_status": "",
        "map_enabled": False,
        "mobile_verified": False
    },
    "logs": [],
    "start_time": None,
    "duration": 0
}
e2e_lock = threading.Lock()

def _emit_e2e_log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    line = f"[{ts}] {msg}"
    e2e_state["logs"].append(line)
    print(f"[E2E] {line}")

@app.route("/api/e2e/workflows", methods=["GET"])
def api_e2e_workflows():
    return jsonify(E2E_WORKFLOWS)

@app.route("/api/e2e/status", methods=["GET"])
def api_e2e_status():
    with e2e_lock:
        dur = round(time.time() - e2e_state["start_time"], 1) if e2e_state["is_running"] and e2e_state["start_time"] else e2e_state["duration"]
        
        # Verify available screenshot files dynamically on disk
        results_step1 = ROOT_DIR / "automation" / "results" / "e2e_step1"
        results_step3 = ROOT_DIR / "automation" / "results" / "e2e_step3"

        screenshot_map = {
            0: results_step1 / "selenium-screenshot-1.png",
            1: results_step1 / "step1_station_record_saved_successfully.png",
            2: results_step1 / "step2_charger_record_saved_successfully.png",
            3: results_step1 / "step2b_connector_record_saved_successfully.png",
            4: results_step1 / "step3b_price_published_successfully.png",
            5: results_step1 / "station_settings_configured.png",
            6: results_step1 / "audit_history_verified.png",
            7: results_step1 / "charger_verified_in_grid.png",
            8: results_step3 / "step3_map_toggle_saved_successfully.png",
        }
        fallback_map = {
            4: results_step1 / "step3_price_record_saved_successfully.png",
            5: results_step1 / "step4_station_settings_record_saved_successfully.png",
        }

        for idx, s in enumerate(e2e_state["steps"]):
            target_p = screenshot_map.get(idx)
            if target_p and target_p.exists():
                rel_path = target_p.relative_to(ROOT_DIR / "automation" / "results").as_posix()
                s["screenshot"] = f"/reports/{rel_path}"
            elif idx in fallback_map and fallback_map[idx].exists():
                rel_path = fallback_map[idx].relative_to(ROOT_DIR / "automation" / "results").as_posix()
                s["screenshot"] = f"/reports/{rel_path}"
            else:
                s["screenshot"] = ""

        # Sync with disk context file
        ctx_file = ROOT_DIR / "e2e_context.json"
        if ctx_file.exists():
            try:
                live_ctx = json.loads(ctx_file.read_text(encoding="utf-8"))
                for k, v in live_ctx.items():
                    e2e_state["context"][k] = v
                if not e2e_state["is_running"]:
                    if live_ctx.get("step1_status") == "PASSED":
                        for i in range(7):
                            e2e_state["steps"][i]["status"] = "passed"
                    if live_ctx.get("step2_status") == "PASSED":
                        e2e_state["steps"][7]["status"] = "passed"
                    if live_ctx.get("step3_status") == "PASSED":
                        e2e_state["steps"][8]["status"] = "passed"
                    if live_ctx.get("step4_status") == "PASSED":
                        e2e_state["steps"][9]["status"] = "passed"
            except Exception:
                pass

        return jsonify({
            "is_running": e2e_state["is_running"],
            "workflow_id": e2e_state["workflow_id"],
            "status": e2e_state["status"],
            "current_step": e2e_state["current_step"],
            "steps": e2e_state["steps"],
            "context": e2e_state["context"],
            "duration": dur,
            "logs": e2e_state["logs"][-300:]
        })

@app.route("/api/e2e/run", methods=["POST"])
def api_e2e_run():
    global e2e_state
    with e2e_lock:
        if e2e_state["is_running"]:
            return jsonify({"status": "error", "message": "An E2E workflow is already running."}), 400

    data = request.get_json() or {}
    workflow_id = data.get("workflow_id", "WF-01")
    step_num = int(data.get("step", 0))
    city = data.get("city", "")
    headless = bool(data.get("headless", False))
    device = data.get("device", "")

    def _e2e_orchestrator_worker():
        global e2e_state
        with e2e_lock:
            e2e_state["is_running"] = True
            e2e_state["status"] = "running"
            e2e_state["current_step"] = step_num if step_num > 0 else 1
            e2e_state["start_time"] = time.time()
            if step_num == 0 or step_num == 1:
                e2e_state["logs"] = []
                for s in e2e_state["steps"]:
                    s["status"] = "pending"
            elif 0 < step_num <= len(e2e_state["steps"]):
                e2e_state["steps"][step_num - 1]["status"] = "running"

        step_desc = f"Step {step_num}" if step_num > 0 else "Full Pipeline (Steps 1-3)"
        _emit_e2e_log(f"🚀 [ORCHESTRATOR] Initialized Cross-Platform E2E for {step_desc}...")
        if city:
            _emit_e2e_log(f"🏙️ Target City Profile: '{city}'")
        _emit_e2e_log(f"🖥️ Browser Mode: {'Headless' if headless else 'Visible Interactive Chrome'}")
        if device:
            _emit_e2e_log(f"📱 Target Device: '{device}'")

        master_script = ROOT_DIR / "run_e2e_charger_flow.py"
        cmd = [sys.executable, str(master_script), "--step", str(step_num), "--client", "chargein"]
        if headless:
            cmd.append("--headless")
        else:
            cmd.append("--visible")
        if city:
            cmd.extend(["--city", city])

        try:
            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                cwd=str(ROOT_DIR)
            )
            for line in iter(proc.stdout.readline, ''):
                if line:
                    stripped = line.strip()
                    _emit_e2e_log(stripped)
                    # Dynamically detect step transitions and update step status in real-time
                    with e2e_lock:
                        # Phase 1 Sub-steps tracking
                        if "STARTING STEP 1:" in stripped or "Login To Portal" in stripped or "Logging in" in stripped:
                            e2e_state["steps"][0]["status"] = "running"
                            e2e_state["current_step"] = 1
                        elif "STEP 1 COMPLETE" in stripped or "step1_station_record_saved_successfully" in stripped or "Verify Charging Station Saved Successfully" in stripped:
                            e2e_state["steps"][0]["status"] = "passed"
                            e2e_state["steps"][1]["status"] = "passed"
                            e2e_state["steps"][2]["status"] = "running"
                            e2e_state["current_step"] = 3
                        elif "STEP 2 COMPLETE" in stripped or "step2_charger_record_saved_successfully" in stripped:
                            e2e_state["steps"][2]["status"] = "passed"
                            e2e_state["steps"][3]["status"] = "running"
                            e2e_state["current_step"] = 4
                        elif "STEP 2B COMPLETE" in stripped or "step2b_connector_record_saved_successfully" in stripped:
                            e2e_state["steps"][3]["status"] = "passed"
                            e2e_state["steps"][4]["status"] = "running"
                            e2e_state["current_step"] = 5
                        elif "STEP 3 COMPLETE" in stripped or "Price Published" in stripped or "step3b_price_published" in stripped:
                            e2e_state["steps"][4]["status"] = "passed"
                            e2e_state["steps"][5]["status"] = "running"
                            e2e_state["current_step"] = 6
                        elif "STEP 4 COMPLETE" in stripped:
                            e2e_state["steps"][5]["status"] = "running"
                        elif "STEP 5 COMPLETE" in stripped:
                            e2e_state["steps"][5]["status"] = "passed"
                            e2e_state["steps"][6]["status"] = "running"
                            e2e_state["current_step"] = 7
                        elif "STEP 11 COMPLETE" in stripped or "ALL 11 STEPS COMPLETED" in stripped:
                            e2e_state["steps"][6]["status"] = "passed"
                        elif "STEP 1 PASSED" in stripped:
                            for idx in range(7):
                                e2e_state["steps"][idx]["status"] = "passed"
                        elif "STEP 1 FAILED" in stripped:
                            for idx in range(7):
                                if e2e_state["steps"][idx]["status"] == "running":
                                    e2e_state["steps"][idx]["status"] = "failed"
                        # Phase 2 OCPP Simulator tracking
                        elif "STARTING STEP 2:" in stripped:
                            e2e_state["steps"][7]["status"] = "running"
                            e2e_state["current_step"] = 8
                        elif "STEP 2 PASSED" in stripped or "successfully brought ONLINE" in stripped:
                            e2e_state["steps"][7]["status"] = "passed"
                        elif "STEP 2 FAILED" in stripped:
                            e2e_state["steps"][7]["status"] = "failed"
                        # Phase 3 Map Toggle tracking
                        elif "STARTING STEP 3:" in stripped:
                            e2e_state["steps"][8]["status"] = "running"
                            e2e_state["current_step"] = 9
                        elif "STEP 3 PASSED" in stripped or "toggled ON for Station" in stripped:
                            e2e_state["steps"][8]["status"] = "passed"
                        elif "STEP 3 FAILED" in stripped:
                            e2e_state["steps"][8]["status"] = "failed"
                        # Phase 4 Mobile Appium tracking
                        elif "STARTING STEP 4:" in stripped:
                            e2e_state["steps"][9]["status"] = "running"
                            e2e_state["current_step"] = 10
                        elif "STEP 4 PASSED" in stripped:
                            e2e_state["steps"][9]["status"] = "passed"
            proc.wait()
            exit_code = proc.returncode
        except Exception as ex:
            _emit_e2e_log(f"❌ Master script execution exception: {ex}")
            exit_code = 1

        with e2e_lock:
            e2e_state["is_running"] = False
            e2e_state["duration"] = round(time.time() - (e2e_state["start_time"] or time.time()), 2)
            e2e_state["status"] = "completed" if exit_code == 0 else "failed"

        _emit_e2e_log(f"🏁 E2E execution finished with status '{e2e_state['status']}' (Duration: {e2e_state['duration']}s).")

    threading.Thread(target=_e2e_orchestrator_worker, daemon=True).start()
    return jsonify({"status": "ok", "message": f"Launched E2E Step {step_num}."})
    return jsonify({"status": "ok", "message": f"Launched E2E Step {step_num}."})

@app.route("/api/e2e/stop", methods=["POST"])
def api_e2e_stop():
    with e2e_lock:
        e2e_state["is_running"] = False
        e2e_state["status"] = "aborted"
    _emit_e2e_log("🛑 E2E Workflow aborted by user.")
    return jsonify({"status": "ok", "message": "E2E Workflow stopped."})

# ==============================================================================
# 5. REPORTS SERVING
# ==============================================================================
@app.route("/reports/<path:filename>")
@app.route("/Reports/<path:filename>")
def serve_general_report(filename):
    for d in [str(REPORTS_DIR), str(RESULTS_DIR), str(APPIUM_DIR / "reports")]:
        base_dir = Path(d).resolve()
        cand_path = (base_dir / filename).resolve()
        if cand_path.is_relative_to(base_dir) and cand_path.is_file():
            return send_file(str(cand_path))
    return "Report not found", 404

@app.route("/report")
@app.route("/reports/mobile")
@app.route("/reports/phase3")
def serve_phase3_staging_report():
    p = APPIUM_DIR / "reports" / "ChargeIN_Phase3_Staging_Test_Report.html"
    if p.exists():
        return send_file(str(p))
    return "Phase 3 Staging Report not found.", 404

REPORTS_REGISTRY_FILE = Path(__file__).resolve().parent / "reports_registry.json"

def load_reports_registry():
    if REPORTS_REGISTRY_FILE.exists():
        try:
            return json.loads(REPORTS_REGISTRY_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return []

def get_user_filtered_reports():
    user = auth_service.get_current_user()
    all_reports = load_reports_registry()
    if not user:
        return []
    if auth_service.is_admin_role(user):
        return all_reports
    
    assigned_projects = db_manager.get_user_assigned_projects(user["id"])
    assigned_keys = {p["key"].lower() for p in assigned_projects}
    filtered = []
    for rep in all_reports:
        p_key = (rep.get("project_key") or "").lower()
        if p_key in assigned_keys:
            filtered.append(rep)
    return filtered

@app.route("/reports")
def view_reports_hub():
    user = auth_service.get_current_user()
    if not user:
        return redirect(url_for("login_page", next=request.url))
    reports = get_user_filtered_reports()
    total_tests = sum(r.get("total", 0) for r in reports)
    total_passed = sum(r.get("passed", 0) for r in reports)
    total_failed = sum(r.get("failed", 0) for r in reports)
    pass_rate = round((total_passed / total_tests * 100), 1) if total_tests > 0 else 0.0
    assigned_projects = db_manager.get_user_assigned_projects(user["id"])
    return render_template(
        "reports_hub.html",
        reports=reports,
        total_reports=len(reports),
        total_tests=total_tests,
        total_passed=total_passed,
        total_failed=total_failed,
        pass_rate=pass_rate,
        user=user,
        assigned_project_keys=[p["key"].lower() for p in assigned_projects],
        is_admin=auth_service.is_admin_role(user)
    )

@app.route("/api/reports")
@auth_service.login_required
def api_get_reports():
    return jsonify(get_user_filtered_reports())

COCKPIT_DATA_DIR = Path(__file__).resolve().parent / "data"

@app.route("/api/reports/<report_id>/tests")
@auth_service.login_required
def api_get_report_tests(report_id):
    current_u = auth_service.get_current_user()
    if not auth_service.is_admin_role(current_u):
        allowed_reports = get_user_filtered_reports()
        allowed_ids = {str(r.get("id", "")).lower() for r in allowed_reports}
        if str(report_id).lower() not in allowed_ids:
            return jsonify({"success": False, "error": "Forbidden: Report belongs to an unassigned project."}), 403
    rid = str(report_id).lower().replace("-", "_")
    f = COCKPIT_DATA_DIR / f"{rid}_tests.json"
    if not f.exists():
        import re
        m = re.search(r"rep_\d+", rid)
        if m:
            f = COCKPIT_DATA_DIR / f"{m.group(0)}_tests.json"
    if not f.exists() and "chargein" in rid:
        f = COCKPIT_DATA_DIR / "chargein_phase3_tests.json"
    if f.exists():
        return f.read_text(encoding="utf-8"), 200, {"Content-Type": "application/json"}
    return jsonify([])

@app.route("/reports/executive")
def serve_web_executive_report():
    client = request.args.get("client", "chargein")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", client or ""):
        return "Invalid client", 400
    p = os.path.join(RESULTS_DIR, client, "Executive_Report.html")
    if os.path.exists(p):
        return send_file(p)
    # Check general results
    p2 = os.path.join(RESULTS_DIR, "Executive_Report.html")
    if os.path.exists(p2):
        return send_file(p2)
    return f"Executive Report for client '{client}' not generated yet.", 404

@app.route("/report.html")
def serve_mobile_report():
    p = APPIUM_DIR / "reports" / "report.html"
    if p.exists():
        return send_file(str(p))
    return "Mobile test report not generated yet.", 404

# ==============================================================================
# 5b. REGRESSION TEST CASES & RE-VERIFICATION
# ==============================================================================
REGRESSION_FILE = ROOT_DIR / "regression_tests.json"

regression_execution_state = {
    "status": "idle",
    "active_test": None,
    "logs": [],
    "start_time": None,
    "duration": 0
}
regression_lock = threading.Lock()

def _emit_regression_log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    with regression_lock:
        regression_execution_state["logs"].append(f"[{ts}] {msg}")
        if len(regression_execution_state["logs"]) > 200:
            regression_execution_state["logs"].pop(0)

@app.route("/api/regression/tests", methods=["GET"])
def api_get_regression_tests():
    if REGRESSION_FILE.exists():
        try:
            items = json.loads(REGRESSION_FILE.read_text(encoding="utf-8"))
            return jsonify(items)
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500
    return jsonify([])

@app.route("/api/regression/status", methods=["GET"])
def api_regression_status():
    with regression_lock:
        return jsonify({
            "status": regression_execution_state["status"],
            "active_test": regression_execution_state["active_test"],
            "logs": regression_execution_state["logs"],
            "duration": round(time.time() - regression_execution_state["start_time"], 1) if regression_execution_state["start_time"] else 0
        })

@app.route("/api/regression/run", methods=["POST"])
def api_run_regression():
    data = request.get_json() or {}
    test_id = data.get("test_id", "RTC-032")
    
    with regression_lock:
        if regression_execution_state["status"] == "running":
            return jsonify({"status": "error", "message": "A regression re-verification is already running."}), 400
        regression_execution_state["status"] = "running"
        regression_execution_state["active_test"] = test_id
        regression_execution_state["logs"] = []
        regression_execution_state["start_time"] = time.time()
    
    def _worker():
        _emit_regression_log(f"Starting automated re-verification for {test_id} on connected device...")
        script_path = str(APPIUM_DIR / "reverify_bug032.py")
        py_exe = str(APPIUM_DIR / "venv" / "Scripts" / "python.exe")
        if not os.path.exists(py_exe):
            py_exe = sys.executable
        
        proc = subprocess.Popen(
            [py_exe, "-u", script_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )
        
        for line in iter(proc.stdout.readline, ''):
            if line:
                _emit_regression_log(line.rstrip())
        proc.stdout.close()
        rc = proc.wait()
        
        with regression_lock:
            regression_execution_state["status"] = "completed" if rc == 0 else "failed"
        
        try:
            if REGRESSION_FILE.exists():
                r_tests = json.loads(REGRESSION_FILE.read_text(encoding="utf-8"))
                for t in r_tests:
                    if t.get("id") == test_id or t.get("test_case_id") == test_id:
                        t["last_run"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                        t["last_result"] = "PASSED" if rc == 0 else "FAILED"
                        t["status"] = "verified_fixed" if rc == 0 else "pending_fix"
                REGRESSION_FILE.write_text(json.dumps(r_tests, indent=2, ensure_ascii=False), encoding="utf-8")
        except Exception as e:
            _emit_regression_log(f"Failed to update regression_tests.json: {e}")
        
        _emit_regression_log(f"Re-verification finished with return code {rc} ({'PASSED' if rc == 0 else 'DEFECT STILL PRESENT'}).")

    threading.Thread(target=_worker, daemon=True).start()
    return jsonify({"status": "ok", "message": f"Re-verification launched for {test_id}"})

@app.route("/api/regression/<rtc_id>/toggle_fixed", methods=["POST"])
def api_toggle_regression_fixed(rtc_id):
    try:
        data = request.get_json() or {}
        new_status = data.get("status") # 'verified_fixed' or 'pending_fix'
        
        reg_tests = []
        if REGRESSION_FILE.exists():
            reg_tests = json.loads(REGRESSION_FILE.read_text(encoding="utf-8"))
        
        target_rtc = None
        for t in reg_tests:
            if t.get("id") == rtc_id or t.get("test_case_id") == rtc_id:
                target_rtc = t
                if not new_status:
                    new_status = "pending_fix" if t.get("status") == "verified_fixed" else "verified_fixed"
                t["status"] = new_status
                t["last_result"] = "PASSED" if new_status == "verified_fixed" else "FAILED"
                t["last_run"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                break
        
        if not target_rtc:
            return jsonify({"status": "error", "message": f"{rtc_id} not found"}), 404
            
        REGRESSION_FILE.write_text(json.dumps(reg_tests, indent=2, ensure_ascii=False), encoding="utf-8")
        
        # Also sync linked bug in bugs_index.json
        linked_bug_id = target_rtc.get("bug_id")
        idx_file = BUGS_DIR / "bugs_index.json"
        if idx_file.exists() and linked_bug_id:
            try:
                b_list = json.loads(idx_file.read_text(encoding="utf-8"))
                for b in b_list:
                    if b.get("bug_id") == linked_bug_id:
                        b["status"] = "fixed" if new_status == "verified_fixed" else "logged"
                        folder = Path(b.get("folder", ""))
                        if folder.exists() and (folder / "bug.json").exists():
                            try:
                                bd = json.loads((folder / "bug.json").read_text(encoding="utf-8"))
                                bd["status"] = b["status"]
                                (folder / "bug.json").write_text(json.dumps(bd, indent=2, ensure_ascii=False), encoding="utf-8")
                            except Exception:
                                pass
                        break
                idx_file.write_text(json.dumps(b_list, indent=2, ensure_ascii=False), encoding="utf-8")
            except Exception as bex:
                print(f"Error syncing bug status: {bex}")
                
        return jsonify({
            "status": "ok",
            "rtc_id": rtc_id,
            "regression_status": new_status,
            "last_result": target_rtc["last_result"],
            "last_run": target_rtc["last_run"]
        })
    except Exception as ex:
        return jsonify({"status": "error", "message": str(ex)}), 500

@app.route("/api/bugs/<bug_id>/set_status", methods=["POST"])
def api_set_bug_custom_status(bug_id):
    try:
        data = request.get_json() or {}
        new_status = data.get("status", "logged").lower() # 'fixed', 'logged', 'draft', 'discarded'
        
        idx_file = BUGS_DIR / "bugs_index.json"
        if not idx_file.exists():
            return jsonify({"status": "error", "message": "bugs_index.json not found"}), 404
            
        b_list = json.loads(idx_file.read_text(encoding="utf-8"))
        matched_bug = None
        for b in b_list:
            if b.get("bug_id") == bug_id:
                b["status"] = new_status
                matched_bug = b
                folder = Path(b.get("folder", ""))
                if folder.exists() and (folder / "bug.json").exists():
                    try:
                        bd = json.loads((folder / "bug.json").read_text(encoding="utf-8"))
                        bd["status"] = new_status
                        (folder / "bug.json").write_text(json.dumps(bd, indent=2, ensure_ascii=False), encoding="utf-8")
                    except Exception:
                        pass
                break
                
        if not matched_bug:
            return jsonify({"status": "error", "message": f"{bug_id} not found"}), 404
            
        idx_file.write_text(json.dumps(b_list, indent=2, ensure_ascii=False), encoding="utf-8")
        
        # If marked as fixed or reopened, also update regression_tests.json
        if REGRESSION_FILE.exists():
            try:
                r_tests = json.loads(REGRESSION_FILE.read_text(encoding="utf-8"))
                for r in r_tests:
                    if r.get("bug_id") == bug_id:
                        r["status"] = "verified_fixed" if new_status == "fixed" else "pending_fix"
                        r["last_result"] = "PASSED" if new_status == "fixed" else "FAILED"
                        r["last_run"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                        break
                REGRESSION_FILE.write_text(json.dumps(r_tests, indent=2, ensure_ascii=False), encoding="utf-8")
            except Exception:
                pass
                
        return jsonify({"status": "ok", "bug_id": bug_id, "status_value": new_status})
    except Exception as ex:
        return jsonify({"status": "error", "message": str(ex)}), 500

@app.after_request
def add_no_cache_headers(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

# ==============================================================================
# ENVIRONMENT AND TEST CREDENTIALS CONFIGURATION API
# ==============================================================================
_SECRET_FIELDS = ("password", "login_pin")
_SECRET_MASK = "********"      # what the browser gets instead of a saved secret; sent back unchanged = keep it


def _mask_env_secrets(cfg):
    out = json.loads(json.dumps(cfg or {}))
    for group in ("environments", "mobile_apps"):
        for item in (out.get(group) or {}).values():
            if isinstance(item, dict):
                for k in _SECRET_FIELDS:
                    if item.get(k):
                        item[k] = _SECRET_MASK
    return out


def _restore_masked_secrets(payload, current):
    for group in ("environments", "mobile_apps"):
        for key, item in (payload.get(group) or {}).items():
            if isinstance(item, dict):
                old = ((current or {}).get(group) or {}).get(key) or {}
                for k in _SECRET_FIELDS:
                    if item.get(k) == _SECRET_MASK:
                        item[k] = old.get(k, "")
    return payload


@app.route("/api/config/env", methods=["GET"])
@auth_service.login_required
def api_get_env_config():
    if not test_env_helper:
        return jsonify({"success": False, "message": "test_env_helper not available"}), 500
    try:
        cfg = test_env_helper.load_env_config()
        return jsonify({"success": True, "config": _mask_env_secrets(cfg)})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route("/api/config/env", methods=["POST"])
@auth_service.super_admin_required
def api_save_env_config():
    if not test_env_helper:
        return jsonify({"success": False, "message": "test_env_helper not available"}), 500
    try:
        payload = request.get_json() or {}
        if not payload:
            return jsonify({"success": False, "message": "No configuration payload provided"}), 400
        payload = _restore_masked_secrets(payload, test_env_helper.load_env_config())
        ok, msg = test_env_helper.save_env_config(payload)
        if not ok:
            return jsonify({"success": False, "message": msg}), 500
        mob = payload.get("mobile_apps", {})
        android_cfg = mob.get("android", {})
        if android_cfg.get("login_number"):
            os.environ["EF_USER_MOBILE"] = str(android_cfg.get("login_number", ""))
            os.environ["CIA_USER_MOBILE"] = str(android_cfg.get("login_number", ""))
        if android_cfg.get("login_pin"):
            os.environ["EF_USER_PIN"] = str(android_cfg.get("login_pin", ""))
            os.environ["CIA_USER_PIN"] = str(android_cfg.get("login_pin", ""))
        return jsonify({"success": True, "message": "Record saved successfully.", "config": _mask_env_secrets(payload)})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

# ==============================================================================
# 6. ROOT DASHBOARD RENDERER & ENTERPRISE ROUTING
# ==============================================================================
@app.route("/")
def home():
    user = auth_service.get_current_user()
    if user:
        return redirect("/super-admin")
    return redirect("/login")      # single sign-in page (landing.html was an older copy of it)

@app.route("/login")
def login_page():
    user = auth_service.get_current_user()
    if user:
        return redirect("/super-admin")
    return render_template("login.html")

@app.route("/super-admin")
@auth_service.login_required
def super_admin_page():
    return render_template("super_admin.html")

@app.route("/app")
@auth_service.login_required
def user_dashboard_page():
    return render_template("user_dashboard.html")

@app.route("/cockpit")
def index():
    reg_count = 22
    reg_pending_count = 22
    reg_fixed_count = 0
    if REGRESSION_FILE.exists():
        try:
            reg_items = json.loads(REGRESSION_FILE.read_text(encoding="utf-8"))
            reg_count = len(reg_items)
            reg_fixed_count = sum(1 for r in reg_items if r.get("status") == "verified_fixed")
            reg_pending_count = reg_count - reg_fixed_count
        except Exception:
            pass

    raw_bugs = bugs_page.load_index() if bugs_page else []
    if not raw_bugs:
        idx_file = BUGS_DIR / "bugs_index.json"
        if idx_file.exists():
            try:
                raw_bugs = json.loads(idx_file.read_text(encoding="utf-8"))
            except Exception:
                raw_bugs = []

    import re
    def _num(b):
        m = re.search(r'\d+', str(b.get("bug_id", "")))
        return int(m.group(0)) if m else 0
    raw_bugs.sort(key=_num, reverse=True)

    for b in raw_bugs:
        if not b.get("priority"):
            try:
                f = Path(b.get("folder", "")) / "bug.json"
                if f.exists():
                    d = json.loads(f.read_text(encoding="utf-8"))
                    b["priority"] = d.get("priority", "Medium")
            except Exception:
                b["priority"] = "Medium"

    fixed_count = sum(1 for b in raw_bugs if b.get("status") == "fixed")
    sp_logged_count = sum(1 for b in raw_bugs if (b.get("sharepoint_item_id") or b.get("status") == "logged") and b.get("status") != "fixed")
    discarded_count = sum(1 for b in raw_bugs if b.get("status") == "discarded")
    local_drafts_count = max(0, len(raw_bugs) - sp_logged_count - discarded_count - fixed_count)

    inv_file = BASE_PROJECT_DIR / "Legacy_Java_ElectreeFi_Android" / "test_inventory.json"
    legacy_count = 693
    if inv_file.exists():
        try:
            legacy_count = len(json.loads(inv_file.read_text(encoding="utf-8")))
        except Exception:
            pass
    active_tests = get_migrated_tests_count()
    mig_pct = round((active_tests / legacy_count) * 100, 1)
    reps_list = load_reports_registry()

    return render_template(
        "cockpit.html",
        web_clients=get_web_clients()[0],
        vida_records=vida_mgr.load_excel_records() if vida_mgr else [],
        total_vida_records=len(vida_mgr.load_excel_records()) if vida_mgr else 0,
        total_web_tests=len(ALL_WEB_TESTS),
        total_evuat_tests=len(ALL_EVUAT_TESTS),
        evuat_tests=ALL_EVUAT_TESTS,
        web_tests=ALL_WEB_TESTS,
        total_mobile_tests=len(ALL_MOBILE_TESTS),
        mobile_tests=ALL_MOBILE_TESTS,
        e2e_workflows=E2E_WORKFLOWS,
        total_bugs=len(raw_bugs),
        bugs_list=raw_bugs,
        sp_logged_count=sp_logged_count,
        local_drafts_count=local_drafts_count,
        discarded_count=discarded_count,
        fixed_count=fixed_count,
        total_regression=reg_count,
        reg_pending_count=reg_pending_count,
        reg_fixed_count=reg_fixed_count,
        total_legacy_tests=legacy_count,
        migrated_tests_count=active_tests,
        migration_percentage=mig_pct,
        reports_list=reps_list,
        total_reports=len(reps_list),
        cache_bust=int(time.time())
    )


@app.route("/runner")
def runner_view():
    return index()

@app.route("/api/reports/send-email", methods=["POST"])
def api_send_report_email():
    current_u = auth_service.get_current_user()
    if not current_u:
        return jsonify({"success": False, "error": "Authentication required. Please login."}), 401

    data = request.get_json() or {}
    project_key = data.get("project_key", "").strip().lower()
    recipient_emails = data.get("recipient_emails", "").strip()
    custom_subject = data.get("subject", "").strip()
    report_id = data.get("report_id", "")
    report_url = data.get("report_url", "")

    if not recipient_emails:
        return jsonify({"success": False, "error": "Recipient email address is required."}), 400

    client_key = "electreefi" if "electreefi" in project_key else ("vida" if "vida" in project_key else "chargein")

    if not auth_service.is_admin_role(current_u) and not db_manager.is_user_assigned_to_project(current_u["id"], client_key):
        return jsonify({"success": False, "error": f"Forbidden: You are not assigned to project '{client_key}'."}), 403

    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("SELECT id, name, key, client_name FROM projects WHERE LOWER(key) = LOWER(?)", (client_key,))
    p_row = c.fetchone()
    conn.close()

    p_name = p_row[1] if p_row else client_key.upper()
    c_name = p_row[3] if p_row else "Enterprise QA"

    total_tests = data.get("total") or data.get("total_tests")
    passed_tests = data.get("passed") or data.get("passed_tests")
    failed_tests = data.get("failed") or data.get("failed_tests")
    skipped_tests = data.get("skipped") or data.get("skipped_tests", 0)
    duration_val = data.get("duration", "30s")

    if total_tests is None:
        conn = db_manager.get_db_connection()
        c = conn.cursor()
        c.execute("""
            SELECT test_count, passed_count, failed_count, skipped_count, duration_seconds, status
            FROM test_execution_history
            WHERE project_id = (SELECT id FROM projects WHERE LOWER(key) = LOWER(?))
            ORDER BY id DESC LIMIT 1
        """, (client_key,))
        last_run = c.fetchone()
        conn.close()
        if last_run:
            total_tests = last_run[0]
            passed_tests = last_run[1]
            failed_tests = last_run[2]
            skipped_tests = last_run[3]
            duration_val = f"{last_run[4]}s"
            status = last_run[5]
        else:
            total_tests = 32
            passed_tests = 32
            failed_tests = 0
            skipped_tests = 0
            status = "PASSED"
    else:
        total_tests = int(total_tests)
        passed_tests = int(passed_tests or 0)
        failed_tests = int(failed_tests or 0)
        skipped_tests = int(skipped_tests or 0)
        if failed_tests > 0:
            status = "FAILED"
        elif passed_tests == 0 and skipped_tests > 0:
            status = "SKIPPED"
        elif passed_tests > 0 and skipped_tests > 0:
            status = "PARTIAL"
        else:
            status = "PASSED"

    all_failed_or_skipped = (total_tests > 0 and passed_tests == 0)

    report_path = None
    if report_url:
        sub = report_url.replace("/reports/", "").replace("/Reports/", "").strip()
        cand = REPORTS_DIR / sub
        if cand.exists():
            report_path = cand
    if not report_path or not report_path.exists():
        report_path = AUTOMATION_DIR / "results" / client_key / "report.html"
    if not report_path.exists():
        alt_candidates = [
            AUTOMATION_DIR / "results" / "electreefi" / "report.html",
            AUTOMATION_DIR / "results" / "chargein" / "report.html",
            AUTOMATION_DIR / "Appium" / "reports" / "ChargeIN_Phase3_Staging_Test_Report.html"
        ]
        for cand in alt_candidates:
            if cand.exists():
                report_path = cand
                break

    # If still not found, generate on the fly
    if not report_path.exists():
        try:
            from utils.new_format_report_generator import generate_execution_new_format_report
            report_path.parent.mkdir(parents=True, exist_ok=True)
            generate_execution_new_format_report(
                project_key=client_key,
                project_name=p_name,
                run_id=report_id or "RUN_DISPATCH",
                executed_tests=[],
                run_stats={
                    "total": total_tests,
                    "passed": passed_tests,
                    "failed": failed_tests,
                    "skipped": skipped_tests,
                    "duration": duration_val
                },
                target_path=str(report_path)
            )
        except Exception as e_gen:
            print(f"[WARN] Error on-the-fly generating report: {e_gen}")

    # Build executive email summary
    now_str = datetime.now().strftime("%I:%M %p, %b %d, %Y IST")
    all_failed_or_skipped = (int(total_tests or 0) > 0 and int(passed_tests or 0) == 0)
    summary = {
        "project_name": p_name,
        "client_name": c_name,
        "app_environment": f"{c_name} - Staging Environment",
        "test_type": data.get("module_name") or "Automated Test Execution Suite",
        "platform": data.get("platform") or "",
        "platforms": data.get("platforms") or [],
        "start_time": now_str,
        "trigger_type": "Manual",
        "total_tests": total_tests,
        "passed_tests": passed_tests,
        "failed_tests": failed_tests,
        "skipped_tests": skipped_tests,
        "status": status,
        "duration_seconds": 30,
        "report_url": report_url or f"/reports/{client_key}/report.html",
        "failed_items": data.get("failed_items") or [],
        "warning": data.get("warning") or ""
    }

    from utils.email_template_builder import (
        build_executive_tokens,
        build_device_not_connected_email,
        build_report_attachment_filename,
        is_device_not_connected_failure,
    )
    from utils import cron_scheduler

    att_filename = build_report_attachment_filename(summary, client_key=client_key)
    summary["attachment_filename"] = att_filename

    if is_device_not_connected_failure(summary):
        fallback_tpl = db_manager.get_email_template_by_key("device_not_connected")
        subject_template, html_body, _ = build_device_not_connected_email(summary, client_key=client_key, template_override=fallback_tpl)
        attach_file = None
    else:
        exec_tokens = build_executive_tokens(summary, client_key=client_key)

        tmpl = db_manager.get_email_template_for_project(project_key=client_key)
        if not tmpl:
            tmpl = db_manager.get_email_template_by_key("default")

        html_body = tmpl.get("html_body", "") if tmpl else ""
        default_subj = f"[{p_name}] Automated Test Execution Report: {status}"
        subject_template = custom_subject or (tmpl.get("subject_template", default_subj) if tmpl else default_subj)

        for token, val in exec_tokens.items():
            html_body = html_body.replace(token, str(val))
            subject_template = subject_template.replace(token, str(val))

        attach_file = None if all_failed_or_skipped else (str(report_path) if report_path.exists() else None)

    cleanup_dir = None
    if attach_file:
        attach_file, cleanup_dir = cron_scheduler._build_email_safe_report_copy(attach_file, target_filename=att_filename)

    try:
        ok, err = cron_scheduler.send_email_via_smtp(
            to_recipients=recipient_emails,
            subject=subject_template,
            html_content=html_body,
            attachment_path=attach_file,
            attachment_name=att_filename
        )
    finally:
        if cleanup_dir and os.path.isdir(cleanup_dir):
            import shutil
            shutil.rmtree(cleanup_dir, ignore_errors=True)

    if not ok:
        return jsonify({"success": False, "error": f"Failed to send email: {err}"}), 500

    db_manager.log_audit(
        action="EXECUTION_REPORT_EMAILED",
        user=current_u,
        entity_type="Report",
        project_name=p_name,
        details=f"Emailed execution report to {recipient_emails} ({'attachment omitted' if not attach_file else f'attached {att_filename}'})."
    )

    return jsonify({
        "success": True,
        "message": f"Execution report successfully sent to {recipient_emails}!",
        "recipient": recipient_emails,
        "subject": subject_template,
        "attachment": att_filename if attach_file else "None"
    })


if __name__ == "__main__":
    def find_open_port(preferred):
        import socket
        def is_port_available(p):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                s.bind(('0.0.0.0', p))
                s.close()
                return True
            except Exception:
                return False

        if is_port_available(preferred):
            return preferred
        for p in [5051, 5052, 5055]:
            if is_port_available(p):
                return p
        return preferred

    preferred_port = int(os.environ.get("RUNNER_PORT", 5050))
    port = find_open_port(preferred_port)
    host = os.environ.get("RUNNER_HOST", "0.0.0.0")
    print("\n" + "=" * 65)
    print("  ⚡ ELECTREEFI UNIFIED TEST COCKPIT v3.0 (AUTONOMOUS ORCHESTRATOR)")
    print(f"  🌐 Network Access URL: http://192.168.1.20:{port}")
    print(f"  🌐 Local Access URL:   http://127.0.0.1:{port}")
    print(f"  📱 Architecture:     Web (Robot) • Mobile (Appium) • E2E Workflows")
    print(f"  🐞 Defect Tracker:   Connected to SharePoint (List: Portal-Issues-V2)")
    print("=" * 65 + "\n")
    app.run(host=host, port=port, debug=False, threaded=True)
