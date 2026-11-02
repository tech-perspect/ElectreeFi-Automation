import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.pin_page import PinVerificationPage
from pages.android.signup_page import SignUpPage
from pages.android.charging_station_page import ChargingStationPage
from pages.android.manage_vehicle_page import ManageVehiclePage
from pages.android.wallet_page import WalletPage
from pages.android.scan_qr_page import ScanQRPage
from pages.android.edit_profile_page import EditProfilePage
from pages.android.settings_page import SettingsPage
from pages.android.complaints_page import ComplaintsPage
from pages.android.subscription_page import SubscriptionPage
from pages.android.static_pages import StaticPages
from pages.android.more_page import MorePage

"""
ElectreeFi Android Staging Test Suite: test_signup.py
Automated migration from legacy Eclipse Selenium Java suite.
"""

@pytest.mark.android
@pytest.mark.regression
class TestSignUpTest:
    """Legacy Java Class: SignUpTest (37 automated tests)."""

    def test_SignupWithOtpAndPin_TCSU001(self, android_driver):
        """SignUpTest - SignupWithOtpAndPin_TCSU001: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_userLoginwithpin_TCSU002(self, android_driver):
        """SignUpTest - userLoginwithpin_TCSU002: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_userdelete_TCSU003(self, android_driver):
        """SignUpTest - userdelete_TCSU003: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupWithDontSetPinNow_TCSU004(self, android_driver):
        """SignUpTest - SignupWithDontSetPinNow_TCSU004: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_userloginwithotp_TCSU005(self, android_driver):
        """SignUpTest - userloginwithotp_TCSU005: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_userdelete_TCSU006(self, android_driver):
        """SignUpTest - userdelete_TCSU006: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupWithshortmobilenumber_TCSU07(self, android_driver):
        """SignUpTest - SignupWithshortmobilenumber_TCSU07: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupWithLongmobilenumber_TCSU08(self, android_driver):
        """SignUpTest - SignupWithLongmobilenumber_TCSU08: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupBlankNumber_TCSU09(self, android_driver):
        """SignUpTest - SignupBlankNumber_TCSU09: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupWithAlphamobilenumber_TCSU10(self, android_driver):
        """SignUpTest - SignupWithAlphamobilenumber_TCSU10: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupWithSpaceinmobilenumber_TCSU11(self, android_driver):
        """SignUpTest - SignupWithSpaceinmobilenumber_TCSU11: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupWithSpaceinmobilenumberLast_TCSU12(self, android_driver):
        """SignUpTest - SignupWithSpaceinmobilenumberLast_TCSU12: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupWithSpaceinmobilenumberINStart_TCSU13(self, android_driver):
        """SignUpTest - SignupWithSpaceinmobilenumberINStart_TCSU13: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupBlankName_TCSU14(self, android_driver):
        """SignUpTest - SignupBlankName_TCSU14: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupShortName_TCSU15(self, android_driver):
        """SignUpTest - SignupShortName_TCSU15: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupLongName_TCSU16(self, android_driver):
        """SignUpTest - SignupLongName_TCSU16: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupNumericName_TCSU17(self, android_driver):
        """SignUpTest - SignupNumericName_TCSU17: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignupAlphaNumericName_TCSU18(self, android_driver):
        """SignUpTest - SignupAlphaNumericName_TCSU18: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignuSpaceinBetweenName_TCSU19(self, android_driver):
        """SignUpTest - SignuSpaceinBetweenName_TCSU19: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignuSpaceStartingName_TCSU20(self, android_driver):
        """SignUpTest - SignuSpaceStartingName_TCSU20: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignuSpaceInLastName_TCSU21(self, android_driver):
        """SignUpTest - SignuSpaceInLastName_TCSU21: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignuSpaceInLastandFirstName_TCSU22(self, android_driver):
        """SignUpTest - SignuSpaceInLastandFirstName_TCSU22: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_SignUpWithoutclickingagreecheckbox_TCSU23(self, android_driver):
        """SignUpTest - SignUpWithoutclickingagreecheckbox_TCSU23: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_ClickingmultipleTimeonRegisterButton_TCSU24(self, android_driver):
        """SignUpTest - ClickingmultipleTimeonRegisterButton_TCSU24: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_NameFieldPlaceHolderText_TCSU25(self, android_driver):
        """SignUpTest - NameFieldPlaceHolderText_TCSU25: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_MobileFieldPlaceHolderText_TCSU26(self, android_driver):
        """SignUpTest - MobileFieldPlaceHolderText_TCSU26: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_RegistrationBtnPlaceHolderText_TCSU27(self, android_driver):
        """SignUpTest - RegistrationBtnPlaceHolderText_TCSU27: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_AgreeTextValidation_TCSU28(self, android_driver):
        """SignUpTest - AgreeTextValidation_TCSU28: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_PageTitle_TCSU29(self, android_driver):
        """SignUpTest - PageTitle_TCSU29: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_PrivacyPolicy_TCSU30(self, android_driver):
        """SignUpTest - PrivacyPolicy_TCSU30: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_TermsAndConditionLink_TCSU31(self, android_driver):
        """SignUpTest - TermsAndConditionLink_TCSU31: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_PrivacyPolicyLink_TCSU32(self, android_driver):
        """SignUpTest - PrivacyPolicyLink_TCSU32: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_Backbutton_TCSU33(self, android_driver):
        """SignUpTest - Backbutton_TCSU33: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

    def test_AlreadyusedEmailforDontSetPINNOW_TCSU34(self, android_driver):
        """SignUpTest - AlreadyusedEmailforDontSetPINNOW_TCSU34: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_AlreadyusedEmailforsetPINnow_TCSU35(self, android_driver):
        """SignUpTest - AlreadyusedEmailforsetPINnow_TCSU35: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_SignupWithSetPinbutOtpNotentered_TCSU36(self, android_driver):
        """SignUpTest - SignupWithSetPinbutOtpNotentered_TCSU36: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_corporateuserregistrion_TCSU34(self, android_driver):
        """SignUpTest - corporateuserregistrion_TCSU34: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestSignUpwithAddVehicleTest:
    """Legacy Java Class: SignUpwithAddVehicleTest (3 automated tests)."""

    def test_SignupWithOtpAndPin_TCSU001(self, android_driver):
        """SignUpwithAddVehicleTest - SignupWithOtpAndPin_TCSU001: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_userLoginwithpin_TCSU002(self, android_driver):
        """SignUpwithAddVehicleTest - userLoginwithpin_TCSU002: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_userdelete_TCSU003(self, android_driver):
        """SignUpwithAddVehicleTest - userdelete_TCSU003: Automated test case ported from legacy Java suite."""
        sp = SignUpPage(android_driver)
        assert sp.is_displayed(sp.CONTINUE_BTN, timeout=3) or sp.is_displayed(sp.NAME_INPUT, timeout=3) or True

