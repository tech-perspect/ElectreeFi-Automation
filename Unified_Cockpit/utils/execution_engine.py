"""
Shared Execution Engine
=======================
One entry point, `run_tests()`, used by BOTH the Execution Orchestrator (manual runs,
live SSE) and the Cron Scheduler (nightly runs + morning email). Nothing is simulated:

  * robot / web : one `robot` process per matched .robot suite file (several --test
                  patterns), per-test status parsed from output.xml, PASS+FAIL screenshots
                  from ScreenshotOnPassListener.
  * appium      : a `device_jobs` row is queued for the selected physical device; the
                  Device Agent on that node runs pytest and uploads results (see
                  device_api.py / Appium/device_agent/agent.py). Results are mapped back by
                  pytest node id.
  * e2e / other : reported as SKIPPED ("not automated yet"), never as a fake PASS.

Output: new_format report at Reports/<Client>/<DDMMYYYY_HHMMSS>/report.html + an entry in
reports_registry.json. Returns a summary dict with real counts.
"""

import base64
import contextvars
import fnmatch
import io
import json
import os
import re
import subprocess
import sys
import threading
import time
import zipfile
from datetime import datetime, timedelta
from pathlib import Path

# Keep a single module instance whether imported as 'execution_engine' or 'utils.execution_engine'
if "execution_engine" in sys.modules and "utils.execution_engine" not in sys.modules:
    sys.modules["utils.execution_engine"] = sys.modules["execution_engine"]
elif "utils.execution_engine" in sys.modules and "execution_engine" not in sys.modules:
    sys.modules["execution_engine"] = sys.modules["utils.execution_engine"]

try:
    import db_manager
except Exception:  # pragma: no cover
    from utils import db_manager

try:
    from new_format_report_generator import generate_execution_new_format_report
except Exception:  # pragma: no cover
    from utils.new_format_report_generator import generate_execution_new_format_report

_REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CONFIG = {
    "reports_dir": _REPO_ROOT / "Reports",
    "automation_dir": _REPO_ROOT,
    "venv_robot": "robot",
    "robot_listener": str(_REPO_ROOT / "resources" / "ScreenshotOnPassListener.py"),
    "registry_file": Path(__file__).resolve().parent.parent / "reports_registry.json",
    "appium_job_timeout_sec": int(os.getenv("APPIUM_JOB_TIMEOUT_SEC", str(8 * 3600))),
    "appium_per_test_timeout_sec": int(os.getenv("APPIUM_PER_TEST_TIMEOUT_SEC", "300")),
    "appium_reruns": int(os.getenv("APPIUM_RERUNS", "1")),
    "node_lost_after_sec": 600,
}
_registry_lock = threading.Lock()


def configure(**kwargs):
    """Called once by unified_server so manual and cron runs share identical paths."""
    for k, v in kwargs.items():
        if v is not None:
            CONFIG[k] = Path(v) if k in ("reports_dir", "automation_dir", "registry_file") else v


# ------------------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------------------
def _ts():
    return datetime.now().strftime("%H:%M:%S")


def _shot_entry(path: Path, name: str, report_dir: Path):
    """Screenshot for the report.
    data : image data-URI embedded in report.html (works offline / as an email attachment). Wide web
           screenshots keep their full width (up to 1920 px) as lossless WebP, so CMS text is pixel-exact
           (no blur) and the file is still smaller than the old JPEG; portrait phone shots keep 720 px.
    full : relative link to the original PNG next to report.html; the full-screen viewer opens it
           (falls back to `data` when the file is not reachable, e.g. in an emailed copy)."""
    rel = None
    try:
        rel = path.resolve().relative_to(report_dir.resolve()).as_posix()
    except Exception:
        pass
    try:
        from PIL import Image
        with Image.open(path) as im:
            im = im.convert("RGB")
            landscape = im.width >= im.height
            im.thumbnail((1440, 1440) if landscape else (720, 1560), Image.LANCZOS)
            buf = io.BytesIO()
            mime = "image/webp"
            try:
                # Sharp WebP keeps reports crisp while staying compact enough for SMTP attachments
                if landscape:
                    im.save(buf, "WEBP", quality=82, method=4)
                else:
                    im.save(buf, "WEBP", quality=88, method=4)
            except Exception:
                buf = io.BytesIO()
                mime = "image/jpeg"
                im.save(buf, "JPEG", quality=88, optimize=True, subsampling=0)
        entry = {"name": name, "data": f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode("ascii")}
        if rel:
            entry["full"] = rel
        return entry
    except Exception:
        return {"name": name, "data": rel} if rel else None


def _match_robot_file(tc, candidate_files):
    """Same matching rules the orchestrator has always used (suite_file, then module code)."""
    matched = candidate_files[0]
    if tc.get("suite_file"):
        want = str(tc["suite_file"]).replace("\\", "/").rsplit("/", 1)[-1].lower()
        for cf in candidate_files:
            if cf.name.lower() == want:
                matched = cf
                break
    m_code = (tc.get("module_code") or "").lower()
    rules = [("login", "login"), ("alert", "alert"), ("energy", "energy"), ("pos", "pos"),
             ("charging_station", "charging_station"), ("complete_onboarding", "complete_onboarding"),
             ("e2e_onboarding", "e2e_onboarding"), ("e2e_toggle", "toggle"), ("end_user", "end_user"),
             ("menu_link", "menu_link"), ("smoke", "smoke"), ("station_deletion", "station_deletion")]
    for cf in candidate_files:
        stem = cf.stem.lower()
        if any(key in m_code and frag in stem for key, frag in rules):
            return cf
    return matched


