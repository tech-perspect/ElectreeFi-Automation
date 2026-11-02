import pytest
import time
from pages.android.login_page import LoginPage
from pages.android.signup_page import SignUpPage

class TestUserRegistration:
    """Converted from Legacy Java SignUpTest.java (TCSU001 - TCSU036)."""

    def _ensure_on_signup_screen(self, android_driver):
        """Helper to navigate to Sign Up screen."""
        signup_page = SignUpPage(android_driver)
        if signup_page.is_signup_screen_displayed():
            return signup_page

        login_page = LoginPage(android_driver)
        login_page.handle_initial_screens()
        login_page.click_signup()
        time.sleep(1)
        return signup_page

    @pytest.mark.smoke
    @pytest.mark.regression
    def test_navigate_to_signup_screen_TCSU029(self, android_driver):
        """TCSU029: Verify navigation to User Registration screen from Login page."""
        signup_page = self._ensure_on_signup_screen(android_driver)
        assert signup_page.is_signup_screen_displayed(), "Failed to open Sign Up screen"

    @pytest.mark.regression
    def test_signup_blank_number_validation_TCSU09(self, android_driver):
        """TCSU09: Verify validation error when clicking Continue with blank mobile number."""
        signup_page = self._ensure_on_signup_screen(android_driver)
        signup_page.enter_full_name("QA Test User")
        signup_page.click_continue()
        time.sleep(1)

        # Should remain on registration screen or show alert dialog
        assert signup_page.is_signup_screen_displayed(), "App navigated away on blank mobile number"

    @pytest.mark.regression
    def test_signup_short_number_validation_TCSU07(self, android_driver):
        """TCSU07: Verify validation error when entering short mobile number (< 10 digits)."""
        signup_page = self._ensure_on_signup_screen(android_driver)
        signup_page.enter_full_name("QA Test User")
        signup_page.enter_mobile_number("98765")
        signup_page.click_continue()
        time.sleep(1)

        assert signup_page.is_signup_screen_displayed(), "App accepted short mobile number"

    @pytest.mark.regression
    def test_signup_blank_name_validation_TCSU14(self, android_driver):
        """TCSU14: Verify validation when submitting form with empty Name field."""
        signup_page = self._ensure_on_signup_screen(android_driver)
        signup_page.enter_mobile_number("9876543210")
        signup_page.click_continue()
        time.sleep(1)

        assert signup_page.is_signup_screen_displayed(), "App accepted blank name"

    @pytest.mark.regression
    def test_signup_corporate_account_type_toggle_TCSU34(self, android_driver):
        """TCSU34: Verify toggling Corporate registration radio option."""
        signup_page = self._ensure_on_signup_screen(android_driver)
        signup_page.select_account_type("corporate")
        time.sleep(1)

        # Switch back to self
        signup_page.select_account_type("self")
        time.sleep(1)
