"""
Charge_IN Android device checks (hand-written, verified against the real app screens).

Wraps the implemented checks of utils/chargein_phase3_runner.py (adb + uiautomator, no Appium
session needed) as pytest tests so the Device Agent / Cockpit can run them on a physical phone.
Only check ids that are really implemented in check() are collected.

    pytest tests/android/device_checks --platform android
"""
import os
import re
import time
from pathlib import Path

import pytest

from utils import chargein_phase3_runner as p3

try:
    from utils.chargein_android_catalog import CHARGEIN_ANDROID_TESTS as _CATALOG
except Exception:  # pragma: no cover
    _CATALOG = []

pytestmark = [pytest.mark.android, pytest.mark.smoke]

_SRC = Path(p3.__file__).read_text(encoding="utf-8")
SKIPPED = {**getattr(p3, "NOT_APPLICABLE", {}), **getattr(p3, "SKIPPED_CHECKS", {})}   # reported as SKIPPED, no phone
try:
    from utils.chargein_support_checks import SUPPORT_CHECKS     # Contact Us, FAQ's, Complaint, Support Ticket
except Exception:  # pragma: no cover
    SUPPORT_CHECKS = set()
try:
    from utils.chargein_home_cases import HOME_PENDING           # Homepage cases: written, not automated yet
except Exception:  # pragma: no cover
    HOME_PENDING = {}
SKIPPED.update(HOME_PENDING)
IMPLEMENTED = sorted(set(re.findall(r"""tid\s*==\s*["']([A-Za-z0-9_-]+)["']""", _SRC))
                     | set(getattr(p3, "AUTH_CHECKS", ())) | set(SUPPORT_CHECKS) | set(SKIPPED))
_BY_ID = {t.get("id"): t for t in _CATALOG}


try:
    from utils.chargein_qa_specs import QA_SPECS
except Exception:  # pragma: no cover
    QA_SPECS = {}
try:
    from utils.chargein_critical import CRITICAL_CHECKS      # run with: pytest -m critical
except Exception:  # pragma: no cover
    CRITICAL_CHECKS = frozenset()


def _param(tid):
    meta = dict(_BY_ID.get(tid, {}))
    if tid in QA_SPECS:
        meta["qa"] = QA_SPECS[tid]
    marks = [pytest.mark.title((meta.get("qa") or {}).get("title") or meta.get("name") or tid),
             pytest.mark.module_name(meta.get("module") or "Device Checks")]
    if meta.get("qa"):                    # report-ready 9-field spec (synced to test_cases.qa_spec)
        marks.append(pytest.mark.qa(meta["qa"]))
    if tid in CRITICAL_CHECKS:
        marks.append(pytest.mark.critical)
    return pytest.param(tid, id=tid, marks=marks)


@pytest.fixture(scope="session")
def device(request):
    if request.config.getoption("--platform") != "android":
        pytest.skip("Android device checks need --platform android")
    serial = os.getenv("ANDROID_UDID") or p3.pick_device(print)
    if not serial:
        pytest.fail("No Android device connected (ANDROID_UDID not set and adb shows no device).")
    dev = p3.Device(serial, print)
    if not p3.ensure_logged_in(dev, print, timeout=90):
        pytest.fail("Could not reach the Charge_IN home screen (login/PIN). Check CIA_USER_MOBILE / CIA_USER_PIN.")
    yield dev
    # Sign Up checks delete and re-register the login number: make sure it exists again with its PIN
    try:
        p3.restore_login_account(dev)
    except Exception as e:
        print(f"Restore of the login account failed: {e}")
    # Login / Sign Up checks log the app out: leave the phone logged in for the next run and for people
    try:
        p3.ensure_logged_in(dev, print, timeout=90)
    except Exception:
        pass


# Some checks walk a whole screen (e.g. FAQ-010 reads all 31 FAQ answers), which can pass the agent's default
# 300 s per-test limit; a timeout ends the whole pytest process, so allow 15 minutes per device check.
@pytest.mark.timeout(900)
@pytest.mark.parametrize("tid", [_param(t) for t in IMPLEMENTED])
def test_chargein_device_check(tid, request):
    """Charge_IN Android device check (real app, adb-driven)."""
    out_dir = Path(request.config.getoption("--artifacts-dir"))
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^A-Za-z0-9_.-]+", "_", request.node.nodeid)[-150:]
    started = time.time()
    if tid in SKIPPED:                                     # no phone action, no screenshot
        reason = SKIPPED[tid]
        request.node.user_properties.append(("observation", reason))
        pytest.skip(reason)
    device = request.getfixturevalue("device")             # phone login only for real checks
    status, result = "FAILED", ""
    device.evidence = None
    try:
        status, result = p3.check(tid, device)
    finally:
        name = f"{slug}__{'PASS' if status == 'PASSED' else 'FAIL'}.png"
        # Prefer the screenshot the check took at its proof moment; otherwise capture the screen now
        saved = False
        if getattr(device, "evidence", None):
            try:
                (out_dir / name).write_bytes(device.evidence)
                saved = True
            except Exception:
                saved = False
        if saved or device.screenshot(out_dir / name):
            request.node.user_properties.append(("screenshot", name))
        if result:
            request.node.user_properties.append(("observation", result))
    print(f"{tid} {status} in {time.time() - started:.1f}s: {result}")
    if status == "BLOCKED":
        pytest.skip(f"BLOCKED: {result}")
    if status != "PASSED":
        pytest.fail(result or "Check failed", pytrace=False)