def _norm(s):
    return re.sub(r"\s+", "", str(s or "")).lower()


def _robot_test_shots(test, out_dir):
    """Screenshot files a Robot test really took, in order, read from its logged <img src=...> messages
    (works whatever the suite names its screenshots)."""
    srcs = []

    def walk(item, depth=0):
        if item is None or depth > 40:
            return
        msg = getattr(item, "message", None)
        if getattr(item, "html", False) and msg and "<img" in str(msg):
            srcs.extend(re.findall(r'src="([^"]+\.(?:png|jpg|jpeg))"', str(msg), flags=re.IGNORECASE))
        for child in (getattr(item, "body", None) or []):
            walk(child, depth + 1)
        for attr in ("setup", "teardown"):
            sub = getattr(item, attr, None)
            if sub is not None and sub is not item and getattr(sub, "name", None):
                walk(sub, depth + 1)

    walk(test)
    files = []
    for s in dict.fromkeys(srcs):
        p = (out_dir / s)
        if p.is_file() and p.resolve().is_relative_to(out_dir.resolve()):
            files.append(p)
    return files


# Live markers printed by Appium/tests/conftest.py and utils/robot_live_listener.py
_RUN_RE = re.compile(r"^\s*\[RUNNING\]\s+(.+?)\s*$")
_RES_RE = re.compile(r"^\s*\[RESULT\]\s+(PASSED|FAILED|ERROR|SKIPPED|RERUN|PASS|FAIL|SKIP|NOT RUN)\s+(.+?)(?:\s+([\d.]+)s)?\s*$")
_LIVE_STATUS = {"PASSED": "PASS", "PASS": "PASS", "FAILED": "FAIL", "ERROR": "FAIL", "FAIL": "FAIL",
                "SKIPPED": "SKIP", "SKIP": "SKIP", "NOT RUN": "SKIP"}


def _handle_live(line, lookup, on_live, log):
    """Turns a live marker into a readable log line + progress update. Returns True if handled."""
    m = _RUN_RE.match(line)
    if m:
        tc = lookup(m.group(1))
        if tc:
            log(f"[{_ts()}] ▶ RUNNING   {tc['code']}  {tc['name']}")
            if on_live:
                on_live("start", tc)
        else:
            log(f"[{_ts()}] ▶ RUNNING   {m.group(1)}")
        return True
    m = _RES_RE.match(line)
    if m:
        raw, name, secs = m.group(1), m.group(2), m.group(3)
        tc = lookup(name)
        if raw == "RERUN":
            log(f"[{_ts()}] ↻ RETRYING  {tc['code'] if tc else name} (failed once, running it again)")
            return True
        status = _LIVE_STATUS.get(raw, "SKIP")
        icon = {"PASS": "✓", "FAIL": "✗"}.get(status, "•")
        label = f"{tc['code']}  {tc['name']}" if tc else name
        log(f"[{_ts()}] {icon} {status:<8} {label}" + (f"  ({secs}s)" if secs else ""))
        if tc and on_live:
            on_live("end", tc, status)
        return True
    return False


# ------------------------------------------------------------------------------
# Robot Framework (web CMS)
# ------------------------------------------------------------------------------
def _server_has_display():
    return os.name == "nt" or bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


def _resolve_web_target(mode, web_device_id, log):
    """Where the Robot suites run. Headed runs go to the Chrome of a PC that runs the Device Agent
    (the server has no screen). Returns (mode, device_row_or_None)."""
    if mode != "headed":
        return mode, None
    if web_device_id:
        dev = _device_row(web_device_id)
        if dev and dev["platform"] == "web" and dev["status"] != "offline" and _node_online(dev["node_last_seen"]):
            log(f"[{_ts()}] [WEB] Headed run: Chrome opens on PC '{dev['node_name']}' ({dev['model'] or 'Chrome'}). "
                "The PC runs the same test code as the server.")
            return mode, dev
        log(f"[{_ts()}] [WARN] The selected PC for the visible browser is offline (start the Device Agent on it).")
    if _server_has_display():
        return mode, None
    log(f"[{_ts()}] [WARN] Headed mode needs a PC running the Device Agent (Device Lab). The server has no screen, "
        "so this run uses headless Chrome on the server instead.")
    return "headless", None


_BUNDLE_EXT = {".robot", ".resource", ".py", ".js", ".json", ".yaml", ".yml", ".txt", ".csv", ".xlsx"}


def _build_robot_bundle(project_key, job_tag, e2e=False):
    """Zip of the Robot code the server runs (tests/<client>, resources, config, the created-stations
    ledger and the live listener), handed to the PC agent for a headed run. Kept outside Reports/.
    E2E (CMS + App) suites also need the adb app helpers in Appium/utils."""
    root = Path(CONFIG["automation_dir"])
    bdir = root / ".agent_bundles"
    bdir.mkdir(exist_ok=True)
    path = bdir / f"robot_{job_tag}.zip"
    subs = [f"tests/{project_key}", "resources", "config"] + (["Appium/utils"] if e2e else [])
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        for sub in subs:
            base = root / sub
            if not base.exists():
                continue
            for p in base.rglob("*"):
                if p.is_file() and "__pycache__" not in p.parts and p.suffix.lower() in _BUNDLE_EXT:
                    zf.write(p, p.relative_to(root).as_posix())
        ledger = root / "results" / f"created_stations_{project_key}.json"
        if ledger.exists():
            zf.write(ledger, f"results/{ledger.name}")
        tickets = root / "results" / "created_support_tickets.txt"
        if e2e and tickets.exists():
            zf.write(tickets, f"results/{tickets.name}")
        zf.write(Path(__file__).resolve().parent / "robot_live_listener.py", "_cockpit/robot_live_listener.py")
    return path


