import pytest
import os
import sys
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.driver_factory import DriverFactory
from utils.api_logger import ApiTelemetryCollector
from config import config

@pytest.fixture(scope="session")
def android_driver():
    """Initializes Android driver once for the entire test run."""
    driver = DriverFactory.create_driver(platform="android")
    yield driver
    if driver:
        try:
            driver.quit()
        except Exception:
            pass

@pytest.fixture(scope="session")
def ios_driver():
    """Initializes iOS driver once for the entire test run."""
    driver = DriverFactory.create_driver(platform="ios")
    yield driver
    if driver:
        try:
            driver.quit()
        except Exception:
            pass

@pytest.fixture(autouse=True)
def ensure_app_foreground(android_driver):
    """Ensures app is active in foreground, wakes screen, and dismisses any modal blocking the UI."""
    try:
        try:
            android_driver.unlock()
        except Exception:
            pass
        android_driver.activate_app(config.ANDROID_APP_PACKAGE)
        from appium.webdriver.common.appiumby import AppiumBy
        btns = android_driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("May be later")')
        if not btns:
            btns = android_driver.find_elements(AppiumBy.ID, "com.incharz.servotech:id/may_be_later_btn")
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
    Automated API & Network Telemetry Lifecycle Hook:
    - Clears Logcat buffer before test
    - Captures, parses, and persists API/System logs after test
    - Automatically captures & annotates failure screenshots with red markup on failure
    - Correlates telemetry artifacts with test name and execution ID
    """
    test_name = request.node.name
    device_id = config.ANDROID_UDID or "a84e385b"
    collector = ApiTelemetryCollector(test_name=test_name, base_dir=BASE_DIR, adb_device=device_id)

    collector.start_capture()
    yield
    
    # Determine execution outcome
    rep = getattr(request.node, "rep_call", None)
    status = "PASSED" if (rep and rep.passed) else "FAILED"
    error_msg = ""
    if rep and rep.failed:
        error_msg = str(rep.longreprtext or rep.longrepr or "")
        try:
            driver = request.getfixturevalue("android_driver")
            if driver:
                annotated_shot = annotate_failure_screenshot(driver, test_name, error_msg)
                if annotated_shot:
                    print(f"\n[Visual Defect Annotator] Marked defect screenshot in: {annotated_shot.name}")
        except Exception as e:
            print(f"\n[Annotator Warning] Failed to annotate failure screenshot: {e}")

    summary_path = collector.stop_capture(test_status=status, error_message=error_msg)
    print(f"\n[API Telemetry] Correlated logs saved to: {summary_path}")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture test result status for telemetry reporting."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
