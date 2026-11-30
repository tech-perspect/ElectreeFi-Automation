"""
ElectreeFi & CMS Playwright Automation Web Runner Cockpit.
Deployed on http://127.0.0.1:8080
Provides real-time test execution, live streaming logs (SSE), multi-client selection,
and dynamic test parameterization (headed/headless, station deletion IDs).
"""
import os
import sys
import json
import time
import queue
import re
import signal
import threading
import subprocess
import traceback
from pathlib import Path
from datetime import datetime
from flask import Flask, request, jsonify, render_template, Response, send_file, send_from_directory

# Path configuration
RUNNER_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = RUNNER_DIR.parent
TESTS_DIR = PROJECT_ROOT / "tests"
REPORTS_DIR = PROJECT_ROOT / "reports"
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"
HISTORY_FILE = RUNNER_DIR / "history.json"
VENV_PYTHON = PROJECT_ROOT / "venv" / "Scripts" / "python.exe"
VENV_PYTEST = PROJECT_ROOT / "venv" / "Scripts" / "pytest.exe"

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.clients import CLIENTS, CLIENT_ALIASES, DEFAULT_CLIENT, get_client_config, load_clients, save_clients

app = Flask(__name__, template_folder=str(RUNNER_DIR / "templates"), static_folder=str(RUNNER_DIR / "static"))

# Global execution state
state_lock = threading.Lock()
current_process = None
active_subscribers = []

execution_state = {
    "is_running": False,
    "run_id": None,
    "status": "idle",
    "start_time": None,
    "end_time": None,
    "duration": 0,
    "total_tests": 0,
    "passed_tests": 0,
    "failed_tests": 0,
    "skipped_tests": 0,
    "exit_code": 0,
    "logs": [],
    "client": DEFAULT_CLIENT,
}


def notify_subscribers(msg: str):
    """Pushes a log message to all active SSE subscribers."""
    dead = []
    for q in active_subscribers:
        try:
            q.put_nowait(msg)
        except Exception:
            dead.append(q)
    for d in dead:
        if d in active_subscribers:
            active_subscribers.remove(d)


def load_history():
    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_history(entry):
    history = load_history()
    history.insert(0, entry)
    history = history[:50]  # Keep latest 50
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2)
    except Exception as e:
        print(f"Error saving history: {e}")


def discover_client_tests(client_key: str):
    """
    Scans tests/<client_key>/ and returns structured module & test hierarchy.
    """
    canonical_key = CLIENT_ALIASES.get(client_key.lower(), client_key.lower())
    client_dir = TESTS_DIR / canonical_key
    if not client_dir.exists():
        client_dir = TESTS_DIR / "vida"

    modules = []
    py_files = sorted(client_dir.glob("test_*.py"))

    for py_file in py_files:
        module_name = py_file.stem
        # Prettify module title
        if "onboarding" in module_name:
            clean_name = "⚡ Complete Onboarding (11 Steps)"
            icon = "🚀"
            sort_order = 1
        elif "charging_station" in module_name:
            clean_name = "🔌 Charging Station Management"
            icon = "⚡"
            sort_order = 2
        elif "login" in module_name:
            clean_name = "🔑 Authentication & Login Module"
            icon = "👥"
            sort_order = 3
        elif "support" in module_name:
            clean_name = "🎫 Support Requests & Ticketing"
            icon = "🎫"
            sort_order = 4
        elif "station_deletion" in module_name:
            clean_name = "🗑️ Station Deletion (Cleanup)"
            icon = "🗑️"
            sort_order = 999  # Place at bottom
        else:
            clean_name = module_name.replace("test_", "").replace("_", " ").title()
            icon = "📁"
            sort_order = 50

        tests = []
        try:
            content = py_file.read_text(encoding="utf-8")
            # Parse def test_* functions and their docstrings
            pattern = re.compile(r'def\s+(test_[a-zA-Z0-9_]+)\s*\([^)]*\):\s*(?:"""(.*?)""")?', re.DOTALL)
            for m in pattern.finditer(content):
                func_name = m.group(1)
                docstring = (m.group(2) or "").strip().split("\n")[0]
                
                # Determine severity & tags
                severity = "Normal"
                test_type = "Positive"
                if "critical" in content[max(0, m.start()-150):m.start()]:
                    severity = "Critical"
                elif "high" in content[max(0, m.start()-150):m.start()]:
                    severity = "High"

                if "negative" in func_name or "invalid" in func_name:
                    test_type = "Negative"

                tests.append({
                    "id": f"{py_file.relative_to(PROJECT_ROOT).as_posix()}::{func_name}",
                    "name": docstring or func_name.replace("test_", "").replace("_", " ").title(),
                    "func_name": func_name,
                    "file_path": py_file.relative_to(PROJECT_ROOT).as_posix(),
                    "doc": docstring,
                    "severity": severity,
                    "type": test_type,
                    "tags": ["playwright", canonical_key]
                })
        except Exception as e:
            print(f"Error parsing {py_file}: {e}")

        if tests:
            modules.append({
                "module_id": module_name,
                "module_name": clean_name,
                "icon": icon,
                "file_path": py_file.relative_to(PROJECT_ROOT).as_posix(),
                "tests": tests,
                "sort_order": sort_order
            })

    modules.sort(key=lambda m: m["sort_order"])
    return modules