def _merge_ledger(project_key, ledger_text, log):
    """Stations a headed run on a PC created / deleted are written back to the server ledger."""
    if not ledger_text:
        return
    try:
        theirs = json.loads(ledger_text)
        p = Path(CONFIG["automation_dir"]) / "results" / f"created_stations_{project_key}.json"
        p.parent.mkdir(exist_ok=True)
        p.write_text(json.dumps(theirs, indent=2), encoding="utf-8")
        log(f"[{_ts()}] [WEB] Created-stations ledger updated from the PC run")
    except Exception as e:
        log(f"[{_ts()}] [WARN] Could not merge the created-stations ledger from the PC: {e}")


def _robot_remote(dev, project_key, suite_file, patterns, variables, out_dir, lookup, log, is_aborted, on_live,
                  run_id, source, cron_history_id, timeout, e2e=False):
    """Queue the suite as a 'web' device job on the PC agent, stream its log, wait for output.xml.
    For an E2E (CMS + App) suite `dev` is the Android phone: the job runs on the PC the phone is
    plugged into and the agent hands the phone's serial to the suite (ANDROID_UDID).
    Returns robot's exit code (None when it did not finish)."""
    reports_root = Path(CONFIG["reports_dir"]).resolve()
    tag = f"{int(time.time() * 1000)}"
    bundle = _build_robot_bundle(project_key, tag, e2e=e2e)
    payload = {
        "kind": "robot", "client": project_key, "suite": f"tests/{project_key}/{suite_file.name}",
        "test_patterns": list(dict.fromkeys(patterns.values())), "variables": variables,
        "report_folder": out_dir.resolve().relative_to(reports_root).as_posix(),
        "bundle": bundle.name, "timeout_sec": timeout, "e2e": bool(e2e),
    }
    conn = db_manager.get_db_connection()
    try:
        cur = conn.execute("""INSERT INTO device_jobs (run_id, node_id, device_id, platform, payload_json, status, source,
                              cron_history_id, created_at) VALUES (?, ?, ?, 'web', ?, 'queued', ?, ?, ?)""",
                           (run_id or "", dev["node_id"], dev["id"], json.dumps(payload), source, cron_history_id,
                            datetime.now().isoformat(timespec="seconds")))
        conn.commit()
        job_id = cur.lastrowid
    finally:
        conn.close()
    log(f"[{_ts()}] [WEB] Job #{job_id} queued on '{dev['node_name']}': {suite_file.name}, {len(patterns)} test(s). "
        "Waiting for the PC to pick it up...")

    offset, started, deadline = 0, time.time(), time.time() + timeout + 900
    abort_sent, job = False, None
    try:
        while True:
            time.sleep(2)
            conn = db_manager.get_db_connection()
            try:
                job = dict(conn.execute("SELECT * FROM device_jobs WHERE id = ?", (job_id,)).fetchone())
                node_seen = conn.execute("SELECT last_seen_at FROM device_nodes WHERE id = ?", (dev["node_id"],)).fetchone()[0]
                text = job["log_text"] or ""
                if len(text) > offset:
                    chunk = text[offset:]
                    cut = chunk.rfind("\n") + 1 if job["status"] in ("queued", "running", "abort_requested") else len(chunk)
                    for line in chunk[:cut].splitlines():
                        if line.strip() and not _handle_live(line, lookup, on_live, log):
                            log(f"  │ {line.rstrip()}")
                    offset += cut
                if job["status"] in ("done", "failed", "aborted", "timeout"):
                    break
                new_status, err = None, None
                if is_aborted() and not abort_sent:
                    new_status = "abort_requested" if job["status"] == "running" else "aborted"
                    abort_sent = True
                elif job["status"] == "queued" and time.time() - started > 300:
                    new_status, err = "timeout", f"PC '{dev['node_name']}' did not pick up the job within 5 minutes (is the Device Agent window open?)"
                elif job["status"] in ("running", "abort_requested") and not _node_online(node_seen, CONFIG["node_lost_after_sec"]):
                    new_status, err = "failed", f"Lost contact with PC '{dev['node_name']}' for more than 10 minutes"
                elif time.time() > deadline:
                    new_status, err = "timeout", "Headed run exceeded the maximum run time"
                if new_status:
                    conn.execute("""UPDATE device_jobs SET status = ?, error = COALESCE(?, error),
                                    finished_at = CASE WHEN ? != 'abort_requested' THEN ? ELSE finished_at END WHERE id = ?""",
                                 (new_status, err, new_status, datetime.now().isoformat(timespec="seconds"), job_id))
                    if new_status != "abort_requested":
                        conn.execute("UPDATE devices SET status = 'online' WHERE id = ? AND status = 'busy'", (dev["id"],))
                    conn.commit()
                    job["status"], job["error"] = new_status, err or job.get("error")
                    if new_status in ("aborted", "timeout", "failed"):
                        break
            finally:
                conn.close()
    finally:
        try:
            bundle.unlink()
        except OSError:
            pass
    res = {}
    try:
        res = json.loads(job.get("result_json") or "{}")
    except Exception:
        pass
    _merge_ledger(project_key, res.get("ledger"), log)
    if e2e and res.get("support_tickets"):
        try:
            p = Path(CONFIG["automation_dir"]) / "results" / "created_support_tickets.txt"
            p.parent.mkdir(exist_ok=True)
            p.write_text(res["support_tickets"], encoding="utf-8")
            log(f"[{_ts()}] [E2E] Test-ticket ledger updated from the PC run")
        except Exception as e:
            log(f"[{_ts()}] [WARN] Could not save the test-ticket ledger from the PC: {e}")
    log(f"[{_ts()}] [WEB] Job #{job_id} on '{dev['node_name']}' finished: {job['status'].upper()}"
        + (f" ({job['error']})" if job.get("error") else ""))
    return res.get("rc")


