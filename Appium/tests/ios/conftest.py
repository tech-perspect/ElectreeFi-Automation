"""Shared pytest fixtures and runner helper for Charge_IN iOS tests."""
import os
import re
from pathlib import Path

import pytest

from config import config
from utils import ios_device
from utils.ef_ios import IOSApp, StepFailed, Blocked
from utils.wda_client import WDASession

BUNDLE_ID = os.getenv("IOS_BUNDLE_ID", config.IOS_BUNDLE_ID)


def ctx_from_env():
    """Return test-user credentials and search queries from Cockpit env vars."""
    return {
        "mobile": os.getenv("CIA_USER_MOBILE") or os.getenv("EF_USER_MOBILE", ""),
        "pin": os.getenv("CIA_USER_PIN") or os.getenv("EF_USER_PIN", ""),
        "map_query": "Noida",
        "station_query": "MP",
    }


def make_param(tid, module_name, title):
    """Build a parametrized pytest case with Cockpit catalog metadata."""
    marks = [
        pytest.mark.module_name(module_name),
        pytest.mark.title(title),
    ]
    return pytest.param(tid, id=tid, marks=marks)


@pytest.fixture(scope="session")
def wda_session(request):
    """Shared WebDriverAgent session across all iOS suites in a run."""
    if request.config.getoption("--platform") != "ios":
        pytest.skip("iOS tests need --platform ios")
    if not ios_device.ensure_wda():
        pytest.fail("WebDriverAgent is not reachable on the iPhone (install the signed WDA and run 'Prepare iOS').")
    session = WDASession(BUNDLE_ID)
    yield session
    try:
        session.close()
    except Exception:
        pass


def _ensure_wda_alive(wda_session):
    """Verify WDA session is reachable and recreate it cleanly if WDA dropped."""
    if ios_device.wda_status():
        try:
            r = wda_session._req("GET", "/window/size", timeout=5)
            if isinstance(r, dict) and r.get("width"):
                return
        except Exception:
            pass
    if not ios_device.ensure_wda():
        raise Blocked(
            ios_device.last_error
            or "WebDriverAgent disconnected (iPhone unplugged or locked)."
        )
    fresh = WDASession(BUNDLE_ID)
    wda_session.sid = fresh.sid
    wda_session.url = fresh.url


def execute_ios_handler(tid, handlers, wda_session, request, recover_home=True):
    """Run one iOS handler, capture a PASS/FAIL screenshot, and recover to Home."""
    out_dir = Path(request.config.getoption("--artifacts-dir"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shot = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.nodeid)[-150:]
    app = IOSApp(wda_session, BUNDLE_ID, emit=print)
    app._evidence_path = out_dir / f"{shot}__PASS.png"
    app._evidence_captured = False
    passed = False
    try:
        _ensure_wda_alive(wda_session)
        app.handle_alerts()
        print(handlers[tid](app, ctx_from_env()))
        passed = True
    except Blocked as e:
        pytest.skip(f"BLOCKED: {e}")
    except StepFailed as e:
        pytest.fail(str(e), pytrace=False)
    finally:
        try:
            name = f"{shot}__{'PASS' if passed else 'FAIL'}.png"
            final_path = out_dir / name
            if not (passed and app._evidence_captured and final_path.exists()):
                wda_session.screenshot(final_path)
            request.node.user_properties.append(("screenshot", name))
        except Exception:
            pass
        if recover_home:
            try:
                if not app.on_home(0.5):
                    app.go_home()
            except Exception:
                pass