def run_tests_worker(selected_tests, selected_suites, headless, client, station_ids, env, trigger):
    global current_process, execution_state

    start_ts = time.time()
    run_id = f"RUN-{datetime.now().strftime('%m%d%Y-%H%M%S')}"

    with state_lock:
        execution_state["is_running"] = True
        execution_state["run_id"] = run_id
        execution_state["status"] = "running"
        execution_state["start_time"] = datetime.now().isoformat()
        execution_state["end_time"] = None
        execution_state["logs"] = []
        execution_state["total_tests"] = len(selected_tests) if selected_tests else 0
        execution_state["passed_tests"] = 0
        execution_state["failed_tests"] = 0
        execution_state["exit_code"] = 0
        execution_state["client"] = client

    header_msg = f"⚡ ElectreeFi Playwright Automation Cockpit - Client: {client.upper()} - Run ID: {run_id}"
    execution_state["logs"].append(header_msg)
    notify_subscribers(header_msg)

    mode_label = "Headless" if headless else "Chrome (Visible)"
    config_msg = f"🔧 Configuration: Client={client.upper()} | Browser={mode_label} | Env={env} | StationIDs='{station_ids}'"
    execution_state["logs"].append(config_msg)
    notify_subscribers(config_msg)

    try:
        # Build pytest command line
        cmd = [
            str(VENV_PYTEST),
            "-v",
            "-s",
            "--tb=short",
            f"--client={client}",
        ]

        if not headless:
            cmd.append("--visible")
            cmd.append("--headed")

        if station_ids:
            cmd.append(f"--station-ids={station_ids}")

        # Generate HTML report
        report_file = REPORTS_DIR / f"report_{run_id}.html"
        cmd.append(f"--html={report_file}")
        cmd.append("--self-contained-html")
        css_file = RUNNER_DIR / "static" / "css" / "report.css"
        if css_file.exists():
            cmd.append(f"--css={css_file}")

        # Add test filters or suite paths
        canonical_client = CLIENT_ALIASES.get(client.lower(), client.lower())
        client_test_dir = TESTS_DIR / canonical_client

        if selected_tests:
            for t in selected_tests:
                if "::" in t:
                    parts = t.split("::", 1)
                    file_part = parts[0].replace("\\", "/").strip()
                    func_part = parts[1]
                    target_file = Path(file_part)
                    if not target_file.is_absolute():
                        target_file = (PROJECT_ROOT / file_part).resolve()
                    if not target_file.is_file():
                        target_file = (client_test_dir / file_part).resolve()

                    if target_file.is_file():
                        try:
                            rel = target_file.relative_to(PROJECT_ROOT).as_posix()
                            cmd.append(f"{rel}::{func_part}")
                        except ValueError:
                            cmd.append(f"{target_file.as_posix()}::{func_part}")
                    else:
                        cmd.append(str(t))
                else:
                    cmd.extend(["-k", t])
        elif selected_suites:
            for s in selected_suites:
                s_clean = str(s).replace("\\", "/").strip()
                s_path = Path(s_clean)
                if not s_path.is_absolute():
                    s_path = (PROJECT_ROOT / s_clean).resolve()
                if not s_path.exists():
                    candidate = (client_test_dir / s_clean).resolve()
                    if candidate.exists():
                        s_path = candidate
                    elif (client_test_dir / f"{s_clean}.py").resolve().exists():
                        s_path = (client_test_dir / f"{s_clean}.py").resolve()
                try:
                    cmd.append(s_path.relative_to(PROJECT_ROOT).as_posix())
                except ValueError:
                    cmd.append(s_path.as_posix())
        else:
            cmd.append(str(client_test_dir.relative_to(PROJECT_ROOT).as_posix()))

        exec_cmd_str = " ".join(cmd)
        cmd_info = f"🚀 Executing: {exec_cmd_str}\n" + ("=" * 70)
        execution_state["logs"].append(cmd_info)
        notify_subscribers(cmd_info)

        # Subprocess execution environment
        proc_env = os.environ.copy()
        proc_env["TARGET_CLIENT"] = client
        proc_env["HEADLESS"] = "true" if headless else "false"
        if station_ids:
            proc_env["STATION_IDS"] = str(station_ids)

        exit_code = 1
        try:
            current_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                cwd=str(PROJECT_ROOT),
                env=proc_env
            )

            for line in iter(current_process.stdout.readline, ''):
                clean_line = line.rstrip()
                with state_lock:
                    execution_state["logs"].append(clean_line)
                    stripped = clean_line.strip()
                    if stripped == "PASSED" or " PASSED" in clean_line or re.search(r'\bPASSED\b', clean_line):
                        # Avoid double counting if summary line appears
                        if not clean_line.startswith("==="):
                            execution_state["passed_tests"] += 1
                    elif stripped == "FAILED" or " FAILED" in clean_line or re.search(r'\bFAILED\b', clean_line):
                        if not clean_line.startswith("==="):
                            execution_state["failed_tests"] += 1
                notify_subscribers(clean_line)

            current_process.stdout.close()
            exit_code = current_process.wait()
        except Exception as e:
            err_msg = f"❌ Execution Exception: {str(e)}"
            with state_lock:
                execution_state["logs"].append(err_msg)
            notify_subscribers(err_msg)
            exit_code = 255
        finally:
            current_process = None

        elapsed_sec = round(time.time() - start_ts, 2)
        final_status = "completed" if exit_code == 0 else "failed"
        done_msg = f"\n🏁 Execution Finished with status: {final_status.upper()} (Exit code: {exit_code}) in {elapsed_sec}s"
        execution_state["logs"].append(done_msg)
        notify_subscribers(done_msg)

        with state_lock:
            execution_state["is_running"] = False
            execution_state["status"] = final_status
            execution_state["end_time"] = datetime.now().isoformat()
            execution_state["duration"] = elapsed_sec
            execution_state["exit_code"] = exit_code

        save_history({
            "run_id": run_id,
            "timestamp": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
            "status": final_status,
            "exit_code": exit_code,
            "duration": elapsed_sec,
            "tests_count": len(selected_tests) if selected_tests else "All",
            "headless": headless,
            "client": client,
            "report_file": report_file.name if report_file.exists() else None
        })
    except Exception as e:
        err_msg = f"❌ Fatal Worker Error: {str(e)}\n{traceback.format_exc()}"
        with state_lock:
            execution_state["logs"].append(err_msg)
            execution_state["is_running"] = False
            execution_state["status"] = "failed"
            execution_state["end_time"] = datetime.now().isoformat()
        notify_subscribers(err_msg)
        with state_lock:
            execution_state["logs"].append(err_msg)
            execution_state["is_running"] = False
            execution_state["status"] = "failed"
            execution_state["end_time"] = datetime.now().isoformat()
        notify_subscribers(err_msg)


