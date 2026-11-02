import time
import pytest
import logging
from pages.android.sample_page import AndroidSamplePage
from config import config

logger = logging.getLogger(__name__)

def test_android_app_launch(android_driver):
    """
    Smoke test to verify:
    1. Appium connects to the Android device / emulator.
    2. Session is successfully created.
    3. The application is in foreground.
    4. A screenshot is captured.
    """
    assert android_driver.session_id is not None, "Driver session failed to start"
    
    # Ensure app is active
    if android_driver.current_package != config.ANDROID_APP_PACKAGE:
        android_driver.activate_app(config.ANDROID_APP_PACKAGE)
        time.sleep(2)

    logger.info(f"Connected successfully! Current package: {android_driver.current_package}")
    logger.info(f"Current activity: {android_driver.current_activity}")

    assert config.ANDROID_APP_PACKAGE in android_driver.current_package, (
        f"Expected package {config.ANDROID_APP_PACKAGE}, but got {android_driver.current_package}"
    )

    sample_page = AndroidSamplePage(android_driver)
    screenshot_path = sample_page.take_screenshot("launch_verification")
    logger.info(f"Launch screenshot saved at: {screenshot_path}")
