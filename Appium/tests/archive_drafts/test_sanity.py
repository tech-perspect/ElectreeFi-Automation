import time
import pytest
import logging
from pages.android.bottom_nav import BottomNavPage
from pages.android.more_page import MorePage

logger = logging.getLogger(__name__)

def test_sanity_app_launch(android_driver):
    """TC_SANITY_001: Verify App Launches and Creates Active Session."""
    assert android_driver.session_id is not None, "Driver session is None"
    current_pkg = android_driver.current_package
    logger.info(f"Active App Package: {current_pkg}")
    assert "incharz" in current_pkg or "electreefi" in current_pkg, f"Unexpected package: {current_pkg}"

def test_sanity_bottom_navigation_present(android_driver):
    """TC_SANITY_002: Verify Bottom Navigation Bar and All 4 Tabs are Present."""
    nav = BottomNavPage(android_driver)
    nav.dismiss_wallet_popup_if_present()
    assert nav.is_home_visible(), "Home tab is not visible"
    assert nav.is_history_visible(), "History tab is not visible"
    assert nav.is_scan_qr_visible(), "Scan QR tab is not visible"
    assert nav.is_more_visible(), "More tab is not visible"
    nav.take_screenshot("sanity_bottom_nav_verified")

def test_sanity_user_profile_info(android_driver):
    """TC_SANITY_003: Verify Logged-in User Profile Information on More Screen."""
    nav = BottomNavPage(android_driver)
    nav.click_more()
    time.sleep(2)

    more = MorePage(android_driver)
    user_name = more.get_user_name()
    user_mobile = more.get_user_mobile()

    logger.info(f"Detected User Name: {user_name}, Mobile: {user_mobile}")
    assert len(user_name) > 0, "User name is empty on More screen"
    assert len(user_mobile) >= 10, f"Invalid mobile number displayed: {user_mobile}"
    more.take_screenshot("sanity_user_profile_verified")

def test_sanity_app_version(android_driver):
    """TC_SANITY_004: Verify App Version is Displayed."""
    nav = BottomNavPage(android_driver)
    nav.click_more()
    time.sleep(2)

    more = MorePage(android_driver)
    version = more.get_app_version()
    logger.info(f"Detected App Version: {version}")
    assert "version" in version.lower() or "1.5" in version, f"App version not found: {version}"

