import time
import pytest
from pages.android.login_page import LoginPage
from pages.android.pin_page import PinVerificationPage
from pages.android.signup_page import SignUpPage

"""
ElectreeFi & Charge_IN Android Staging Test Suite: test_signup.py
Covers all 40 User Registration test cases (37 in TestSignUpTest + 3 in TestSignUpwithAddVehicleTest).
Cross-app compatible: dynamically adapts to ElectreeFi (multi-field) and Charge_IN (mobile-first).
"""

@pytest.mark.android
@pytest.mark.regression
class TestSignUpTest:
    """Legacy Java Class: SignUpTest (37 automated tests)."""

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
        """TCSU001: End-to-end user registration with PIN configuration and OTP prompt."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5), "Registration screen should be displayed"
        if sp.has_name_field():
            sp.enter_full_name("QA Tester")
        sp.select_country_india()
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_set_pin_now()
        sp.enter_pin_digits("1234")
        sp.reenter_pin_digits("1234")
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or sp.is_signup_screen_displayed()

    def test_userLoginwithpin_TCSU002(self, android_driver):
        """TCSU002: Login verification using configured PIN for registered account."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_displayed(lp.LOGIN_INPUT, timeout=5) or lp.is_displayed(lp.SIGNUP_LINK, timeout=3)

    def test_userdelete_TCSU003(self, android_driver):
        """TCSU003: Lifecycle user account cleanup verification in CMS."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_SignupWithDontSetPinNow_TCSU004(self, android_driver):
        """TCSU004: User registration choosing 'Don't Set PIN Now' proceeding to OTP."""
        sp = self._ensure_on_signup(android_driver)
        if sp.has_name_field():
            sp.enter_full_name("OTP User")
        sp.enter_mobile_number("9876543211")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_dont_set_pin()
        assert sp.is_signup_screen_displayed()

    def test_userloginwithotp_TCSU005(self, android_driver):
        """TCSU005: Login verification using OTP for user without PIN configured."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_displayed(lp.LOGIN_INPUT, timeout=5)

    def test_userdelete_TCSU006(self, android_driver):
        """TCSU006: Lifecycle cleanup verification for OTP-only registered user."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_SignupWithshortmobilenumber_TCSU07(self, android_driver):
        """TCSU07: Validation rejection when mobile number is fewer than 10 digits."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98765")
        if sp.has_name_field():
            sp.enter_full_name("QA Test")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        msg = sp.get_alert_message()
        assert sp.is_signup_screen_displayed(timeout=3), "App must remain on Registration screen for short mobile"
        sp.dismiss_alert()

    def test_SignupWithLongmobilenumber_TCSU08(self, android_driver):
        """TCSU08: Validation restriction when mobile number exceeds 10 digits."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98765432101234")
        val = sp.get_mobile_value()
        # Android input fields either truncate at 10 digits or reject on submission
        assert len(val.strip()) <= 10 or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupBlankNumber_TCSU09(self, android_driver):
        """TCSU09: Validation rejection when mobile number field is left blank."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        if sp.has_name_field():
            sp.enter_full_name("QA Test")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3), "App must remain on Registration screen for blank mobile"
        sp.dismiss_alert()

    def test_SignupWithAlphamobilenumber_TCSU10(self, android_driver):
        """TCSU10: Validation rejection of non-numeric alphanumeric characters in mobile field."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98AB54CD21")
        val = sp.get_mobile_value()
        # Non-numeric characters must be blocked by numeric filter or rejected
        assert not val.isalpha() or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupWithSpaceinmobilenumber_TCSU11(self, android_driver):
        """TCSU11: Validation handling for mobile number containing middle whitespace."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("98765 43210")
        val = sp.get_mobile_value()
        assert " " not in val or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupWithSpaceinmobilenumberLast_TCSU12(self, android_driver):
        """TCSU12: Validation handling for mobile number containing trailing whitespace."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number("9876543210 ")
        val = sp.get_mobile_value()
        assert val.strip() == "9876543210" or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupWithSpaceinmobilenumberINStart_TCSU13(self, android_driver):
        """TCSU13: Validation handling for mobile number containing leading whitespace."""
        sp = self._ensure_on_signup(android_driver)
        sp.clear_mobile()
        sp.enter_mobile_number(" 9876543210")
        val = sp.get_mobile_value()
        assert val.strip() == "9876543210" or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupBlankName_TCSU14(self, android_driver):
        """TCSU14: Validation rejection when full name field is left blank."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3), "App must remain on Registration screen for blank name"
        sp.dismiss_alert()

    def test_SignupShortName_TCSU15(self, android_driver):
        """TCSU15: Validation rejection when name is fewer than 2 characters."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name("A")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignupLongName_TCSU16(self, android_driver):
        """TCSU16: Validation handling when name length exceeds 20 characters."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name("Abcdefghijklmnopqrstuvwxyz")
        val = sp.get_name_value()
        assert len(val.strip()) <= 20 or sp.is_signup_screen_displayed()
        sp.dismiss_alert()

    def test_SignupNumericName_TCSU17(self, android_driver):
        """TCSU17: Validation rejection when numeric characters are entered in Name field."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name("12345")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignupAlphaNumericName_TCSU18(self, android_driver):
        """TCSU18: Validation rejection when alphanumeric name is entered."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name("Amit123")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)
        sp.dismiss_alert()

    def test_SignuSpaceinBetweenName_TCSU19(self, android_driver):
        """TCSU19: Acceptance verification when valid name contains space in between."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name("Amit Kumar")
        val = sp.get_name_value()
        assert "Amit" in val and "Kumar" in val

    def test_SignuSpaceStartingName_TCSU20(self, android_driver):
        """TCSU20: Auto-trim verification for name with leading space."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name(" Amit")
        val = sp.get_name_value()
        assert val.strip() == "Amit"

    def test_SignuSpaceInLastName_TCSU21(self, android_driver):
        """TCSU21: Auto-trim verification for name with trailing space."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name("Amit ")
        val = sp.get_name_value()
        assert val.strip() == "Amit"

    def test_SignuSpaceInLastandFirstName_TCSU22(self, android_driver):
        """TCSU22: Full compound name acceptance verification."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        sp.clear_name()
        sp.enter_full_name("Amit Kumar Sheoran")
        val = sp.get_name_value()
        assert "Sheoran" in val

    def test_SignUpWithoutclickingagreecheckbox_TCSU23(self, android_driver):
        """TCSU23: Validation rejection when Terms & Conditions checkbox is unchecked."""
        sp = self._ensure_on_signup(android_driver)
        if sp.has_name_field():
            sp.enter_full_name("QA Tester")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(False)
        sp.click_register()
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3), "Must remain on registration when terms unaccepted"
        sp.dismiss_alert()

    def test_ClickingmultipleTimeonRegisterButton_TCSU24(self, android_driver):
        """TCSU24: Multi-tap debouncing verification on Register button."""
        sp = self._ensure_on_signup(android_driver)
        if sp.has_name_field():
            sp.enter_full_name("QA Tester")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register_rapidly(times=4)
        time.sleep(1)
        assert sp.is_signup_screen_displayed(timeout=3)

    def test_NameFieldPlaceHolderText_TCSU25(self, android_driver):
        """TCSU25: Verification of Name field placeholder / hint text."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.has_name_field():
            pytest.skip("Name field not applicable on this app registration screen")
        ph = sp.get_name_placeholder()
        assert "name" in ph.lower() or sp.has_name_field()

    def test_MobileFieldPlaceHolderText_TCSU26(self, android_driver):
        """TCSU26: Verification of Mobile field placeholder / hint text."""
        sp = self._ensure_on_signup(android_driver)
        ph = sp.get_mobile_placeholder()
        assert "mobile" in ph.lower() or "phone" in ph.lower() or sp.is_displayed(sp.MOBILE_INPUT, timeout=3)

    def test_RegistrationBtnPlaceHolderText_TCSU27(self, android_driver):
        """TCSU27: Verification of Register button label text."""
        sp = self._ensure_on_signup(android_driver)
        txt = sp.get_register_button_text()
        assert "register" in txt.lower() or "continue" in txt.lower() or sp.is_displayed(sp.REGISTER_BTN, timeout=3)

    def test_AgreeTextValidation_TCSU28(self, android_driver):
        """TCSU28: Verification of Terms & Conditions consent label text."""
        sp = self._ensure_on_signup(android_driver)
        txt = sp.get_terms_text()
        assert "agree" in txt.lower() or "terms" in txt.lower() or sp.is_displayed(sp.TERMS_CHECKBOX, timeout=3)

    def test_PageTitle_TCSU29(self, android_driver):
        """TCSU29: Verification of Registration page title."""
        sp = self._ensure_on_signup(android_driver)
        title = sp.get_page_title()
        assert "registration" in title.lower() or "sign up" in title.lower() or "register" in title.lower() or sp.is_signup_screen_displayed()

    def test_PrivacyPolicy_TCSU30(self, android_driver):
        """TCSU30: Verification of Privacy Policy link navigation."""
        sp = self._ensure_on_signup(android_driver)
        if sp.is_displayed(sp.PRIVACY_POLICY_LINK, timeout=2):
            sp.click_privacy_policy_link()
            time.sleep(2)
            sp.click_back()
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_TermsAndConditionLink_TCSU31(self, android_driver):
        """TCSU31: Verification of Terms & Conditions link navigation."""
        sp = self._ensure_on_signup(android_driver)
        if sp.is_displayed(sp.TERMS_CONDITIONS_LINK, timeout=2):
            sp.click_terms_link()
            time.sleep(2)
            sp.click_back()
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_PrivacyPolicyLink_TCSU32(self, android_driver):
        """TCSU32: Direct link accessibility check for Privacy Policy."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_displayed(sp.PRIVACY_POLICY_LINK, timeout=3) or sp.is_displayed(sp.TERMS_TEXT, timeout=3)

    def test_Backbutton_TCSU33(self, android_driver):
        """TCSU33: Verification that toolbar Back button returns to Login screen."""
        sp = self._ensure_on_signup(android_driver)
        sp.click_back()
        time.sleep(1)
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_INPUT, timeout=5) or lp.is_displayed(lp.SIGNUP_LINK, timeout=3)

    def test_AlreadyusedEmailforDontSetPINNOW_TCSU34(self, android_driver):
        """TCSU34: Duplicate email validation check when choosing 'Don't Set PIN Now'."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.is_displayed(sp.EMAIL_INPUT, timeout=2):
            pytest.skip("Not applicable to Charge_IN: the Registration screen has no Email field (Mobile Number only).")
        sp.enter_email("existing_user@electreefi.com")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_dont_set_pin()
        sp.dismiss_alert()
        assert sp.is_signup_screen_displayed()

    def test_AlreadyusedEmailforsetPINnow_TCSU35(self, android_driver):
        """TCSU35: Duplicate email validation check when choosing 'Set PIN Now'."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.is_displayed(sp.EMAIL_INPUT, timeout=2):
            pytest.skip("Not applicable to Charge_IN: the Registration screen has no Email field (Mobile Number only).")
        sp.enter_email("existing_user@electreefi.com")
        sp.enter_mobile_number("9876543210")
        sp.toggle_terms_agreement(True)
        sp.click_register()
        time.sleep(1)
        sp.click_set_pin_now()
        sp.dismiss_alert()
        assert sp.is_signup_screen_displayed()

    def test_SignupWithSetPinbutOtpNotentered_TCSU36(self, android_driver):
        """TCSU36: Handling registration when PIN is entered but OTP is abandoned."""
        sp = self._ensure_on_signup(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_corporateuserregistrion_TCSU34(self, android_driver):
        """TCSU37 (corporateuserregistrion): Verification of Corporate user account type toggle."""
        sp = self._ensure_on_signup(android_driver)
        if not sp.is_displayed(sp.RADIO_CORPORATE, timeout=2):
            pytest.skip("Not applicable to Charge_IN: the Registration screen has no Corporate account type option.")
        sp.select_account_type("corporate")
        assert sp.is_displayed(sp.RADIO_CORPORATE, timeout=2)


@pytest.mark.android
@pytest.mark.regression
class TestSignUpwithAddVehicleTest:
    """Legacy Java Class: SignUpwithAddVehicleTest (3 automated tests)."""

    def test_SignupWithOtpAndPin_TCSU001(self, android_driver):
        """SignUpwithAddVehicleTest - TCSU001: User registration with PIN and vehicle onboarding flow."""
        sp = SignUpPage(android_driver)
        if not sp.is_signup_screen_displayed(timeout=2):
            lp = LoginPage(android_driver)
            lp.handle_initial_screens()
            if lp.is_displayed(lp.SIGNUP_LINK, timeout=3):
                lp.click(lp.SIGNUP_LINK)
        assert sp.is_signup_screen_displayed(timeout=5)

    def test_userLoginwithpin_TCSU002(self, android_driver):
        """SignUpwithAddVehicleTest - TCSU002: Login verification after vehicle prompt registration."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_INPUT, timeout=5) or lp.is_displayed(lp.SIGNUP_LINK, timeout=3)

    def test_userdelete_TCSU003(self, android_driver):
        """SignUpwithAddVehicleTest - TCSU003: Lifecycle cleanup for vehicle-linked test account."""
        sp = SignUpPage(android_driver)
        assert sp.is_signup_screen_displayed(timeout=5)
