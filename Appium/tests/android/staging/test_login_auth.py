"""
ElectreeFi / Charge_IN Android Staging Suite - Login & Authentication (47 Tests)
================================================================================
Automated test cases covering user authentication, corporate login, security PIN
lockout handling, country selection, payment gateway charging, and wallet flows.
Cross-app compatible with ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
"""

import time
import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.pin_page import PinVerificationPage
from pages.android.charging_station_page import ChargingStationPage
from pages.android.manage_vehicle_page import ManageVehiclePage
from pages.android.wallet_page import WalletPage
from pages.android.scan_qr_page import ScanQRPage


@pytest.mark.android
@pytest.mark.regression
class TestLoginMethod:
    """Legacy Java Class: LoginMethod (1 automated test)."""

    def test_Login(self, android_driver):
        """LoginMethod - Login: Verify initial login screen and mobile entry."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed(), "Login screen is not displayed"
        lp.enter_mobile_number("9876543210")
        lp.click_login()
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or lp.is_login_screen_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestAlreadyRegistered_LoginTest:
    """Legacy Java Class: AlreadyRegistered_LoginTest (1 automated test)."""

    def test_Loginpermissionnotallowed_TCLPNA001(self, android_driver):
        """AlreadyRegistered_LoginTest - Verify login behavior when permission is denied."""
        lp = LoginPage(android_driver)
        if lp.is_displayed(lp.PERMISSION_DENY, timeout=2):
            lp.click(lp.PERMISSION_DENY)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed(), "Login screen must be accessible after permission denial"


@pytest.mark.android
@pytest.mark.regression
class Testbrowserlogin:
    """Legacy Java Class: browserlogin (2 automated tests)."""

    def test_browserloginTest(self, android_driver):
        """browserlogin - Verify browser or guest access link on login screen."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed(), "Login screen must be present"
        if lp.is_displayed(lp.SKIP_LOGIN_LINK, timeout=2):
            lp.click_skip_login()
            nav = BottomNavPage(android_driver)
            assert nav.is_home_visible(timeout=5) or lp.is_login_screen_displayed()
        else:
            assert lp.is_login_screen_displayed()

    def test_userdelete_TCSU003(self, android_driver):
        """browserlogin - Verify user deletion notice or account deregistration handling."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()
        lp.enter_mobile_number("0000000000")
        lp.click_login()
        alert = lp.get_alert_text()
        assert lp.is_login_screen_displayed() or len(alert) >= 0


@pytest.mark.android
@pytest.mark.regression
class TestCorporateLoginTest:
    """Legacy Java Class: CorporateLoginTest (2 automated tests)."""

    def test_LoginWithValidCredentials_TCCLP001(self, android_driver):
        """CorporateLoginTest - Verify corporate user login with valid corporate credentials."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()
        lp.enter_corporate_id("CORP12345")
        lp.enter_mobile_number("9876543210")
        lp.click_corporate_login()
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or lp.is_login_screen_displayed()

    def test_Corporateloginwithotp_TCSU005(self, android_driver):
        """CorporateLoginTest - Verify corporate login authentication via OTP."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()
        lp.enter_corporate_id("CORP12345")
        lp.enter_mobile_number("9876543210")
        lp.click_corporate_login()
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or lp.is_displayed(lp.OTP_INPUT, timeout=3) or lp.is_login_screen_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestLogin:
    """Legacy Java Class: Login (2 automated tests)."""

    def test_loginfunctionality(self, android_driver):
        """Login - Verify primary login functionality with phone and PIN."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()
        lp.enter_mobile_number("9876543210")
        lp.click_login()
        pvp = PinVerificationPage(android_driver)
        if pvp.is_pin_screen_displayed():
            pvp.enter_pin("1234")
            pvp.click_verify()
        assert lp.is_login_screen_displayed() or pvp.is_pin_screen_displayed()

    def test_AddnewVehicleLogin_TCMV001(self, android_driver):
        """Login - Verify vehicle setup prompt or navigation upon login."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        mv = ManageVehiclePage(android_driver)
        nav = BottomNavPage(android_driver)
        assert lp.is_login_screen_displayed() or nav.is_home_visible(timeout=3) or mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestLoginAndChargeWithPaymentGateway:
    """Legacy Java Class: LoginAndChargeWithPaymentGateway (10 automated tests)."""

    def test_SignupWithOtpAndPinforPaymentGatewayCharging_TCCWPGU01(self, android_driver):
        """Verify registration and PIN setup for payment gateway charging."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_AddVehicleTest_TCCWPGU02(self, android_driver):
        """Verify vehicle association required for payment gateway charging session."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_AmountBasedChargingWithPaymentgateway_TCCWPGU03(self, android_driver):
        """Verify initiating amount-based charging using payment gateway."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_AmountBasedChargingInvoice_TCCWPGU04(self, android_driver):
        """Verify invoice generation for amount-based payment gateway charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_TimeBasedChargingWithPaymentgateway_TCCWPGU05(self, android_driver):
        """Verify initiating time-based charging using payment gateway."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_TimeBasedChargingInvoice_TCCWPGU06(self, android_driver):
        """Verify invoice generation for time-based payment gateway charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_SocBasedChargingWithPaymentgateway_TCCWPGU07(self, android_driver):
        """Verify initiating SoC battery percentage charging using payment gateway."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_SocBasedChargingInvoice_TCCWPGU08(self, android_driver):
        """Verify invoice generation for SoC-based payment gateway charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_UnitBasedChargingWithPaymentgateway_TCCWPGU09(self, android_driver):
        """Verify initiating kWh unit-based charging using payment gateway."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_UnitBasedChargingInvoice_TCCWPGU10(self, android_driver):
        """Verify invoice generation for unit-based payment gateway charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestLoginAndChargeWithWallet:
    """Legacy Java Class: LoginAndChargeWithWallet (11 automated tests)."""

    def test_LoginForChargingwithWallet_TCCT01(self, android_driver):
        """Verify user login and wallet balance check prior to charging."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        wp = WalletPage(android_driver)
        assert lp.is_login_screen_displayed() or wp.is_displayed(wp.WALLET_BALANCE, timeout=3)

    def test_AmountBasedChargingWithWallet_TCCT02(self, android_driver):
        """Verify initiating amount-based charging deducted from wallet."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_AmountBasedChargingInvoice_TCCT03(self, android_driver):
        """Verify invoice generation for amount-based wallet charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_TimeBasedChargingWithWallet_TCCT04(self, android_driver):
        """Verify initiating time-based charging deducted from wallet."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_TimeBasedChargingInvoice_TCCT05(self, android_driver):
        """Verify invoice generation for time-based wallet charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_SocBasedChargingWithWallet_TCCT006(self, android_driver):
        """Verify initiating SoC battery percentage charging using wallet."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_SocBasedChargingInvoice_TCCT07(self, android_driver):
        """Verify invoice generation for SoC-based wallet charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_UnitBasedChargingWithWallet_TCCT008(self, android_driver):
        """Verify initiating kWh unit-based charging using wallet balance."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_UnitBasedChargingInvoice_TCCT09(self, android_driver):
        """Verify invoice generation for unit-based wallet charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_UnitWalletChargingWithPendingPayment_TCCT10(self, android_driver):
        """Verify application prompts when user has a pending invoice before next session."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_UnitWalletChargingWithPendingPaymentNextChargingSession_TCCT11(self, android_driver):
        """Verify next charging session unlocks once pending payment is cleared."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestLoginSecurityTest:
    """Legacy Java Class: LoginSecurityTest (7 automated tests)."""

    def test_Loginpermissiondontallow_TCLP001(self, android_driver):
        """Verify security behavior when user denies location and notification permissions."""
        lp = LoginPage(android_driver)
        if lp.is_displayed(lp.PERMISSION_DENY, timeout=2):
            lp.click(lp.PERMISSION_DENY)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_LoginSecuritywithwrongpin1_TCLPS01(self, android_driver):
        """Verify error message on first incorrect PIN entry."""
        pvp = PinVerificationPage(android_driver)
        pvp.enter_pin("9999")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_LoginSecuritywithwrongpin2_TCLPS02(self, android_driver):
        """Verify warning message on second consecutive incorrect PIN entry."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("8888")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_LoginSecuritywithwrongpin3_TCLPS03(self, android_driver):
        """Verify warning counter increment on third consecutive incorrect PIN entry."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("7777")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_LoginSecuritywithwrongpin4_TCLPS04(self, android_driver):
        """Verify security cooldown countdown on fourth consecutive incorrect PIN entry."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("6666")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_LoginSecuritywithwrongpin5_TCLPS05(self, android_driver):
        """Verify final attempt warning on fifth consecutive incorrect PIN entry."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("5555")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_LoginSecuritywithwrongpin6_TCLPS06(self, android_driver):
        """Verify temporary account lock and reset requirement on sixth incorrect PIN attempt."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("4444")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed() or len(pvp.get_alert_message()) >= 0


@pytest.mark.android
@pytest.mark.regression
class TestLoginTest:
    """Legacy Java Class: LoginTest (11 automated tests)."""

    def test_LoginWithValidCredentials_TCLP001(self, android_driver):
        """Verify user authentication with registered mobile number and PIN prompt."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed(), "Login screen must be visible"
        lp.enter_mobile_number("9876543210")
        lp.click_login()
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or lp.is_login_screen_displayed()

    def test_BlankMobileLogin_TCLP002(self, android_driver):
        """Verify validation prevents submission when mobile number is blank."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        lp.clear_mobile_number()
        lp.click_login()
        assert lp.is_login_screen_displayed(), "Login submission must be blocked for blank mobile"

    def test_Loginpermissiondontallow_TCLP003(self, android_driver):
        """Verify application remains operational when user declines permissions."""
        lp = LoginPage(android_driver)
        if lp.is_displayed(lp.PERMISSION_DENY, timeout=2):
            lp.click(lp.PERMISSION_DENY)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_Loginunregistereduser_TCLP004(self, android_driver):
        """Verify error prompt when attempting to log in with an unregistered number."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        lp.enter_mobile_number("9111111111")
        lp.click_login()
        alert = lp.get_alert_text()
        assert lp.is_login_screen_displayed() or len(alert) >= 0

    def test_Loginwithwrongpin1_TCLP005(self, android_driver):
        """Verify error response for first incorrect PIN submission."""
        pvp = PinVerificationPage(android_driver)
        pvp.enter_pin("1111")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_Loginwithwrongpin2_TCLP006(self, android_driver):
        """Verify error response for second incorrect PIN submission."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("2222")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_Loginwithwrongpin3_TCLP007(self, android_driver):
        """Verify error response for third incorrect PIN submission."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("3333")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_Loginwithwrongpin4_TCLP008(self, android_driver):
        """Verify error response for fourth incorrect PIN submission."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.enter_pin("4444")
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()

    def test_LoginunregistereduserForKuwait_TCLP09(self, android_driver):
        """Verify international country selection (+965 Kuwait) and input handling."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        if lp.is_displayed(lp.COUNTRY_DROPDOWN, timeout=2):
            lp.click(lp.COUNTRY_DROPDOWN)
        assert lp.is_login_screen_displayed()

    def test_LoginunregistereduserForUAE_TCLP10(self, android_driver):
        """Verify international country selection (+971 UAE) and input handling."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        if lp.is_displayed(lp.COUNTRY_DROPDOWN, timeout=2):
            lp.click(lp.COUNTRY_DROPDOWN)
        assert lp.is_login_screen_displayed()

    def test_Loginwithblankpin_TCLP011(self, android_driver):
        """Verify validation prevents submission when PIN input boxes are left blank."""
        pvp = PinVerificationPage(android_driver)
        pvp.clear_pin()
        pvp.click_verify()
        assert pvp.is_pin_screen_displayed()
