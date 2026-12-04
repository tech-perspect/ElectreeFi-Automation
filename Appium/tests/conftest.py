import json
import os
import re
import sys
import time
from pathlib import Path

import pytest

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.driver_factory import DriverFactory
from utils.api_logger import ApiTelemetryCollector
from config import config


# ------------------------------------------------------------------------------
# CLI options (used by the Device Agent; all optional for local runs)
# ------------------------------------------------------------------------------
def pytest_addoption(parser):
    g = parser.getgroup("electreefi")
    g.addoption("--platform", default=os.getenv("PLATFORM", "android"), choices=["android", "ios"],
                help="Target mobile platform for this run")
    g.addoption("--results-json", default=os.getenv("RESULTS_JSON", ""),
                help="Write per-test results (nodeid, outcome, duration, message, screenshot) to this file")
    g.addoption("--artifacts-dir", default=os.getenv("ARTIFACTS_DIR", str(BASE_DIR / "reports" / "screenshots")),
                help="Folder for per-test PASS/FAIL screenshots")


def _slug(nodeid):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", nodeid)[-150:]


# ------------------------------------------------------------------------------
# Self-healing driver proxy: if the Appium session dies (app crash, UiAutomator2
# restart, Wi-Fi blip) the next test gets a fresh session instead of the remaining
# overnight tests all failing.
# ------------------------------------------------------------------------------
class ResilientDriver:
    def __init__(self, platform):
        self._platform = platform
        self._driver = None

    @property
    def raw(self):
        if self._driver is None:
            self._driver = DriverFactory.create_driver(platform=self._platform)
        return self._driver

    def is_alive(self):
        if self._driver is None:
            return False
        try:
            self._driver.get_window_size()
            return True
        except Exception:
            return False

    def recover(self):
        try:
            if self._driver is not None:
                self._driver.quit()
        except Exception:
            pass
        self._driver = None
        for attempt in range(3):
            try:
                return self.raw
            except Exception as e:
                print(f"\n[Driver Recovery] attempt {attempt + 1} failed: {e}")
                time.sleep(10)
        raise RuntimeError("Could not re-create Appium session after 3 attempts")

    def quit(self):
        if self._driver is not None:
            try:
                self._driver.quit()
            finally:
                self._driver = None

    def __getattr__(self, item):
        return getattr(self.raw, item)


_DRIVERS = {}


def _driver_holder(platform):
    if platform not in _DRIVERS:
        _DRIVERS[platform] = ResilientDriver(platform)
    return _DRIVERS[platform]


@pytest.fixture(scope="session")
def android_driver():
    """Android driver shared by the whole run (self-healing)."""
    holder = _driver_holder("android")
    holder.raw
    yield holder
    holder.quit()


@pytest.fixture(scope="session")
def ios_driver():
    """iOS driver shared by the whole run (self-healing)."""
    holder = _driver_holder("ios")
    holder.raw
    yield holder
    holder.quit()


@pytest.fixture(autouse=True)
def ensure_app_foreground(request):
    """Recovers a dead session, then makes sure the app is in the foreground and
    dismisses the 'May be later' modal (Android)."""
    platform = request.config.getoption("--platform")
    fixture_name = "ios_driver" if platform == "ios" else "android_driver"
    if fixture_name not in request.fixturenames:
        return
    holder = request.getfixturevalue(fixture_name)
    if not holder.is_alive():
        print(f"\n[Driver Recovery] Appium session lost before {request.node.name}; re-creating")
        holder.recover()
    if platform != "android":
        return
    try:
        try:
            holder.unlock()
        except Exception:
            pass
        holder.activate_app(config.ANDROID_APP_PACKAGE)
        from appium.webdriver.common.appiumby import AppiumBy
        btns = holder.find_elements(AppiumBy.XPATH, "//*[contains(@resource-id, 'may_be_later_btn') or @text='May be later']")
        if btns and btns[0].is_displayed():
            try:
                btns[0].click()
            except Exception:
                pass
    except Exception:
        pass


from utils.screenshot_annotator import annotate_failure_screenshot


@pytest.fixture(autouse=True)
def capture_api_telemetry(request):
    """
    Android API & network telemetry (logcat) per test plus annotated failure screenshots.
    Skipped on iOS (logcat is Android only).
    """
    if request.config.getoption("--platform") != "android":
        yield
        return
    test_name = request.node.name
    device_id = os.getenv("ANDROID_UDID") or config.ANDROID_UDID
    collector = (ApiTelemetryCollector(test_name=test_name, base_dir=BASE_DIR, adb_device=device_id) if device_id
                 else ApiTelemetryCollector(test_name=test_name, base_dir=BASE_DIR))

    collector.start_capture()
    yield

    rep = getattr(request.node, "rep_call", None)
    status = "PASSED" if (rep and rep.passed) else "FAILED"
    error_msg = ""
    if rep and rep.failed:
        error_msg = str(rep.longreprtext or rep.longrepr or "")
        try:
            holder = _DRIVERS.get("android")
            if holder and holder.is_alive():
                annotated_shot = annotate_failure_screenshot(holder.raw, test_name, error_msg)
                if annotated_shot:
                    print(f"\n[Visual Defect Annotator] Marked defect screenshot in: {annotated_shot.name}")
        except Exception as e:
            print(f"\n[Annotator Warning] Failed to annotate failure screenshot: {e}")

    summary_path = collector.stop_capture(test_status=status, error_message=error_msg)
    print(f"\n[API Telemetry] Correlated logs saved to: {summary_path}")