# ----------------------------------------------------------------------
# Flask API Routes
# ----------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/clients", methods=["GET"])
def api_clients():
    current_clients = load_clients()
    items = []
    for key, c in current_clients.items():
        items.append({
            "key": key,
            "name": c.get("name", key),
            "group": c.get("group", ""),
            "host": c.get("host", ""),
            "username": c.get("username", ""),
            "env_label": c.get("env_label", ""),
            "login_note": c.get("login_note", ""),
            "has_captcha": c.get("has_captcha", False),
        })
    return jsonify({"success": True, "clients": items, "default": DEFAULT_CLIENT})


@app.route("/api/config", methods=["GET"])
def api_get_config():
    clients = load_clients()
    return jsonify({
        "success": True,
        "clients": clients,
        "environments": ["Dev", "Staging", "PreProd", "Production"]
    })


@app.route("/api/config", methods=["POST"])
def api_save_config():
    data = request.get_json() or {}
    client_key = data.get("client_key", "").strip().lower()
    if not client_key:
        return jsonify({"success": False, "message": "Client key is required."}), 400

    clients = load_clients()
    clients[client_key] = {
        "name": data.get("name", client_key),
        "group": data.get("group", ""),
        "host": data.get("host", "").rstrip("/"),
        "username": data.get("username", ""),
        "password": data.get("password", ""),
        "env_label": data.get("env_label", "Dev"),
        "cpo_name": data.get("cpo_name", ""),
        "has_captcha": bool(data.get("has_captcha", False)),
        "default_station_id": str(data.get("default_station_id", "")),
        "login_note": data.get("login_note", "")
    }
    save_clients(clients)
    return jsonify({
        "success": True,
        "message": f"Configuration for '{clients[client_key]['name']}' ({data.get('env_label', 'Dev')}) saved successfully.",
        "clients": clients
    })


