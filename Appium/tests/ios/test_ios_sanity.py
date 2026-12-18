"""
iOS Basic Sanity (Charge_IN) as pytest tests, for the Device Agent / Cockpit.

Wraps the 18 read-only checks in utils/ios_sanity_tests.py, which talk to
WebDriverAgent directly (started on the phone by go-ios; no Mac / Xcode needed).
Run with:  pytest tests/ios --platform ios
"""
import os
import re
from pathlib import Path

import pytest

from config import config
from utils import ios_device
from utils.ef_ios import IOSApp, StepFailed, Blocked
from utils.ios_sanity_tests import HANDLERS
from utils.wda_client import WDASession

pytestmark = [pytest.mark.ios, pytest.mark.sanity]

BUNDLE_ID = os.getenv("IOS_BUNDLE_ID", config.IOS_BUNDLE_ID)


@pytest.fixture(scope="module")
def wda_session(request):
    if request.config.getoption("--platform") != "ios":
        pytest.skip("iOS tests need --platform ios")
    if not ios_device.ensure_wda():
        pytest.fail("WebDriverAgent is not reachable on the iPhone (install the signed WDA and run 'Prepare iOS').")
    s = WDASession(BUNDLE_ID)
    yield s
    try:
        s.close()
    except Exception:
        pass


def _ctx():
    return {"mobile": os.getenv("CIA_USER_MOBILE") or os.getenv("EF_USER_MOBILE", ""),
            "pin": os.getenv("CIA_USER_PIN") or os.getenv("EF_USER_PIN", ""),
            "map_query": "Noida", "station_query": "MP"}


@pytest.mark.parametrize("tid", sorted(HANDLERS))
def test_ios_sanity(tid, wda_session, request):
    """Each IOS-NN read-only sanity check (docstring of the handler = scenario)."""
    out_dir = Path(request.config.getoption("--artifacts-dir"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shot = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.nodeid)[-150:]
    app = IOSApp(wda_session, BUNDLE_ID, emit=print)
    passed = False
    try:
        app.handle_alerts()
        print(HANDLERS[tid](app, _ctx()))
        passed = True
    except Blocked as e:
        pytest.skip(f"BLOCKED: {e}")
    except StepFailed as e:
        pytest.fail(str(e), pytrace=False)
    finally:
        try:
            name = f"{shot}__{'PASS' if passed else 'FAIL'}.png"
            wda_session.screenshot(out_dir / name)
            request.node.user_properties.append(("screenshot", name))
        except Exception:
            pass
        try:
            if not app.on_home(0.5):
                app.go_home()
        except Exception:
            pass
