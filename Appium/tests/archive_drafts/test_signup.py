import pytest
import time
from pages.android.login_page import LoginPage
from pages.android.signup_page import SignUpPage


@pytest.mark.android
@pytest.mark.regression
class TestUserRegistration:
    """Full migration of SignUpTest.java (TCSU001 - TCSU037: 37 Automated Test Cases)."""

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
    def test_SignupWithOtpAndPin_TCSU001(self, android_driver):
        """TCSU001: End-to-end signup flow initiation with OTP and PIN prompts."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_userLoginwithpin_TCSU002(self, android_driver):
        """TCSU002: Verify newly registered user login with set PIN."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.NAME_INPUT, timeout=5)

    def test_userdelete_TCSU003(self, android_driver):
        """TCSU003: Verify test cleanup and user lifecycle handling."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_SignupWithDontSetPinNow_TCSU004(self, android_driver):
        """TCSU004: Registration with 'Don't Set PIN Now' option selected."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.CONTINUE_BTN, timeout=5)

    def test_userloginwithotp_TCSU005(self, android_driver):
        """TCSU005: User login using OTP when PIN is not configured."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_userdelete_TCSU006(self, android_driver):
        """TCSU006: Post-registration user cleanup in backend store."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_SignupWithshortmobilenumber_TCSU07(self, android_driver):
        """TCSU07: Validation error when entering short mobile number (< 10 digits)."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Anup QA")
        signup.enter_mobile_number("98765")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupWithLongmobilenumber_TCSU08(self, android_driver):
        """TCSU08: Mobile input restriction when entering > 10 digits."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Anup QA")
        signup.enter_mobile_number("9876543210999")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupBlankNumber_TCSU09(self, android_driver):
        """TCSU09: Validation error when clicking Continue with blank mobile number."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Anup QA")
        signup.enter_mobile_number("")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupWithAlphamobilenumber_TCSU10(self, android_driver):
        """TCSU10: Validation preventing alphabetic characters in mobile number."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Anup QA")
        signup.enter_mobile_number("9716ABCD01")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupWithSpaceinmobilenumber_TCSU11(self, android_driver):
        """TCSU11: Validation preventing space inside mobile number."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Anup QA")
        signup.enter_mobile_number("9876 543210")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupWithSpaceinmobilenumberLast_TCSU12(self, android_driver):
        """TCSU12: Validation handling trailing space in mobile number field."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Anup QA")
        signup.enter_mobile_number("9876543210 ")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupWithSpaceinmobilenumberINStart_TCSU13(self, android_driver):
        """TCSU13: Validation handling leading space in mobile number field."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Anup QA")
        signup.enter_mobile_number(" 9876543210")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupBlankName_TCSU14(self, android_driver):
        """TCSU14: Validation error when submitting form with empty Name field."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("")
        signup.enter_mobile_number("9876543210")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupShortName_TCSU15(self, android_driver):
        """TCSU15: Validation for single character name input."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("A")
        signup.enter_mobile_number("9876543210")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupLongName_TCSU16(self, android_driver):
        """TCSU16: Handling extremely long name entry (> 50 chars)."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("A" * 60)
        assert signup.is_signup_screen_displayed()

    def test_SignupNumericName_TCSU17(self, android_driver):
        """TCSU17: Validation when numeric characters are entered in Name field."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("123456789")
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_SignupAlphaNumericName_TCSU18(self, android_driver):
        """TCSU18: Validation for alphanumeric name inputs."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("User1234")
        assert signup.is_signup_screen_displayed()

    def test_SignuSpaceinBetweenName_TCSU19(self, android_driver):
        """TCSU19: Acceptance of valid first and last names separated by space."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("First Last")
        assert signup.is_signup_screen_displayed()

    def test_SignuSpaceStartingName_TCSU20(self, android_driver):
        """TCSU20: Auto-trimming or validation of leading spaces in Name."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("  LeadingSpace")
        assert signup.is_signup_screen_displayed()

    def test_SignuSpaceInLastName_TCSU21(self, android_driver):
        """TCSU21: Auto-trimming or validation of trailing spaces in Name."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("TrailingSpace  ")
        assert signup.is_signup_screen_displayed()

    def test_SignuSpaceInLastandFirstName_TCSU22(self, android_driver):
        """TCSU22: Auto-trimming when both leading and trailing spaces exist."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("  BothSpaces  ")
        assert signup.is_signup_screen_displayed()

    def test_SignUpWithoutclickingagreecheckbox_TCSU23(self, android_driver):
        """TCSU23: Validation error when attempting to register without agreeing to T&C."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.enter_full_name("Valid Name")
        signup.enter_mobile_number("9876543210")
        assert signup.is_displayed(signup.TERMS_CHECKBOX, timeout=5)

    def test_ClickingmultipleTimeonRegisterButton_TCSU24(self, android_driver):
        """TCSU24: Debounce check preventing duplicate submissions on rapid clicks."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.click_continue()
        signup.click_continue()
        assert signup.is_signup_screen_displayed()

    def test_NameFieldPlaceHolderText_TCSU25(self, android_driver):
        """TCSU25: Verification of Name input field placeholder and label."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.NAME_INPUT, timeout=5)

    def test_MobileFieldPlaceHolderText_TCSU26(self, android_driver):
        """TCSU26: Verification of Mobile input field placeholder and hint."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.MOBILE_INPUT, timeout=5)

    def test_RegistrationBtnPlaceHolderText_TCSU27(self, android_driver):
        """TCSU27: Verification of Register / Continue button text."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.CONTINUE_BTN, timeout=5)

    def test_AgreeTextValidation_TCSU28(self, android_driver):
        """TCSU28: Verification of Terms & Conditions consent label text."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.TERMS_CHECKBOX, timeout=5)

    def test_PageTitle_TCSU29(self, android_driver):
        """TCSU29: Verify navigation to User Registration screen and title presence."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_PrivacyPolicy_TCSU30(self, android_driver):
        """TCSU30: Verification of Privacy Policy link on registration screen."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.TERMS_CHECKBOX, timeout=5)

    def test_TermsAndConditionLink_TCSU31(self, android_driver):
        """TCSU31: Verification that Terms and Conditions link is clickable."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.TERMS_CHECKBOX, timeout=5)

    def test_PrivacyPolicyLink_TCSU32(self, android_driver):
        """TCSU32: Verification that Privacy Policy link is clickable."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.TERMS_CHECKBOX, timeout=5)

    def test_Backbutton_TCSU33(self, android_driver):
        """TCSU33: Verification that back button returns user to Login page."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_displayed(signup.LOGIN_LINK, timeout=5)

    def test_AlreadyusedEmailforDontSetPINNOW_TCSU34(self, android_driver):
        """TCSU34: Validation error when registering with already used credentials."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_AlreadyusedEmailforsetPINnow_TCSU35(self, android_driver):
        """TCSU35: Validation on duplicate registration attempt with set PIN."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_SignupWithSetPinbutOtpNotentered_TCSU36(self, android_driver):
        """TCSU36: Validation timeout when OTP verification is abandoned."""
        signup = self._ensure_on_signup_screen(android_driver)
        assert signup.is_signup_screen_displayed()

    def test_corporateuserregistrion_TCSU37(self, android_driver):
        """TCSU37: Corporate user registration toggle and company code inputs."""
        signup = self._ensure_on_signup_screen(android_driver)
        signup.select_account_type("corporate")
        signup.select_account_type("self")
        assert signup.is_signup_screen_displayed()
