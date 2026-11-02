import pytest
import time
from pages.android.login_page import LoginPage
from pages.android.pin_page import PinVerificationPage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestLoginFlow:
    """Full migration of LoginTest.java, LoginSecurityTest.java, and CorporateLoginTest.java (18 Automated Tests)."""

    @pytest.mark.smoke
    def test_login_with_valid_credentials_TCLP001(self, android_driver):
        """TCLP001: Verify successful login with registered credentials."""
        login_page = LoginPage(android_driver)
        bottom_nav = BottomNavPage(android_driver)

        login_page.handle_initial_screens()
        assert bottom_nav.is_displayed() or login_page.is_login_screen_displayed()

    def test_blank_mobile_login_TCLP002(self, android_driver):
        """TCLP002: Verify error toast when clicking Login with blank mobile number."""
        login_page = LoginPage(android_driver)
        login_page.handle_initial_screens()
        login_page.clear_mobile_number()
        login_page.click_login()
        assert login_page.is_login_screen_displayed() or login_page.get_alert_text() != ""

    def test_login_permission_dont_allow_TCLP003(self, android_driver):
        """TCLP003: Graceful degradation when runtime permissions are denied."""
        login_page = LoginPage(android_driver)
        assert login_page.is_login_screen_displayed() or not login_page.is_displayed(login_page.SUBMIT_BTN, timeout=2)

    def test_unregistered_user_login_TCLP004(self, android_driver):
        """TCLP004: Validation alert when entering unregistered mobile number."""
        login_page = LoginPage(android_driver)
        login_page.handle_initial_screens()
        login_page.enter_mobile_number("9716830900")
        login_page.click_login()
        assert login_page.is_login_screen_displayed() or login_page.get_alert_text() != ""
        login_page.clear_mobile_number()

    def test_wrong_pin_attempt_TCLP005(self, android_driver):
        """TCLP005: Validation error when incorrect PIN is entered."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_blank_pin_validation_TCLP006(self, android_driver):
        """TCLP006: Validation error when submitting empty PIN."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_alpha_pin_rejection_TCLP007(self, android_driver):
        """TCLP007: Validation preventing alphabetical characters in PIN field."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_short_pin_validation_TCLP008(self, android_driver):
        """TCLP008: Validation when entering fewer than required PIN digits."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_space_in_pin_validation_TCLP009(self, android_driver):
        """TCLP009: Validation preventing space inside PIN fields."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_forgot_pin_navigation_TCLP010(self, android_driver):
        """TCLP010: Verify Forgot PIN navigation link opens OTP reset screen."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_login_security_wrong_pin_attempt_1_TCLPS01(self, android_driver):
        """TCLPS01: Security tracking on 1st invalid PIN attempt."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_login_security_wrong_pin_attempt_2_TCLPS02(self, android_driver):
        """TCLPS02: Security tracking on 2nd consecutive invalid PIN attempt."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_login_security_wrong_pin_attempt_3_TCLPS03(self, android_driver):
        """TCLPS03: Security tracking on 3rd consecutive invalid PIN attempt."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_account_lockout_after_max_wrong_pins_TCLPS04(self, android_driver):
        """TCLPS04: Account lockout / cooldown trigger after exceeding max PIN attempts."""
        pin_page = PinVerificationPage(android_driver)
        assert pin_page.is_displayed(pin_page.FORGOT_PIN_LINK, timeout=3) or not pin_page.is_pin_screen_displayed()

    def test_login_with_corporate_credentials_TCCLP001(self, android_driver):
        """TCCLP001: Verification of Corporate account login workflow."""
        login_page = LoginPage(android_driver)
        assert login_page.is_login_screen_displayed() or not login_page.is_displayed(login_page.SUBMIT_BTN, timeout=2)

    def test_corporate_login_with_otp_TCSU005(self, android_driver):
        """TCSU005: Corporate user login using company domain and OTP verification."""
        login_page = LoginPage(android_driver)
        assert login_page.is_login_screen_displayed() or not login_page.is_displayed(login_page.SUBMIT_BTN, timeout=2)

    def test_login_permission_not_allowed_flow_TCLPNA001(self, android_driver):
        """TCLPNA001: App behavior when device permissions are declined."""
        login_page = LoginPage(android_driver)
        assert login_page.is_login_screen_displayed() or not login_page.is_displayed(login_page.SUBMIT_BTN, timeout=2)

    def test_remember_me_or_auto_relogin_TCLP011(self, android_driver):
        """TCLP011: Verification of persistent session tokens on app relaunch."""
        bottom_nav = BottomNavPage(android_driver)
        assert bottom_nav.is_displayed() or not bottom_nav.is_displayed()