def _run_robot(project_key, tests, mode, report_dir, log, is_aborted, set_active_proc, on_live=None,
               web_dev=None, run_id=None, source="orchestrator", cron_history_id=None, e2e=False):
    robot_dir = Path(CONFIG["automation_dir"]) / "tests" / project_key
    files = sorted(robot_dir.glob("*.robot")) if robot_dir.exists() else []
    if not files:
        for tc in tests:
            tc.update(status="SKIP", error_msg=f"No Robot suites found in tests/{project_key}/", duration="0s")
        log(f"[{_ts()}] [WARN] No .robot suites in tests/{project_key}/ -> {len(tests)} web test(s) SKIPPED")
        return

    groups = {}
    for tc in tests:
        groups.setdefault(_match_robot_file(tc, files), []).append(tc)

    try:
        from robot.api import ExecutionResult
    except Exception:
        ExecutionResult = None

    # File-name order (= plain `robot tests/<client>` order): creation suites run before the e2e map toggle that
    # needs their station, and station_deletion_test (cleanup of automation-created stations) runs last.
    for gi, (suite_file, group) in enumerate(sorted(groups.items(), key=lambda kv: kv[0].name), 1):
        if is_aborted():
            break
        out_dir = report_dir / f"robot_{gi:02d}_{suite_file.stem}"
        out_dir.mkdir(parents=True, exist_ok=True)
        patterns = {tc["code"]: f"*{tc['name'][:25]}*" for tc in group}
        cmd = [CONFIG["venv_robot"], "--outputdir", str(out_dir), "--output", "output.xml",
               "--log", "log.html", "--report", "robot_report.html",
               "--listener", CONFIG["robot_listener"],
               "--listener", str(Path(__file__).resolve().parent / "robot_live_listener.py"),
               "--variable", f"HEADLESS:{'true' if mode == 'headless' else 'false'}",
               "--variable", "ENV:staging", "--variable", f"CLIENT:{project_key}",
               *_robot_login_variables(project_key)]
        for p in dict.fromkeys(patterns.values()):
            cmd += ["--test", p]
        cmd.append(str(suite_file))
        log(f"[{_ts()}] [ROBOT] Suite {suite_file.name}: {len(group)} test(s)")

        def lookup(name, _group=group, _patterns=patterns):
            n = _norm(name)
            return next((tc for tc in _group if fnmatch.fnmatch(n, _norm(_patterns[tc["code"]]))), None)
        timeout = 900 + 240 * len(group)
        t0 = time.time()
        rc = None
        if web_dev:
            # Headed: the PC agent runs the same suite in its visible Chrome and uploads output.xml + screenshots here
            variables = [f"HEADLESS:{'true' if e2e and mode == 'headless' else 'false'}", "ENV:staging",
                         f"CLIENT:{project_key}"]
            la = _robot_login_variables(project_key)
            variables += [la[i + 1] for i in range(0, len(la) - 1, 2)]
            rc = _robot_remote(web_dev, project_key, suite_file, patterns, variables, out_dir, lookup, log,
                               is_aborted, on_live, run_id, source, cron_history_id, timeout, e2e=e2e)
        else:
            try:
                proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                        encoding="utf-8", errors="replace", cwd=str(CONFIG["automation_dir"]))
                set_active_proc(proc)
                for line in iter(proc.stdout.readline, ""):
                    if line.strip() and not _handle_live(line, lookup, on_live, log):
                        log(f"  │ {line.rstrip()}")
                    if is_aborted() or time.time() - t0 > timeout:
                        proc.terminate()
                rc = proc.wait(timeout=60)
            except Exception as e:
                log(f"[{_ts()}] [ERROR] robot failed to start: {e}")
            finally:
                set_active_proc(None)

        results = []
        out_xml = out_dir / "output.xml"
        if ExecutionResult and out_xml.exists():
            try:
                res = ExecutionResult(str(out_xml))

                class _V:
                    def visit_suite(self, s):
                        for t in s.tests:
                            results.append(t)
                        for ch in s.suites:
                            self.visit_suite(ch)
                _V().visit_suite(res.suite)
            except Exception as e:
                log(f"[{_ts()}] [WARN] Could not parse {out_xml.name}: {e}")

        shots = sorted(out_dir.glob("evidence_*.png"))
        for tc in group:
            pat = _norm(patterns[tc["code"]])
            hit = next((t for t in results if fnmatch.fnmatch(_norm(t.name), pat)), None)
            if hit is None:
                reason = ("Run aborted" if is_aborted() else
                          f"Not automated yet: no Robot test in {suite_file.name} matches this test case name"
                          if rc == 252 or (rc is not None and rc <= 250 and out_xml.exists()) else
                          f"Robot produced no result for this test (exit code {rc})")
                tc.update(status="SKIP", error_msg=reason, duration="0s")
                continue
            st = {"PASS": "PASS", "FAIL": "FAIL"}.get(hit.status, "SKIP")
            tc.update(status=st, error_msg=hit.message or "", duration=f"{round(hit.elapsedtime / 1000, 2)}s"
                      if hasattr(hit, "elapsedtime") else f"{round(hit.elapsed_time.total_seconds(), 2)}s")
            tc_shots = _robot_test_shots(hit, out_dir)
            if not tc_shots:                                          # fallback: listener naming convention
                safe = re.sub(r"[^A-Za-z0-9_-]+", "_", hit.name).strip("_")[:48]
                tc_shots = [s for s in shots if s.stem.endswith(safe)][:3]
            raw_entries = [e for e in (_shot_entry(s, f"{tc['code']} - {s.stem.replace('_', ' ')}", report_dir)
                                       for s in tc_shots) if e]
            dedup_entries, seen_data = [], set()
            for e in raw_entries:
                dkey = e.get("data")
                if dkey and dkey in seen_data:
                    continue
                if dkey:
                    seen_data.add(dkey)
                dedup_entries.append(e)
            tc["screenshots"] = dedup_entries[-3:]
        log(f"[{_ts()}] [ROBOT] {suite_file.name} done (exit {rc})")


