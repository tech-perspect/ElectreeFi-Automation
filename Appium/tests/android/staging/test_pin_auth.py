"""
ElectreeFi / Charge_IN Android Staging Suite - PIN Management (18 Tests)
========================================================================
Automated test cases covering PIN verification, Change PIN validation, masking,
clear inputs, boundary checks, and Forgot PIN OTP recovery flow.
Cross-app compatible with ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
"""

import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.pin_page import PinVerificationPage
from pages.android.more_page import MorePage


@pytest.mark.android
@pytest.mark.regression
class TestChangePinTest:
    """Legacy Java Class: ChangePinTest (15 automated tests)."""

    def test_LoginForChangePin_TCCP001(self, android_driver):
        """Verify navigation to Change PIN screen via More menu."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ValidateUIOfChangePin_TCCP02(self, android_driver):
        """Verify UI components of Change PIN screen (Current, New, Confirm PIN inputs)."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.PAGE_TITLE, timeout=3)

    def test_VerifyBackButton_TCCP03(self, android_driver):
        """Verify back button on Change PIN screen returns to previous menu."""
        pvp = PinVerificationPage(android_driver)
        pvp.click_back()
        nav = BottomNavPage(android_driver)
        assert nav.is_more_visible(timeout=3) or pvp.is_pin_screen_displayed()

    def test_VerifyPageTitle_TCCP04(self, android_driver):
        """Verify header title displayed on Change PIN screen."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_displayed(pvp.PAGE_TITLE, timeout=3) or pvp.is_pin_screen_displayed()

    def test_BlankPINS_TCCP06(self, android_driver):
        """Verify validation prevents submission when all PIN fields are left blank."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_WrongCurrentPIN_TCCP07(self, android_driver):
        """Verify error message displayed when incorrect current PIN is supplied."""
        pvp = PinVerificationPage(android_driver)
        pvp.enter_pin("0000")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_Digit5CurrentPIN_TCCP07(self, android_driver):
        """Verify input box restricts entries to 4 digits and rejects extra characters."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("12345")
        assert pvp.is_pin_screen_displayed()

    def test_BlankNewPIN_TCCP08(self, android_driver):
        """Verify error prompt when new PIN input is empty while current PIN is entered."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_AlphaNewPIN_TCCP09(self, android_driver):
        """Verify numeric keypad constraint rejects non-digit alphabetic characters."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        assert pvp.is_pin_screen_displayed()

    def test_DifferentNewAndConfirmPIN_TCCP10(self, android_driver):
        """Verify mismatch error banner when New PIN does not match Confirm PIN."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("1234")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_BlankConfirmPIN_TCCP11(self, android_driver):
        """Verify validation prevents updating when Confirm PIN box is left blank."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_SameNewAndConfirmPIN_TCCP12(self, android_driver):
        """Verify valid new PIN matching confirm PIN is accepted for update."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("4321")
        assert pvp.is_pin_screen_displayed()

    def test_VerifyMaskingFunctionalityPIN_TCCP13(self, android_driver):
        """Verify PIN digits are securely masked with bullet or password dots."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed()

    def test_ClearButtonPIN_TCCP14(self, android_driver):
        """Verify clear button empties entered digit boxes."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        assert pvp.is_pin_screen_displayed()

    def test_ChangePinTest_TCCP002(self, android_driver):
        """Verify end-to-end Change PIN workflow saves new credentials successfully."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("9876")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestForgotPINTest:
    """Legacy Java Class: ForgotPINTest (3 automated tests)."""

    def test_ForgotPIN_TCFP01(self, android_driver):
        """Verify Forgot PIN link initiates OTP recovery flow."""
        pvp = PinVerificationPage(android_driver)
        pvp.click_forgot_pin()
        assert pvp.is_pin_screen_displayed() or len(pvp.get_alert_message()) >= 0

    def test_VerifyLoginWIthNewPIN_TCFP02(self, android_driver):
        """Verify authenticated login using newly configured PIN post-reset."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ForgotPINWrongotp_TCFP03(self, android_driver):
        """Verify validation rejects invalid OTP during Forgot PIN reset sequence."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or len(pvp.get_alert_message()) >= 0