# ------------------------------------------------------------------------------
# PASS + FAIL screenshot per test, and results.json for the Device Agent
# ------------------------------------------------------------------------------
_RESULTS = {}


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

    # Screenshot after the test body (pass or fail), or after a setup failure
    if (rep.when == "call") or (rep.when == "setup" and rep.failed):
        platform = item.config.getoption("--platform")
        holder = _DRIVERS.get(platform)
        shot_name = ""
        if holder is not None and holder._driver is not None:
            try:
                out_dir = Path(item.config.getoption("--artifacts-dir"))
                out_dir.mkdir(parents=True, exist_ok=True)
                shot_name = f"{_slug(item.nodeid)}__{'PASS' if rep.passed else 'FAIL'}.png"
                holder._driver.get_screenshot_as_file(str(out_dir / shot_name))
            except Exception as e:
                print(f"\n[Screenshot] capture failed for {item.nodeid}: {e}")
                shot_name = ""
        rep.user_properties.append(("screenshot", shot_name))  # report keeps its own copy of the list


_LIVE = {"config": None}


def pytest_configure(config):
    _LIVE["config"] = config


def _live_line(text):
    """One flushed line per event, so the Cockpit can show which test is running right now."""
    cfg = _LIVE["config"]
    tr = cfg.pluginmanager.get_plugin("terminalreporter") if cfg else None
    if tr:
        tr.ensure_newline()
        tr.write_line(text)
        try:
            tr._tw.flush()
        except Exception:
            pass
    else:
        print(text, flush=True)


def pytest_runtest_logstart(nodeid, location):
    _live_line(f"[RUNNING] {nodeid}")


def _emit_result(report):
    if report.outcome == "rerun":
        _live_line(f"[RESULT] RERUN {report.nodeid}")
    elif report.when == "call" or (report.when == "setup" and not report.passed):
        state = ("FAILED" if report.when == "call" else "ERROR") if report.failed else \
                "SKIPPED" if report.skipped else "PASSED"
        _live_line(f"[RESULT] {state} {report.nodeid} {float(report.duration or 0):.1f}s")


def pytest_runtest_logreport(report):
    _emit_result(report)
    entry = _RESULTS.setdefault(report.nodeid, {"nodeid": report.nodeid, "outcome": "passed",
                                                "duration": 0.0, "message": "", "screenshot": ""})
    entry["duration"] = round(entry["duration"] + float(report.duration or 0), 2)
    for k, v in getattr(report, "user_properties", []) or []:
        if k == "screenshot" and v:
            entry["screenshot"] = v
        elif k == "observation" and v:
            entry["observation"] = str(v)[:500]
    if report.outcome == "rerun":
        return
    if report.failed:
        entry["outcome"] = "failed" if report.when == "call" else "error"
        entry["message"] = (report.longreprtext or "")[-4000:]
    elif report.skipped and entry["outcome"] == "passed":
        entry["outcome"] = "skipped"
        entry["message"] = str(report.longrepr[-1] if isinstance(report.longrepr, tuple) else report.longrepr or "")[:1000]
    elif report.passed and report.when == "call":
        entry["outcome"] = "passed"
        entry["message"] = ""


_RESULTS_PATH = {"path": ""}


def pytest_sessionstart(session):
    _RESULTS_PATH["path"] = session.config.getoption("--results-json") or ""


def pytest_runtest_logfinish(nodeid, location):
    """Write results.json after every test, so a crash or a killed session (e.g. a per-test timeout,
    which ends the whole pytest process) still hands the Device Agent every result finished so far."""
    path = _RESULTS_PATH["path"]
    if not path:
        return
    try:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        tmp = Path(str(path) + ".tmp")
        tmp.write_text(json.dumps({"exitstatus": None, "partial": True, "tests": list(_RESULTS.values())}, indent=1),
                       encoding="utf-8")
        os.replace(tmp, path)
    except Exception as e:
        print(f"[results-json] incremental write failed: {e}")


def pytest_sessionfinish(session, exitstatus):
    path = session.config.getoption("--results-json")
    if not path:
        return
    try:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(json.dumps({"exitstatus": int(exitstatus), "tests": list(_RESULTS.values())}, indent=1),
                              encoding="utf-8")
    except Exception as e:
        print(f"[results-json] write failed: {e}")