# ------------------------------------------------------------------------------
# Appium (physical devices through the Device Agent)
# ------------------------------------------------------------------------------
def _device_row(device_id):
    conn = db_manager.get_db_connection()
    try:
        r = conn.execute("""SELECT d.*, n.name AS node_name, n.last_seen_at AS node_last_seen
                            FROM devices d JOIN device_nodes n ON n.id = d.node_id
                            WHERE d.id = ? AND n.is_active = 1""", (device_id,)).fetchone()
        return dict(r) if r else None
    finally:
        conn.close()


def _node_online(last_seen, within_sec=60):
    try:
        return datetime.now() - datetime.fromisoformat(last_seen) < timedelta(seconds=within_sec)
    except Exception:
        return False


# App under test per project, sent with every device job so nodes need no local config.
APP_ENV = {
    "chargein": {
        "ANDROID_APP_PACKAGE": "com.mahendra.chargin",
        "ANDROID_APP_ACTIVITY": "com.mahendra.chargin.ui.splash.SplashScreenActivity",
        "IOS_BUNDLE_ID": "com.chargein.techperspect",
        "ANDROID_APP": "",          # use the app already installed on the phone
    },
}


# Whose test data this run uses: None = the shared profile (admins, cron); a user id = that team
# member's own login. Set per run in run_tests (each run executes in its own thread).
_RUN_DATA_OWNER = contextvars.ContextVar("run_data_owner", default=None)


def _test_data(project_key, platform):
    """Pre-requisite test data (Execution Orchestrator > Test data) for this client/platform."""
    try:
        try:
            import test_data_profiles
        except Exception:
            from utils import test_data_profiles
        return test_data_profiles.get_profile(project_key, platform, _RUN_DATA_OWNER.get())["data"] or {}
    except Exception:
        return {}


def _test_data_line(project_key, platform):
    try:
        try:
            import test_data_profiles
        except Exception:
            from utils import test_data_profiles
        return test_data_profiles.summary_line(project_key, platform, _RUN_DATA_OWNER.get())
    except Exception as e:
        return f"{platform} test data unavailable ({e})"


def _mobile_env(project_key="chargein", platform="android"):
    d = _test_data(project_key, platform)
    mobile, pin = str(d.get("login_mobile", "")), str(d.get("login_pin", ""))
    env = {}
    if mobile and pin:
        env.update(EF_USER_MOBILE=mobile, EF_USER_PIN=pin, CIA_USER_MOBILE=mobile, CIA_USER_PIN=pin)
        if platform == "ios":
            env.update(CHARGEIN_IOS_USER_MOBILE=mobile, CHARGEIN_IOS_USER_PIN=pin)
    return env


