"""Runs ElectreeFi Phase 1 tests on a real Android device through Appium (UiAutomator2)."""
import json
import os
import shutil
import subprocess
import time
import traceback
import urllib.request
from pathlib import Path

from config import config
from utils.api_logger import ApiTelemetryCollector
from utils.crash_check import scan_logcat, dismiss_crash_dialog
from utils.ef_android import EFAndroid, StepFailed, Blocked
from utils.ef_phase1_tests import HANDLERS as P1_HANDLERS
from utils.ef_phase23_tests import HANDLERS as P23_HANDLERS
from utils.ef_step_engine import run_case

HANDLERS = {**P1_HANDLERS, **P23_HANDLERS}


def handler_for(test):
    """Phase 1-3: hand-written handler. Phase 4: workbook steps through the step engine."""
    if test.get("phase") == 4:
        return lambda app, ctx, t=test: run_case(app, ctx, t)
    return HANDLERS.get(test["id"])

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SHOTS_DIR = REPORTS_DIR / "screenshots"
RUNS_DIR = REPORTS_DIR / "android_runs"
CAPTURE_DIR = REPORTS_DIR / "api_capture"


def adb_devices():
    out = subprocess.run(["adb", "devices"], capture_output=True, text=True, check=False).stdout
    return [l.split()[0] for l in out.splitlines()[1:] if l.strip().endswith("\tdevice")]


def appium_ready():
    try:
        with urllib.request.urlopen(f"{config.APPIUM_SERVER_URL}/status", timeout=2) as r:
            return json.loads(r.read().decode()).get("value", {}).get("ready", False)
    except Exception:
        return False


def ensure_appium(emit, wait=120):
    if appium_ready():
        return True
    exe = shutil.which("appium") or shutil.which("appium.cmd")
    if not exe:
        return False
    emit("   🛰️ [APPIUM] Starting Appium server (first start takes ~40s)...")
    env = dict(os.environ, ANDROID_HOME=os.getenv("ANDROID_HOME", r"D:\Android\Sdk"),
               ANDROID_SDK_ROOT=os.getenv("ANDROID_SDK_ROOT", r"D:\Android\Sdk"),
               JAVA_HOME=os.getenv("JAVA_HOME", r"C:\Program Files\Java\jdk-21.0.11"))
    log = open(REPORTS_DIR / "appium_server.log", "a", encoding="utf-8")
    subprocess.Popen([exe, "server", "--address", "127.0.0.1", "--port", config.APPIUM_SERVER_URL.rsplit(":", 1)[-1],
                      "--use-drivers", "uiautomator2"],
                     stdout=log, stderr=subprocess.STDOUT, env=env,
                     creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0)
    deadline = time.time() + wait
    while time.time() < deadline:
        time.sleep(2)
        if appium_ready():
            return True
    return False


def _save_api_calls(tid, summary_path):
    try:
        data = json.loads(Path(summary_path).read_text(encoding="utf-8"))
        calls = data.get("api_transactions", [])
    except Exception:
        calls = []
    for c in calls:
        code = c.get("status_code") or 0
        c.setdefault("summary", (c.get("url", "").split("?")[0].rsplit("/", 1)[-1]))
        if code >= 400:
            c.setdefault("failure_reason", f"HTTP {code}")
    CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
    (CAPTURE_DIR / f"{tid}.json").write_text(json.dumps(calls, indent=2, ensure_ascii=False), encoding="utf-8")
    return calls


def _block_all(target_tests, active_run, emit, reason):
    for t in target_tests:
        t.update(status="BLOCKED", actual_result=f"BLOCKED: {reason}", duration="0s")
        active_run["completed"] += 1
    emit(f"⛔ [BLOCKED] {reason}")


def execute_android_suite(target_tests, emit, active_run, otp_state, action_state, client="electreefi"):
    from config.clients import CLIENTS
    from utils.test_data_store import client_env
    with client_env(client):
        return _execute(target_tests, emit, active_run, otp_state, action_state, client, CLIENTS[client])


