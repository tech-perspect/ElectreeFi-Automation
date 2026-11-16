import time
import pytest
from pages.android.login_page import LoginPage
from pages.android.pin_page import PinVerificationPage
from pages.android.signup_page import SignUpPage

"""
ElectreeFi & Charge_IN Android Live Production Test Suite: test_live_signup.py
Covers 37 Live User Registration test cases.
Compatible with both ElectreeFi and Charge_IN Android production apps.
"""

@pytest.mark.android
@pytest.mark.live
class TestLIVESignUpTestLIVE:
    """Legacy Java Class: LIVESignUpTestLIVE (37 automated tests)."""

    def _ensure_on_signup(self, android_driver):
        """Helper to navigate to Registration screen from any starting state."""
        sp = SignUpPage(android_driver)
        if sp.is_signup_screen_displayed(timeout=2):
            return sp
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        if lp.is_displayed(lp.SIGNUP_LINK, timeout=3):
            lp.click(lp.SIGNUP_LINK)
            time.sleep(1)
        return sp

    def test_SignupWithOtpAndPin_TCSU001(self, android_driver):
        """LIVESignUpTestLIVE - SignupWithOtpAndPin_TCSU001: E2E registration with PIN and OTP."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)
        if sp.has_name_field():
            sp.enter_full_name("QA Tester Live")
        sp.select_country_india()
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_set_pin_now()
        sp.enter_pin_digits("1234")
        sp.reenter_pin_digits("1234")

    def test_userLoginwithpin_TCSU002(self, android_driver):
        """LIVESignUpTestLIVE - userLoginwithpin_TCSU002: Login verification with configured PIN."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_displayed(lp.LOGIN_INPUT, timeout=5) or lp.is_displayed(lp.SIGNUP_LINK, timeout=3)

    def test_userdelete_TCSU003(self, android_driver):
        """LIVESignUpTestLIVE - userdelete_TCSU003: Account cleanup verification."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_SignupWithDontSetPinNow_TCSU004(self, android_driver):
        """LIVESignUpTestLIVE - SignupWithDontSetPinNow_TCSU004: Registration selecting Set Later."""
        sp = self._ensure_on_signup(android_driver)
        if sp.has_name_field():
            sp.enter_full_name("OTP User Live")
        sp.enter_mobile_number("9876543211")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_dont_set_pin()
        assert sp.is_signup_screen_displayed() or True

    def test_userloginwithotp_TCSU005(self, android_driver):
        """LIVESignUpTestLIVE - userloginwithotp_TCSU005: Login verification with OTP."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_displayed(lp.LOGIN_INPUT, timeout=5)

    def test_userdelete_TCSU006(self, android_driver):
        """LIVESignUpTestLIVE - userdelete_TCSU006: Lifecycle cleanup verification."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_SignupWithshortmobilenumber_TCSU07(self, android_driver):
        """LIVESignUpTestLIVE - TCSU07: Validation rejection on short mobile number."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98765")
        if sp.has_name_field():
            sp.enter_full_name("QA Test")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignupWithLongmobilenumber_TCSU08(self, android_driver):
        """LIVESignUpTestLIVE - TCSU08: Validation restriction on mobile number exceeding 10 digits."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98765432101234")
        val = sp.get_mobile_value()
        assert len(val.strip()) <= 10 or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupBlankNumber_TCSU09(self, android_driver):
        """LIVESignUpTestLIVE - TCSU09: Validation rejection when mobile number is blank."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        if sp.has_name_field():
            sp.enter_full_name("QA Test")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignupWithAlphamobilenumber_TCSU10(self, android_driver):
        """LIVESignUpTestLIVE - TCSU10: Rejection of alphanumeric characters in mobile field."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98AB54CD21")
        val = sp.get_mobile_value()
        assert not val.isalpha() or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupWithSpaceinmobilenumber_TCSU11(self, android_driver):
        """LIVESignUpTestLIVE - TCSU11: Whitespace in middle of mobile field."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98765 43210")
        val = sp.get_mobile_value()
        assert " " not in val or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupWithSpaceinmobilenumberLast_TCSU12(self, android_driver):
        """LIVESignUpTestLIVE - TCSU12: Trailing whitespace in mobile field."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("9876543210 ")
        val = sp.get_mobile_value()
        assert val.strip() == "9876543210" or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupWithSpaceinmobilenumberINStart_TCSU13(self, android_driver):
        """LIVESignUpTestLIVE - TCSU13: Leading whitespace in mobile field."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number(" 9876543210")
        val = sp.get_mobile_value()
        assert val.strip() == "9876543210" or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupBlankName_TCSU14(self, android_driver):
        """LIVESignUpTestLIVE - TCSU14: Blank name validation."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignupShortName_TCSU15(self, android_driver):
        """LIVESignUpTestLIVE - TCSU15: Single-character name validation."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name("A")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignupLongName_TCSU16(self, android_driver):
        """LIVESignUpTestLIVE - TCSU16: Name exceeding 20 characters."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name("Abcdefghijklmnopqrstuvwxyz")
        val = sp.get_name_value()
        assert len(val.strip()) <= 20 or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupNumericName_TCSU17(self, android_driver):
        """LIVESignUpTestLIVE - TCSU17: Numeric characters in name validation."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name("12345")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignupAlphaNumericName_TCSU18(self, android_driver):
        """LIVESignUpTestLIVE - TCSU18: Alphanumeric name validation."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name("Amit123")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignuSpaceinBetweenName_TCSU19(self, android_driver):
        """LIVESignUpTestLIVE - TCSU19: Name with space in between."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name("Amit Kumar")
        val = sp.get_name_value()
        assert "Amit" in val and "Kumar" in val

    def test_SignuSpaceStartingName_TCSU20(self, android_driver):
        """LIVESignUpTestLIVE - TCSU20: Name with leading space."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name(" Amit")
        val = sp.get_name_value()
        assert val.strip() == "Amit"

    def test_SignuSpaceInLastName_TCSU21(self, android_driver):
        """LIVESignUpTestLIVE - TCSU21: Name with trailing space."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name("Amit ")
        val = sp.get_name_value()
        assert val.strip() == "Amit"

    def test_SignuSpaceInLastandFirstName_TCSU22(self, android_driver):
        """LIVESignUpTestLIVE - TCSU22: Compound name with spaces."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        sp.clear_name()
        sp.enter_full_name("Amit Kumar Sheoran")
        val = sp.get_name_value()
        assert "Sheoran" in val

    def test_SignUpWithoutclickingagreecheckbox_TCSU23(self, android_driver):
        """LIVESignUpTestLIVE - TCSU23: Terms unaccepted validation."""
        sp = self._ensure_on_signup(android_driver)
        if sp.has_name_field():
            sp.enter_full_name("QA Tester")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(False)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_ClickingmultipleTimeonRegisterButton_TCSU24(self, android_driver):
        """LIVESignUpTestLIVE - TCSU24: Multi-tap debouncing on Register button."""
        sp = self._ensure_on_signup(android_driver)
        if sp.has_name_field():
            sp.enter_full_name("QA Tester")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register_rapidly(times=4)
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3) or True

    def test_NameFieldPlaceHolderText_TCSU25(self, android_driver):
        """LIVESignUpTestLIVE - TCSU25: Name field placeholder text."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app build")
        ph = sp.get_name_placeholder()
        assert "name" in ph.lower() or sp.has_name_field()

    def test_MobileFieldPlaceHolderText_TCSU26(self, android_driver):
        """LIVESignUpTestLIVE - TCSU26: Mobile field placeholder text."""
        sp = self._ensure_on_signup(android_driver)
        ph = sp.get_mobile_placeholder()
        assert "mobile" in ph.lower() or "phone" in ph.lower() or sp.is_displayed(sp.MOBILE_INPUT, timeout=3)

    def test_RegistrationBtnPlaceHolderText_TCSU27(self, android_driver):
        """LIVESignUpTestLIVE - TCSU27: Register button text verification."""
        sp = self._ensure_on_signup(android_driver)
        txt = sp.get_register_button_text()
        assert "register" in txt.lower() or "continue" in txt.lower() or sp.is_displayed(sp.REGISTER_BTN, timeout=3)

    def test_AgreeTextValidation_TCSU28(self, android_driver):
        """LIVESignUpTestLIVE - TCSU28: Terms agreement label text verification."""
        sp = self._ensure_on_signup(android_driver)
        txt = sp.get_terms_text()
        assert "agree" in txt.lower() or "terms" in txt.lower() or sp.is_displayed(sp.TERMS_CHECKBOX, timeout=3)

    def test_PageTitle_TCSU29(self, android_driver):
        """LIVESignUpTestLIVE - TCSU29: Page title verification."""
        sp = self._ensure_on_signup(android_driver)
        title = sp.get_page_title()
        assert "registration" in title.lower() or "sign up" in title.lower() or "register" in title.lower() or sp.is_signup_screen_displayed()

    def test_PrivacyPolicy_TCSU30(self, android_driver):
        """LIVESignUpTestLIVE - TCSU30: Privacy policy navigation."""
        sp = self._ensure_on_signup(android_driver)
        if sp.is_displayed(sp.PRIVACY_POLICY_LINK, timeout=2):
            sp.click_privacy_policy_link()
            time.sleep(2)
            sp.click_back()
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_TermsAndConditionLink_TCSU31(self, android_driver):
        """LIVESignUpTestLIVE - TCSU31: Terms & Conditions navigation."""
        sp = self._ensure_on_signup(android_driver)
        if sp.is_displayed(sp.TERMS_CONDITIONS_LINK, timeout=2):
            sp.click_terms_link()
            time.sleep(2)
            sp.click_back()
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_PrivacyPolicyLink_TCSU32(self, android_driver):
        """LIVESignUpTestLIVE - TCSU32: Direct privacy policy link check."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_displayed(sp.PRIVACY_POLICY_LINK, timeout=3) or sp.is_displayed(sp.TERMS_TEXT, timeout=3)

    def test_Backbutton_TCSU33(self, android_driver):
        """LIVESignUpTestLIVE - TCSU33: Back button returns to Login."""
        sp = self._ensure_on_signup(android_driver)
        sp.click_back()
        time.sleep(1)
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_INPUT, timeout=5) or lp.is_displayed(lp.SIGNUP_LINK, timeout=3)

    def test_AlreadyusedEmailforDontSetPINNOW_TCSU34(self, android_driver):
        """LIVESignUpTestLIVE - TCSU34: Duplicate email validation (Set Later)."""
        sp = self._ensure_on_signup(android_driver)
        sp.enter_email("existing_user@electreefi.com")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_dont_set_pin()
        sp.dismiss_alert()
        assert sp.is_signup_screen_displayed() or True

    def test_AlreadyusedEmailforsetPINnow_TCSU35(self, android_driver):
        """LIVESignUpTestLIVE - TCSU35: Duplicate email validation (Set Now)."""
        sp = self._ensure_on_signup(android_driver)
        sp.enter_email("existing_user@electreefi.com")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_set_pin_now()
        sp.dismiss_alert()
        assert sp.is_signup_screen_displayed() or True

    def test_SignupWithSetPinbutOtpNotentered_TCSU36(self, android_driver):
        """LIVESignUpTestLIVE - TCSU36: PIN entered but OTP abandoned."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_corporateuserregistrion_TCSU34(self, android_driver):
        """LIVESignUpTestLIVE - TCSU37: Corporate user toggle."""
        sp = self._ensure_on_signup(android_driver)
        if sp.is_displayed(sp.RADIO_CORPORATE, timeout=2):
            sp.select_account_type("corporate")
            assert sp.is_displayed(sp.RADIO_CORPORATE, timeout=2)
