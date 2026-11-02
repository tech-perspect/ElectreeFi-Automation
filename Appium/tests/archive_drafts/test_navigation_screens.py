import time
import pytest
import logging
from pages.android.bottom_nav import BottomNavPage

logger = logging.getLogger(__name__)

def test_navigate_to_home_screen(android_driver):
    """TC_NAV_001: Click and Navigate to Home Screen."""
    nav = BottomNavPage(android_driver)
    nav.click_home()
    time.sleep(2)
    nav.dismiss_wallet_popup_if_present()
    shot = nav.take_screenshot("screen_home")
    logger.info(f"Navigated to Home screen. Screenshot: {shot}")
    assert nav.is_home_visible(), "Home screen not displayed properly"


def test_navigate_to_history_screen(android_driver):
    """TC_NAV_002: Click and Navigate to History / Transactions Screen."""
    nav = BottomNavPage(android_driver)
    nav.click_history()
    time.sleep(2)
    shot = nav.take_screenshot("screen_history")
    logger.info(f"Navigated to History screen. Screenshot: {shot}")
    assert nav.is_history_visible(), "History screen not displayed properly"

def test_navigate_to_scan_qr_screen(android_driver):
    """TC_NAV_003: Click and Navigate to Scan QR Screen (and back)."""
    nav = BottomNavPage(android_driver)
    nav.click_scan_qr()
    time.sleep(2)
    shot = nav.take_screenshot("screen_scan_qr")
    logger.info(f"Navigated to Scan QR screen. Screenshot: {shot}")
    
    # Return to previous or home screen
    android_driver.back()
    time.sleep(1)

def test_navigate_to_more_screen(android_driver):
    """TC_NAV_004: Click and Navigate to More / Settings Screen."""
    nav = BottomNavPage(android_driver)
    nav.click_more()
    time.sleep(2)
    shot = nav.take_screenshot("screen_more")
    logger.info(f"Navigated to More screen. Screenshot: {shot}")
    assert nav.is_more_visible(), "More screen not displayed properly"