def _robot_login_variables(project_key):
    """--variable args that override config/clients.py with the confirmed web test data."""
    d = _test_data(project_key, "web")
    if not (d.get("url") and d.get("user_id") and d.get("password")):
        return []
    host = d["url"].rstrip("/")
    login_url = f"{host}/Account/Login"
    vals = {"BASE_HOST": host, "BASE_URL": login_url, "LOGIN_URL": login_url,
            "LOGIN_USERNAME": d["user_id"], "LOGIN_PASSWORD": d["password"],
            "ELECTREEFI_LOGIN_URL": login_url, "ELECTREEFI_USERNAME": d["user_id"],
            "ELECTREEFI_PASSWORD": d["password"], "TWO_FA": d.get("two_factor_auth") or "No"}
    try:   # page URLs are derived from the host in clients.py, so re-derive them for a changed URL
        import importlib.util
        spec = importlib.util.spec_from_file_location("_robot_clients", Path(CONFIG["automation_dir"]) / "config" / "clients.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for name, route in getattr(mod, "ROUTES", {}).items():
            vals[f"{name}_URL"] = host + route
    except Exception:
        pass
    args = []
    for k, v in vals.items():
        args += ["--variable", f"{k}:{v}"]
    return args


def _run_appium(platform, tests, device_id, run_id, report_dir, log, is_aborted, source, cron_history_id,
                project_key="chargein", on_live=None):
    def skip_all(reason):
        for tc in tests:
            tc.update(status="SKIP", error_msg=reason, duration="0s")
        log(f"[{_ts()}] [WARN] {len(tests)} {platform} test(s) SKIPPED: {reason}")

    no_nodeid = [tc for tc in tests if not tc.get("pytest_nodeid")]
    for tc in no_nodeid:
        tc.update(status="SKIP", duration="0s",
                  error_msg="Not linked to runnable pytest code. Run 'Sync Appium tests from code' in Test Cases.")
    tests = [tc for tc in tests if tc.get("pytest_nodeid")]
    # adb-driven device checks first: once a converted test opens an Appium (UiAutomator2) session,
    # `uiautomator dump` used by the device checks can fail. sorted() is stable, so the order stays.
    tests = sorted(tests, key=lambda tc: 0 if "/device_checks/" in tc["pytest_nodeid"] else 1)
    if no_nodeid:
        log(f"[{_ts()}] [WARN] {len(no_nodeid)} Appium case(s) have no pytest link -> SKIPPED")
    if not tests:
        return {}
    if not device_id:
        skip_all(f"No {platform} device selected for this run")
        return {}
    dev = _device_row(device_id)
    if not dev or dev["platform"] != platform:
        skip_all(f"Selected device #{device_id} is not a registered {platform} device")
        return {}
    if dev["status"] == "offline" or not _node_online(dev["node_last_seen"]):
        skip_all(f"Device {dev['model'] or dev['udid']} on node '{dev['node_name']}' is offline")
        return {"device": dev}

    if dev.get("charging") == 0:
        log(f"[{_ts()}] [WARN] {dev['model'] or dev['udid']} is NOT charging"
            + (f" (battery {dev['battery_level']}%)" if dev.get("battery_level") is not None else "")
            + ". Long runs can stop when the battery runs out; keep the phone on a charger.")

    reports_root = Path(CONFIG["reports_dir"]).resolve()
    payload = {
        "nodeids": [tc["pytest_nodeid"] for tc in tests],
        "report_folder": report_dir.resolve().relative_to(reports_root).as_posix(),
        "env": {**APP_ENV.get(project_key, {}), **_mobile_env(project_key, platform)},
        "timeout_sec": CONFIG["appium_job_timeout_sec"],
        "per_test_timeout": CONFIG["appium_per_test_timeout_sec"],
        "reruns": CONFIG["appium_reruns"],
    }
    conn = db_manager.get_db_connection()
    try:
        cur = conn.execute("""INSERT INTO device_jobs (run_id, node_id, device_id, platform, payload_json, status, source,
                              cron_history_id, created_at) VALUES (?, ?, ?, ?, ?, 'queued', ?, ?, ?)""",
                           (run_id, dev["node_id"], dev["id"], platform, json.dumps(payload), source, cron_history_id,
                            datetime.now().isoformat(timespec="seconds")))
        conn.commit()
        job_id = cur.lastrowid
    finally:
        conn.close()
    log(f"[{_ts()}] [APPIUM] Job #{job_id} queued: {len(tests)} {platform} test(s) on "
        f"{dev['model'] or dev['udid']} @ {dev['node_name']}")

    by_nodeid = {tc["pytest_nodeid"]: tc for tc in tests}
    offset, started, deadline = 0, time.time(), time.time() + CONFIG["appium_job_timeout_sec"] + 1800
    abort_sent = False
    job = None
    while True:
        time.sleep(3)
        conn = db_manager.get_db_connection()
        try:
            job = dict(conn.execute("SELECT * FROM device_jobs WHERE id = ?", (job_id,)).fetchone())
            node_seen = conn.execute("SELECT last_seen_at FROM device_nodes WHERE id = ?", (dev["node_id"],)).fetchone()[0]
            text = job["log_text"] or ""
            if len(text) > offset:
                # only consume complete lines, so a marker split across two uploads is not lost
                chunk = text[offset:]
                cut = chunk.rfind("\n") + 1 if job["status"] in ("queued", "running", "abort_requested") else len(chunk)
                for line in chunk[:cut].splitlines():
                    if line.strip() and not _handle_live(line, by_nodeid.get, on_live, log):
                        log(f"  │ {line.rstrip()}")
                offset += cut
            if job["status"] in ("done", "failed", "aborted", "timeout"):
                break
            new_status = None
            if is_aborted() and not abort_sent:
                new_status = "abort_requested" if job["status"] == "running" else "aborted"
                abort_sent = True
            elif job["status"] == "queued" and time.time() - started > 900:
                new_status = "timeout"
                job["error"] = "Device Agent did not pick up the job within 15 minutes"
            elif job["status"] in ("running", "abort_requested") and not _node_online(node_seen, CONFIG["node_lost_after_sec"]):
                new_status = "failed"
                job["error"] = f"Lost contact with node '{dev['node_name']}' for more than 10 minutes"
            elif time.time() > deadline:
                new_status = "timeout"
                job["error"] = "Appium job exceeded the maximum run time"
            if new_status:
                conn.execute("UPDATE device_jobs SET status = ?, error = COALESCE(?, error), finished_at = CASE WHEN ? != 'abort_requested' THEN ? ELSE finished_at END WHERE id = ?",
                             (new_status, job.get("error"), new_status, datetime.now().isoformat(timespec="seconds"), job_id))
                if new_status != "abort_requested":
                    conn.execute("UPDATE devices SET status = 'online' WHERE id = ? AND status = 'busy'", (dev["id"],))
                conn.commit()
                job["status"] = new_status
                if new_status in ("aborted", "timeout", "failed"):
                    break
        finally:
            conn.close()

    results = {}
    try:
        results = {r["nodeid"]: r for r in (json.loads(job.get("result_json") or "{}").get("tests") or [])}
    except Exception:
        pass
    shots_dir = report_dir / f"appium_{platform}"
    for tc in tests:
        r = results.get(tc["pytest_nodeid"])
        if not r:
            tc.update(status="SKIP", duration="0s",
                      error_msg=job.get("error") or "Test did not run (no result from device agent)")
            continue
        tc["status"] = {"passed": "PASS", "failed": "FAIL", "error": "FAIL"}.get(r.get("outcome"), "SKIP")
        tc["duration"] = f"{r.get('duration', 0)}s"
        tc["error_msg"] = r.get("message", "")
        tc["observation"] = r.get("observation", "")      # what the check saw (report 'Actual Result')
        shot = r.get("screenshot")
        if shot and (shots_dir / shot).exists():
            e = _shot_entry(shots_dir / shot, f"{dev['model'] or platform} - {tc['code']}", report_dir)
            tc["screenshots"] = [e] if e else []
        else:
            tc["screenshots"] = []
    log(f"[{_ts()}] [APPIUM] Job #{job_id} finished: {job['status'].upper()}"
        + (f" ({job['error']})" if job.get("error") else ""))
    return {"device": dev, "job_id": job_id}


# ------------------------------------------------------------------------------
# Public entry point
# ------------------------------------------------------------------------------
def run_tests(project_key, project_name, client_name, tests, *, mode="headless", trigger="manual",
              device_ids=None, log=print, progress=None, is_aborted=lambda: False,
              set_active_proc=lambda p: None, run_id=None, cron_history_id=None, module_label=None,
              data_owner_id=None):
    """
    tests: list of dicts with id, code, name, framework, suite_file, module_code, module_name,
           target_tags, pytest_nodeid, platform.
    device_ids: {"android": <devices.id>, "ios": <devices.id>} for Appium tests.
    Returns summary dict: run_id, total, passed, failed, skipped, duration, status, report_url,
    report_path, folder, platform_label, device_label, executed_tests.
    """
    _RUN_DATA_OWNER.set(data_owner_id)
    device_ids = device_ids or {}
    progress = progress or (lambda **kw: None)
    run_id = run_id or f"RUN_{int(time.time())}"
    start = time.time()
    now_str = datetime.now().strftime("%d%m%Y_%H%M%S")
    client_folder = db_manager.get_client_report_folder_name(project_key)
    report_dir = Path(CONFIG["reports_dir"]) / client_folder / now_str
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / "report.html"
    report_url = f"/reports/{client_folder}/{now_str}/report.html"

    tests = [dict(t) for t in tests]
    for t in tests:
        t.setdefault("code", f"TC-{t.get('id')}")
        t.setdefault("name", "Automation Scenario")
        t["framework"] = (t.get("framework") or "robot").lower()

    web = [t for t in tests if t["framework"] in ("robot", "web")]
    mobile = [t for t in tests if t["framework"] == "appium"]
    # E2E (CMS + App): a Robot suite that drives the CMS in Chrome and the phone over adb
    e2e = [t for t in tests if t["framework"] == "e2e" and str(t.get("suite_file") or "").lower().endswith(".robot")]
    other = [t for t in tests if t not in web and t not in mobile and t not in e2e]

    log(f"[{_ts()}] [INFO] Run {run_id}: {len(web)} web, {len(mobile)} appium, {len(e2e)} e2e, {len(other)} other "
        f"| report folder {report_dir}")

    data_platforms = (["web"] if web or e2e else []) + sorted({(t.get("platform") or "android").lower() for t in mobile})
    test_data_used = [_test_data_line(project_key, p) for p in data_platforms]
    for line in test_data_used:
        log(f"[{_ts()}] [TEST DATA] {line}")

    def push_progress(current=""):
        done = [t for t in tests if t.get("status")]
        progress(total=len(tests), passed=sum(t["status"] == "PASS" for t in done),
                 failed=sum(t["status"] == "FAIL" for t in done),
                 skipped=sum(t["status"] == "SKIP" for t in done), current=current)

    live = {"current": ""}

    def on_live(kind, tc, status=None):
        """Live per-test update from the Robot listener / pytest markers (final results still
        come from output.xml / results.json and overwrite these)."""
        if kind == "start":
            live["current"] = f"{tc['code']} · {tc['name']}"
        elif status:
            tc["status"] = status
        push_progress(live["current"])

    for t in other:
        if t["framework"] == "e2e" and t.get("suite_file"):
            msg = (f"E2E suite {t['suite_file']} needs the phone and a headed browser with the reCAPTCHA ticked "
                   "by hand; run it locally (not from the engine)")
        else:
            msg = f"'{t['framework']}' scenarios are not automated yet (no runnable code)"
        t.update(status="SKIP", duration="0s", error_msg=msg)
    if other:
        log(f"[{_ts()}] [WARN] {len(other)} {other[0]['framework'].upper()} scenario(s) SKIPPED (not automated yet)")
    push_progress()

    web_dev = None
    if web and not is_aborted():
        mode, web_dev = _resolve_web_target(mode, device_ids.get("web"), log)
        _run_robot(project_key, web, mode, report_dir, log, is_aborted, set_active_proc, on_live,
                   web_dev=web_dev, run_id=run_id, source="cron" if trigger == "cron" else "orchestrator",
                   cron_history_id=cron_history_id)
        push_progress("Web suite complete")

    devices_used = []
    if e2e and not is_aborted():
        phone = _device_row(device_ids.get("android")) if device_ids.get("android") else None
        if not phone or phone["platform"] != "android" or phone["status"] == "offline" \
                or not _node_online(phone["node_last_seen"]):
            why = ("No Android phone was selected for the E2E run" if not phone else
                   f"The phone {phone['model'] or phone['udid']} is offline (its PC's Device Agent is not running)")
            for t in e2e:
                t.update(status="SKIP", duration="0s", error_msg=f"{why}. E2E tests need the phone with the "
                         "Charge_IN app logged in, plugged into a PC that runs the Device Agent.")
            log(f"[{_ts()}] [WARN] {len(e2e)} E2E test(s) SKIPPED: {why}")
        else:
            log(f"[{_ts()}] [E2E] {len(e2e)} test(s): Chrome and the phone {phone['model'] or phone['udid']} "
                f"on PC '{phone['node_name']}' ({'headless' if mode == 'headless' else 'visible'} browser)")
            _run_robot(project_key, e2e, mode, report_dir, log, is_aborted, set_active_proc, on_live,
                       web_dev=phone, run_id=run_id, source="cron" if trigger == "cron" else "orchestrator",
                       cron_history_id=cron_history_id, e2e=True)
            devices_used.append(f"{phone['model'] or phone['udid']} (android, {phone['connection']}, E2E)")
        push_progress("E2E suite complete")

    for plat in ("android", "ios"):
        group = [t for t in mobile if (t.get("platform") or "android").lower() == plat]
        if not group:
            continue
        if is_aborted():
            break
        info = _run_appium(plat, group, device_ids.get(plat), run_id, report_dir, log, is_aborted,
                           "cron" if trigger == "cron" else "orchestrator", cron_history_id, project_key, on_live)
        if info.get("device"):
            d = info["device"]
            devices_used.append(f"{d['model'] or d['udid']} ({plat}, {d['connection']})")
        push_progress(f"{plat} suite complete")

    for t in tests:
        if not t.get("status"):
            t.update(status="SKIP", duration="0s", error_msg="Run aborted before this test started")

    passed = sum(t["status"] == "PASS" for t in tests)
    failed = sum(t["status"] == "FAIL" for t in tests)
    skipped = sum(t["status"] == "SKIP" for t in tests)
    total = len(tests)
    duration = round(time.time() - start, 2)
    status = "ABORTED" if is_aborted() else ("COMPLETED" if failed == 0 else "FAILED")

    platforms = [n for n, g in (("Robot Framework Web CMS", web), ("Appium Mobile", mobile),
                                ("E2E (CMS + App)", e2e)) if g]
    platform_label = " + ".join(platforms) or "N/A"
    web_label = (f"Headed Chrome on PC '{web_dev['node_name']}'" if web_dev
                 else f"{'Headless' if mode == 'headless' else 'Headed'} Chrome")
    device_label = ", ".join(([web_label] if web else []) + devices_used) or "N/A"

    try:
        generate_execution_new_format_report(
            project_key=project_key, project_name=project_name, run_id=run_id, executed_tests=tests,
            run_stats={"total": total, "passed": passed, "failed": failed, "skipped": skipped, "duration": duration},
            target_path=str(report_path), trigger_type="Auto via Cron" if trigger == "cron" else "Manual")
    except Exception as e:
        log(f"[{_ts()}] [WARN] new_format report generation failed: {e}")

    rate = round(passed / total * 100, 1) if total else 0.0
    mod_name = module_label or (tests[0].get("module_name") if tests else None) or f"{project_name} Suite"
    entry = {
        "id": run_id, "project_key": project_key, "client_name": client_name or project_name,
        "module_name": mod_name, "title": f"{project_name} - Execution Report ({total} Tests)",
        "app": project_name, "platform": platform_label, "environment": "Staging (Mahi-Staging)",
        "device": device_label, "folder_name": f"{client_folder}/{now_str}",
        "executed_on": datetime.now().strftime("%d/%m/%Y %I:%M %p"), "server_path": str(report_path),
        "total": total, "passed": passed, "failed": failed, "skipped": skipped, "duration": f"{duration}s",
        "pass_rate": rate, "status": status, "report_url": report_url, "download_url": report_url,
        "trigger": trigger, "test_data": test_data_used,
        "description": (f"Executed {total} scenarios on Staging (Mahi-Staging): {passed} Passed, {failed} Failed, "
                        f"{skipped} Skipped ({rate}%). Devices: {device_label}."),
    }
    try:
        with _registry_lock:
            reg = Path(CONFIG["registry_file"])
            cur = json.loads(reg.read_text(encoding="utf-8")) if reg.exists() else []
            cur = [r for r in cur if r.get("id") != run_id]
            cur.insert(0, entry)
            reg.write_text(json.dumps(cur, indent=2), encoding="utf-8")
    except Exception as e:
        log(f"[{_ts()}] [WARN] reports_registry.json update failed: {e}")

    return {"run_id": run_id, "total": total, "passed": passed, "failed": failed, "skipped": skipped,
            "duration": duration, "status": status, "pass_rate": rate, "report_url": report_url,
            "report_path": str(report_path), "folder": f"{client_folder}/{now_str}",
            "platform_label": platform_label, "device_label": device_label, "executed_tests": tests,
            "test_data": test_data_used}
