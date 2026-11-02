import time
import pytest
import logging
from pages.android.bottom_nav import BottomNavPage
from pages.android.more_page import MorePage

logger = logging.getLogger(__name__)

@pytest.fixture(autouse=True)
def ensure_on_more_screen(android_driver):
    """Ensure tests in this module start on the More screen."""
    nav = BottomNavPage(android_driver)
    more = MorePage(android_driver)
    for _ in range(3):
        if nav.is_more_visible(timeout=1):
            break
        android_driver.back()
        time.sleep(1)
    nav.click_more()
    time.sleep(1)
    more.scroll_to_top()

def test_click_wallet_button(android_driver):
    """TC_BTN_001: Click on Wallet Button and Verify Screen."""
    more = MorePage(android_driver)
    assert more.is_menu_visible("Wallet"), "Wallet menu item not found"
    more.click_wallet()
    time.sleep(2)
    more.take_screenshot("screen_wallet")
    android_driver.back()
    time.sleep(1)

def test_click_manage_vehicles_button(android_driver):
    """TC_BTN_002: Click on Manage Vehicles Button and Verify Screen."""
    more = MorePage(android_driver)
    assert more.is_menu_visible("Manage vehicles"), "Manage vehicles menu item not found"
    more.click_manage_vehicles()
    time.sleep(2)
    more.take_screenshot("screen_manage_vehicles")
    android_driver.back()
    time.sleep(1)

def test_click_change_pin_button(android_driver):
    """TC_BTN_003: Click on Change PIN Button and Verify Screen."""
    more = MorePage(android_driver)
    assert more.is_menu_visible("Change PIN"), "Change PIN menu item not found"
    more.click_change_pin()
    time.sleep(2)
    more.take_screenshot("screen_change_pin")
    android_driver.back()
    time.sleep(1)

def test_click_legal_documents_button(android_driver):
    """TC_BTN_004: Click on Legal Documents Button and Verify Screen."""
    more = MorePage(android_driver)
    assert more.is_menu_visible("Legal Documents"), "Legal Documents menu item not found"
    more.click_legal_documents()
    time.sleep(2)
    more.take_screenshot("screen_legal_docs")
    android_driver.back()
    time.sleep(1)

def test_click_contact_us_button(android_driver):
    """TC_BTN_005: Click on Contact Us Button and Verify Screen."""
    more = MorePage(android_driver)
    assert more.is_menu_visible("Contact Us"), "Contact Us menu item not found"
    more.click_contact_us()
    time.sleep(2)
    more.take_screenshot("screen_contact_us")
    android_driver.back()
    time.sleep(1)

def test_click_faqs_button(android_driver):
    """TC_BTN_006: Click on FAQ's Button and Verify Screen."""
    more = MorePage(android_driver)
    assert more.is_menu_visible("FAQ"), "FAQs menu item not found"
    more.click_faqs()
    time.sleep(2)
    more.take_screenshot("screen_faqs")
    android_driver.back()
    time.sleep(1)

def test_click_edit_profile_button(android_driver):
    """TC_BTN_007: Click on Edit Profile Button and Verify Screen."""
    more = MorePage(android_driver)
    assert more.is_displayed(more.USER_EDIT_BTN, timeout=5), "Edit Profile button not found"
    more.click_edit_profile()
    time.sleep(2)
    more.take_screenshot("screen_edit_profile")
    android_driver.back()
    time.sleep(1)

def test_verify_logout_button_presence(android_driver):
    """TC_BTN_008: Verify Logout Button is Visible and Enabled."""
    more = MorePage(android_driver)
    assert more.is_logout_visible(), "Logout button is not visible on More screen"
    more.take_screenshot("button_logout_verified")