@app.route("/api/report/latest")
def api_latest_report():
    reports = sorted(REPORTS_DIR.glob("*.html"), key=os.path.getmtime, reverse=True)
    if reports:
        return send_file(reports[0])
    return render_template("report_placeholder.html")


@app.route("/api/tests", methods=["GET"])
def api_tests():
    client = request.args.get("client", DEFAULT_CLIENT)
    modules = discover_client_tests(client)
    total_tests = sum(len(m["tests"]) for m in modules)
    return jsonify({
        "success": True,
        "client": client,
        "modules": modules,
        "total_modules": len(modules),
        "total_tests": total_tests
    })


@app.route("/api/run", methods=["POST"])
def api_run():
    global execution_state
    with state_lock:
        if execution_state["is_running"]:
            return jsonify({
                "success": False,
                "message": "Another test execution is already running. Please wait or stop it."
            }), 400

    data = request.get_json() or {}
    selected_tests = data.get("tests", [])
    selected_suites = data.get("suites", [])
    headless = data.get("headless", True)
    client = data.get("client", DEFAULT_CLIENT)
    station_ids = data.get("station_ids", "")
    env = data.get("env", "Dev / Staging")
    trigger = data.get("trigger", "Playwright Cockpit")

    thread = threading.Thread(
        target=run_tests_worker,
        args=(selected_tests, selected_suites, headless, client, station_ids, env, trigger),
        daemon=True
    )
    thread.start()

    return jsonify({"success": True, "message": "Test execution started successfully."})


@app.route("/api/stop", methods=["POST"])
def api_stop():
    global current_process
    if current_process and current_process.poll() is None:
        try:
            current_process.terminate()
            time.sleep(1)
            if current_process.poll() is None:
                current_process.kill()
            notify_subscribers("🛑 Execution terminated by user.")
            return jsonify({"success": True, "message": "Execution stopped."})
        except Exception as e:
            return jsonify({"success": False, "message": str(e)}), 500
    return jsonify({"success": False, "message": "No active test run to stop."})


@app.route("/api/status", methods=["GET"])
def api_status():
    with state_lock:
        state_copy = dict(execution_state)
        if state_copy.get("is_running") and state_copy.get("start_time"):
            try:
                st = datetime.fromisoformat(state_copy["start_time"])
                state_copy["duration"] = round((datetime.now() - st).total_seconds(), 1)
            except Exception:
                pass
        return jsonify(state_copy)


@app.route("/api/stream")
def api_stream():
    """Server-Sent Events endpoint streaming real-time terminal output."""
    def event_stream():
        q = queue.Queue()
        active_subscribers.append(q)
        try:
            # Yield initial snapshot
            with state_lock:
                for line in execution_state["logs"][-50:]:
                    yield f"data: {json.dumps({'log': line})}\n\n"

            while True:
                try:
                    msg = q.get(timeout=20)
                    yield f"data: {json.dumps({'log': msg})}\n\n"
                except queue.Empty:
                    yield f": keep-alive\n\n"
        except GeneratorExit:
            if q in active_subscribers:
                active_subscribers.remove(q)

    return Response(event_stream(), mimetype="text/event-stream")


@app.route("/api/history", methods=["GET"])
def api_history():
    return jsonify(load_history())


@app.route("/reports/<path:filename>")
def serve_report(filename):
    return send_from_directory(str(REPORTS_DIR), filename)


@app.route("/screenshots/<path:filename>")
def serve_screenshot(filename):
    return send_from_directory(str(SCREENSHOTS_DIR), filename)


if __name__ == "__main__":
    port = int(os.environ.get("RUNNER_PORT", 8080))
    print("\n" + "=" * 70)
    print("  ⚡ ELECTREEFI & CMS PLAYWRIGHT AUTOMATION COCKPIT")
    print(f"  🌐 Local Cockpit URL: http://127.0.0.1:{port}")
    print("  🚀 Framework Engine:  Pure Playwright with Python & Pytest")
    print("  📋 Modules Included: 11-Step Onboarding, Stations, Deletion, Login")
    print("=" * 70 + "\n")
    app.run(host="0.0.0.0", port=port, debug=False, threaded=True)