def _execute(target_tests, emit, active_run, otp_state, action_state, client, cfg):
    target_tests = sorted(target_tests, key=lambda t: t.get("phase", 1))   # run phase by phase
    devices = adb_devices()
    phases = sorted({t.get("phase", 1) for t in target_tests})
    emit(f"⚡ [RUNNER INIT] {cfg['name']} Android ({cfg['app_id']} v{cfg['app_version']}) | phases {phases} | {len(target_tests)} test(s)")
    emit(f"👤 Test account: {os.getenv('EF_USER_MOBILE') or '(not set)'} - data from Test Data page ({cfg.get('data_prefix', 'EF_')}*)")
    if not devices:
        _block_all(target_tests, active_run, emit, "No Android device connected (adb devices is empty). "
                                                  "Connect the phone with USB debugging and re-run.")
        return
    device = config.ANDROID_UDID if config.ANDROID_UDID in devices else devices[0]
    emit(f"📱 Device: {device}")
    if not ensure_appium(emit):
        _block_all(target_tests, active_run, emit, f"Appium server not reachable at {config.APPIUM_SERVER_URL} "
                                                  "and could not be started (run start_appium.bat).")
        return

    from utils.driver_factory import DriverFactory
    installed = subprocess.run(["adb", "-s", device, "shell", "pm", "path", cfg["app_id"]],
                               capture_output=True, text=True, check=False).stdout.strip()
    if not installed and not cfg.get("app_path"):
        _block_all(target_tests, active_run, emit, f"{cfg['name']} ({cfg['app_id']}) is not installed on {device}.")
        return
    try:
        driver = DriverFactory.create_driver("android", cfg["app_id"], cfg.get("app_activity"), cfg.get("app_path") or None)
    except Exception as e:
        _block_all(target_tests, active_run, emit, f"Could not start Appium session: {str(e).splitlines()[0][:300]}")
        return
    app = EFAndroid(driver, device, emit, pkg=cfg["app_id"])
    shared = {}
    emit("-" * 70)
    try:
        for idx, test in enumerate(target_tests):
            if not active_run["is_running"]:
                emit("⏹ [ABORTED] Execution halted by user.")
                break
            tid = test["id"]
            handler = handler_for(test)
            test["status"] = "RUNNING"
            active_run["current_test"] = f"{tid}: {test['name']}"
            emit(f"\n▶ [{idx + 1}/{len(target_tests)}] {tid} - {test['name']}  [{test['module']}]")
            run_dir = RUNS_DIR / tid / time.strftime("%Y%m%d_%H%M%S")
            step = {"n": 0}

            def artifact(name, _dir=run_dir):
                step["n"] += 1
                app.screenshot(_dir / f"{step['n']:02d}_{name}.png")
                app.dump(_dir / f"{step['n']:02d}_{name}.xml")

            collector = ApiTelemetryCollector(test_name=tid, base_dir=BASE_DIR, adb_device=device)
            ctx = {"emit": emit, "otp_state": otp_state, "action_state": action_state, "client": client,
                   "is_running": lambda: active_run["is_running"], "run_dir": run_dir,
                   "artifact": artifact, "shared": shared,
                   "api_calls": lambda c=collector: c._parse_okhttp_transactions(app.adb("logcat", "-d", "-v", "threadtime", timeout=30))}
            for old in ("before", "after", "failure_annotated"):
                (SHOTS_DIR / f"{tid}_{old}.png").unlink(missing_ok=True)
            start = time.time()
            collector.start_capture()
            status, result = "FAILED", ""
            try:
                if handler is None:
                    raise Blocked("No automation written for this case yet.")
                app.screenshot(SHOTS_DIR / f"{tid}_before.png")
                result = handler(app, ctx)
                status = "PASSED"
            except Blocked as e:
                status, result = "BLOCKED", f"BLOCKED: {e}"
            except StepFailed as e:
                status, result = "FAILED", f"FAILED: {e}"
                emit(f"   🔎 [ON SCREEN] {', '.join(app.screen_texts(15))}")
                artifact("FAILED")
            except Exception as e:
                status, result = "FAILED", f"FAILED (runner error): {type(e).__name__}: {str(e).splitlines()[0][:200]}"
                (run_dir).mkdir(parents=True, exist_ok=True)
                (run_dir / "traceback.txt").write_text(traceback.format_exc(), encoding="utf-8")
                artifact("ERROR")
            finally:
                otp_state.update(waiting=False, otp=None)
            dialog = dismiss_crash_dialog(app.d)        # 'X keeps stopping' / 'isn't responding'
            if status != "BLOCKED":
                app.screenshot(SHOTS_DIR / f"{tid}_after.png")
            summary = collector.stop_capture(test_status=status, error_message=result if status == "FAILED" else "")
            calls = _save_api_calls(tid, summary)
            # ---- crash / ANR check for EVERY test (logcat slice of this test only) ----
            try:
                crashes = scan_logcat(Path(collector.logcat_file).read_text(encoding="utf-8", errors="replace"), app.pkg)
            except Exception:
                crashes = []
            if crashes or dialog:
                run_dir.mkdir(parents=True, exist_ok=True)
                (run_dir / "crash.txt").write_text(
                    "\n\n".join(f"[{c['kind']}] {c['summary']}\n{c['detail']}" for c in crashes) + (f"\n\nDialog: {dialog}" if dialog else ""),
                    encoding="utf-8")
                first = crashes[0] if crashes else {"kind": "CRASH", "summary": dialog}
                emit(f"   💥 [APP {first['kind']}] {first['summary']}  (log: {run_dir.name}\\crash.txt)")
                status = "FAILED"
                result = f"APP {first['kind']}: {first['summary']}. " + (result.replace("PASSED: ", "Flow before crash: ") if result else "")
                shared["crash_count"] = shared.get("crash_count", 0) + 1
                app.restart()
            bad = [c for c in calls if (c.get("status_code") or 0) >= 500]
            if status == "PASSED" and bad:
                status = "FAILED"
                result = (f"FAILED: UI flow passed but {len(bad)} API call(s) returned 5xx: "
                          + "; ".join(f"{c['method']} {c['url']} -> {c['status_code']}" for c in bad[:3]))
            test.update(status=status, actual_result=result, duration=f"{round(time.time() - start, 1)}s")
            active_run["completed"] += 1
            icon = {"PASSED": "🟢", "FAILED": "🔴", "BLOCKED": "⛔"}[status]
            emit(f"   📡 [API] {len(calls)} call(s) captured from logcat")
            emit(f"   {icon} {tid} {status}: {result[:220]}")
        emit(f"💥 [STABILITY] App crashes/ANRs detected in this run: {shared.get('crash_count', 0)}")
    finally:
        try:
            driver.quit()
        except Exception:
            pass
