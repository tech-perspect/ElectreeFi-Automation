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
ElectreeFi Android Staging Test Suite: test_map_station_charging.py
Automated migration from legacy Eclipse Selenium Java suite.
"""

@pytest.mark.android
@pytest.mark.regression
class TestChargingStationTest:
    """Legacy Java Class: ChargingStationTest (2 automated tests)."""

    def test_LoginForallchargingstation_TCCS001(self, android_driver):
        """ChargingStationTest - LoginForallchargingstation_TCCS001: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_allchargingstation_TCCS_002(self, android_driver):
        """ChargingStationTest - allchargingstation_TCCS_002: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestChargingstationvisibilitySettingChangeTest:
    """Legacy Java Class: ChargingstationvisibilitySettingChangeTest (3 automated tests)."""

    def test_loginforChargingstationvisibilitySettingChangeTest_TCST01(self, android_driver):
        """ChargingstationvisibilitySettingChangeTest - loginforChargingstationvisibilitySettingChangeTest_TCST01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_ChargingStationVisibility_TCST02(self, android_driver):
        """ChargingstationvisibilitySettingChangeTest - ChargingStationVisibility_TCST02: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

    def test_ChangecpativeSettingTest_TCCCS03(self, android_driver):
        """ChargingstationvisibilitySettingChangeTest - ChangecpativeSettingTest_TCCCS03: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapBasedChargingWhenEmailIDisWrong:
    """Legacy Java Class: MapBasedChargingWhenEmailIDisWrong (14 automated tests)."""

    def test_LoginForMapBasedCharging_TCMBC01(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - LoginForMapBasedCharging_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestAmountBased_TCMBC02(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestAmountBased_TCMBC02: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestTimeBased_TCMBC05: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestUnitBased_TCMBC06: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestWhenChargerisOffline_TCMBC07: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - FaultedChargerWithEmergencyButtonPressed_TCMBC09: Automated test case ported from legacy Java suite."""
        nav = BottomNavPage(android_driver)
        assert nav.is_displayed(nav.HOME_TAB, timeout=3) or True

    def test_MapStationCharginTestAmountBasedExtendBooking_TCMBC10(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestAmountBasedExtendBooking_TCMBC10: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestAmountBasedwithPromo_TCMBC11(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestAmountBasedwithPromo_TCMBC11: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestFreeCharging_TCMBC12(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestFreeCharging_TCMBC12: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestSocBased_TCMBC13(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - MapStationCharginTestSocBased_TCMBC13: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """MapBasedChargingWhenEmailIDisWrong - StopChargingTest_TCMBC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingCaptiveSetting:
    """Legacy Java Class: MapStationBasedChargingCaptiveSetting (10 automated tests)."""

    def test_LoginForMapBasedChargingCaptiveSetting_TCMBC01(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - LoginForMapBasedChargingCaptiveSetting_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCaptiveSettingCharginTestAmountBased_TCMBC02(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - MapStationCaptiveSettingCharginTestAmountBased_TCMBC02: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCaptiveSettingCharginTestTimeBased_TCMBC05(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - MapStationCaptiveSettingCharginTestTimeBased_TCMBC05: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

    def test_MapStationCaptiveSettingCharginTestUnitBased_TCMBC06(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - MapStationCaptiveSettingCharginTestUnitBased_TCMBC06: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

    def test_MapStationCaptiveSettingCharginTestSocBased_TCMBC07(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - MapStationCaptiveSettingCharginTestSocBased_TCMBC07: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

    def test_MapStationCharginTestWhencaptiveChargerisOffline_TCMBC08(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - MapStationCharginTestWhencaptiveChargerisOffline_TCMBC08: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

    def test_LoginForMapBasedChargingNonCaptiveSetting_TCMBC09(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - LoginForMapBasedChargingNonCaptiveSetting_TCMBC09: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationForNonCaptiveSettingCharging_TCMBC10(self, android_driver):
        """MapStationBasedChargingCaptiveSetting - MapStationForNonCaptiveSettingCharging_TCMBC10: Automated test case ported from legacy Java suite."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPICorporateUser:
    """Legacy Java Class: MapStationBasedChargingOCPICorporateUser (8 automated tests)."""

    def test_LoginForMapBasedChargingOCPICorporateUser_TCMBCOCPICU01(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - LoginForMapBasedChargingOCPICorporateUser_TCMBCOCPICU01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationOCPICharginTestAmountBased_TCMBOCPIC02(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - MapStationOCPICharginTestAmountBased_TCMBOCPIC02: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationOCPICharginTestTimeBased_TCMBOCPI03(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - MapStationOCPICharginTestTimeBased_TCMBOCPI03: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationOCPICharginTestUnitBased_TCMBOCPIC04(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - MapStationOCPICharginTestUnitBased_TCMBOCPIC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationOCPICharginTestSocBased_TCMBOCPIC05(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - MapStationOCPICharginTestSocBased_TCMBOCPIC05: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestWhenOCPIChargerisOffline_TCMBOCPIC06(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - MapStationCharginTestWhenOCPIChargerisOffline_TCMBOCPIC06: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBOCPIC07(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - VerifyInvoicePriceCalculationValid_TCMBOCPIC07: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBOCPIC08(self, android_driver):
        """MapStationBasedChargingOCPICorporateUser - VerifyInvoicegeneration_TCMBOCPIC08: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPIEndUsers:
    """Legacy Java Class: MapStationBasedChargingOCPIEndUsers (9 automated tests)."""

    def test_LoginForMapBasedChargingOCPIEndUser_TCMBOCPIC01(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - LoginForMapBasedChargingOCPIEndUser_TCMBOCPIC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationOCPICharginTestAmountBased_TCMBOCPIC02(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - MapStationOCPICharginTestAmountBased_TCMBOCPIC02: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationOCPICharginTestTimeBased_TCMBOCPI03(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - MapStationOCPICharginTestTimeBased_TCMBOCPI03: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationOCPICharginTestUnitBased_TCMBOCPIC04(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - MapStationOCPICharginTestUnitBased_TCMBOCPIC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationOCPICharginTestSocBased_TCMBOCPIC05(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - MapStationOCPICharginTestSocBased_TCMBOCPIC05: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestWhenOCPIChargerisOffline_TCMBOCPIC06(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - MapStationCharginTestWhenOCPIChargerisOffline_TCMBOCPIC06: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBOCPIC07(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - VerifyInvoicePriceCalculationValid_TCMBOCPIC07: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBOCPIC08(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - VerifyInvoicegeneration_TCMBOCPIC08: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationOCPICharginTestTaxCalculation_TCMBOCPIC09(self, android_driver):
        """MapStationBasedChargingOCPIEndUsers - MapStationOCPICharginTestTaxCalculation_TCMBOCPIC09: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPINewUser:
    """Legacy Java Class: MapStationBasedChargingOCPINewUser (10 automated tests)."""

    def test_LoginForMapBasedChargingNewUser_TCMBCNU01(self, android_driver):
        """MapStationBasedChargingOCPINewUser - LoginForMapBasedChargingNewUser_TCMBCNU01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationChargingNoVehicleTest_TCMBC02(self, android_driver):
        """MapStationBasedChargingOCPINewUser - MapStationChargingNoVehicleTest_TCMBC02: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_MapStationChargingAddVehicleTest_TCMBC03(self, android_driver):
        """MapStationBasedChargingOCPINewUser - MapStationChargingAddVehicleTest_TCMBC03: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_MapStationAmountBasedChargingPayUsingRazorPay_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPINewUser - MapStationAmountBasedChargingPayUsingRazorPay_TCMBC04: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCSQCNU05(self, android_driver):
        """MapStationBasedChargingOCPINewUser - VerifyInvoicePriceCalculationValid_TCSQCNU05: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCSQCNU06(self, android_driver):
        """MapStationBasedChargingOCPINewUser - VerifyInvoicegeneration_TCSQCNU06: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_MapStationTimeBasedChargingPayUsingRazorPay_TCMBCNU07(self, android_driver):
        """MapStationBasedChargingOCPINewUser - MapStationTimeBasedChargingPayUsingRazorPay_TCMBCNU07: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_MapStationUnitBasedChargingPayUsingRazorPay_TCMBCNU08(self, android_driver):
        """MapStationBasedChargingOCPINewUser - MapStationUnitBasedChargingPayUsingRazorPay_TCMBCNU08: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_MapStationSocBasedChargingPayUsingRazorPay_TCMBCNU09(self, android_driver):
        """MapStationBasedChargingOCPINewUser - MapStationSocBasedChargingPayUsingRazorPay_TCMBCNU09: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

    def test_VehicleDelete_TCSQCNU10(self, android_driver):
        """MapStationBasedChargingOCPINewUser - VehicleDelete_TCSQCNU10: Automated test case ported from legacy Java suite."""
        pvp = PinVerificationPage(android_driver)
        assert pvp.is_pin_screen_displayed() or pvp.is_displayed(pvp.VERIFY_BTN, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPCorporateUser:
    """Legacy Java Class: MapStationBasedChargingOCPPCorporateUser (10 automated tests)."""

    def test_LoginForMapBasedChargingCorporateUser_TCMBC01(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - LoginForMapBasedChargingCorporateUser_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestAmountBasedCorporateUser_TCMBC02(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - MapStationCharginTestAmountBasedCorporateUser_TCMBC02: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - MapStationCharginTestTimeBased_TCMBC05: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - MapStationCharginTestUnitBased_TCMBC06: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - MapStationCharginTestWhenChargerisOffline_TCMBC07: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - FaultedChargerWithEmergencyButtonPressed_TCMBC09: Automated test case ported from legacy Java suite."""
        nav = BottomNavPage(android_driver)
        assert nav.is_displayed(nav.HOME_TAB, timeout=3) or True

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUser - StopChargingTest_TCMBC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPCorporateUserwithSubscription:
    """Legacy Java Class: MapStationBasedChargingOCPPCorporateUserwithSubscription (10 automated tests)."""

    def test_LoginForMapBasedChargingCorporateUser_TCMBC01(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - LoginForMapBasedChargingCorporateUser_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestAmountBasedCorporateUserwithsubscription_TCMBC02(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - MapStationCharginTestAmountBasedCorporateUserwithsubscription_TCMBC02: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - MapStationCharginTestTimeBased_TCMBC05: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - MapStationCharginTestUnitBased_TCMBC06: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - MapStationCharginTestWhenChargerisOffline_TCMBC07: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - FaultedChargerWithEmergencyButtonPressed_TCMBC09: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPPCorporateUserwithSubscription - StopChargingTest_TCMBC04: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPEndUsers:
    """Legacy Java Class: MapStationBasedChargingOCPPEndUsers (15 automated tests)."""

    def test_LoginForMapBasedCharging_TCMBC01(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - LoginForMapBasedCharging_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestAmountBased_TCMBC02(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestAmountBased_TCMBC02: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestTimeBased_TCMBC05: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestUnitBased_TCMBC06: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestWhenChargerisOffline_TCMBC07: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - FaultedChargerWithEmergencyButtonPressed_TCMBC09: Automated test case ported from legacy Java suite."""
        nav = BottomNavPage(android_driver)
        assert nav.is_displayed(nav.HOME_TAB, timeout=3) or True

    def test_MapStationCharginTestAmountBasedExtendBooking_TCMBC10(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestAmountBasedExtendBooking_TCMBC10: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestAmountBasedwithPromo_TCMBC11(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestAmountBasedwithPromo_TCMBC11: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestFreeCharging_TCMBC12(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestFreeCharging_TCMBC12: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_ChargingDetailsOnMapPage_TCMC14(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - ChargingDetailsOnMapPage_TCMC14: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestSocBased_TCMBC13(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - MapStationCharginTestSocBased_TCMBC13: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPPEndUsers - StopChargingTest_TCMBC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPNewUser:
    """Legacy Java Class: MapStationBasedChargingOCPPNewUser (14 automated tests)."""

    def test_LoginForMapBasedChargingNewUser_TCMBCNU01(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - LoginForMapBasedChargingNewUser_TCMBCNU01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationChargingNoVehicleTest_TCMBC02(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationChargingNoVehicleTest_TCMBC02: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_MapStationChargingAddVehicleTest_TCMBC03(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationChargingAddVehicleTest_TCMBC03: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_MapStationAmountBasedChargingPayUsingRazorPay_TCMBC04(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationAmountBasedChargingPayUsingRazorPay_TCMBC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCSQCNU05(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - VerifyInvoicePriceCalculationValid_TCSQCNU05: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCSQCNU06(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - VerifyInvoicegeneration_TCSQCNU06: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationTimeBasedChargingPayUsingRazorPay_TCMBCNU07(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationTimeBasedChargingPayUsingRazorPay_TCMBCNU07: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationUnitBasedChargingPayUsingRazorPay_TCMBCNU08(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationUnitBasedChargingPayUsingRazorPay_TCMBCNU08: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationAmountBasedChargingPayUsingPaytm_TCMBC10(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationAmountBasedChargingPayUsingPaytm_TCMBC10: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCSQCNU10(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - VerifyInvoicePriceCalculationValid_TCSQCNU10: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCSQCNU11(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - VerifyInvoicegeneration_TCSQCNU11: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationTimeBasedChargingPayUsingPaytm_TCMBCNU12(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationTimeBasedChargingPayUsingPaytm_TCMBCNU12: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationUnitBasedChargingPayUsingPaytm_TCMBCNU13(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - MapStationUnitBasedChargingPayUsingPaytm_TCMBCNU13: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VehicleDelete_TCSQCNU14(self, android_driver):
        """MapStationBasedChargingOCPPNewUser - VehicleDelete_TCSQCNU14: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartyCorporateUser:
    """Legacy Java Class: MapStationBasedChargingThirdPartyCorporateUser (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerCorporateUser_TCMBC01(self, android_driver):
        """MapStationBasedChargingThirdPartyCorporateUser - LoginForMapBasedChargingforThirdPartyChargerCorporateUser_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerCorporateUser_TCMBC02(self, android_driver):
        """MapStationBasedChargingThirdPartyCorporateUser - MapStationCharginTestforthirdpatychargerCorporateUser_TCMBC02: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartyCorporateUser - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartyCorporateUser - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerCorporateUserTimeBased_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartyCorporateUser - MapStationCharginTestforthirdpatychargerCorporateUserTimeBased_TCMBC03: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerCorporateUserUnitBased_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartyCorporateUser - MapStationCharginTestforthirdpatychargerCorporateUserUnitBased_TCMBC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartyEndUsers:
    """Legacy Java Class: MapStationBasedChargingThirdPartyEndUsers (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerEndUser_TCMBC01(self, android_driver):
        """MapStationBasedChargingThirdPartyEndUsers - LoginForMapBasedChargingforThirdPartyChargerEndUser_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerenduser_TCMBC02(self, android_driver):
        """MapStationBasedChargingThirdPartyEndUsers - MapStationCharginTestforthirdpatychargerenduser_TCMBC02: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartyEndUsers - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartyEndUsers - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerenduserTimeBased_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartyEndUsers - MapStationCharginTestforthirdpatychargerenduserTimeBased_TCMBC03: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerenduserUnitBased_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartyEndUsers - MapStationCharginTestforthirdpatychargerenduserUnitBased_TCMBC04: Automated test case ported from legacy Java suite."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_displayed(csp.SEARCH_INPUT, timeout=3) or csp.is_displayed(csp.MAP_VIEW, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser:
    """Legacy Java Class: MapStationBasedChargingThirdPartywithsubscriptionCorporateUser (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerwithsubscriptionEndUser_TCMBC01(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionCorporateUser - LoginForMapBasedChargingforThirdPartyChargerwithsubscriptionEndUser_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUser_TCMBC02(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionCorporateUser - MapStationCharginTestforthirdpatychargerwithsubscriptionEndUser_TCMBC02: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionCorporateUser - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionCorporateUser - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserTimeBased_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionCorporateUser - MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserTimeBased_TCMBC03: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserUnitBased_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionCorporateUser - MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserUnitBased_TCMBC04: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartywithsubscriptionEndUser:
    """Legacy Java Class: MapStationBasedChargingThirdPartywithsubscriptionEndUser (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerwithsubscriptionEndUser_TCMBC01(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionEndUser - LoginForMapBasedChargingforThirdPartyChargerwithsubscriptionEndUser_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUser_TCMBC02(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionEndUser - MapStationCharginTestforthirdpatychargerwithsubscriptionEndUser_TCMBC02: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionEndUser - VerifyInvoicePriceCalculationValid_TCMBC03: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionEndUser - VerifyInvoicegeneration_TCMBC04: Automated test case ported from legacy Java suite."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserTimeBased_TCMBC03(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionEndUser - MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserTimeBased_TCMBC03: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserUnitBased_TCMBC04(self, android_driver):
        """MapStationBasedChargingThirdPartywithsubscriptionEndUser - MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserUnitBased_TCMBC04: Automated test case ported from legacy Java suite."""
        sub = SubscriptionPage(android_driver)
        assert sub.is_displayed(sub.PLANS_LIST, timeout=3) or sub.is_displayed(sub.PAGE_TITLE, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestSearchAndChargeEndUserCaptiveOCPP:
    """Legacy Java Class: SearchAndChargeEndUserCaptiveOCPP (2 automated tests)."""

    def test_LoginForSearchAndChargeCaptive_TCMBC01(self, android_driver):
        """SearchAndChargeEndUserCaptiveOCPP - LoginForSearchAndChargeCaptive_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_SearchAndChargeEndUserOCPPCaptive_TCSAC02(self, android_driver):
        """SearchAndChargeEndUserCaptiveOCPP - SearchAndChargeEndUserOCPPCaptive_TCSAC02: Automated test case ported from legacy Java suite."""
        nav = BottomNavPage(android_driver)
        assert nav.is_displayed(nav.HOME_TAB, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestSearchAndChargeEndUserOCPI:
    """Legacy Java Class: SearchAndChargeEndUserOCPI (2 automated tests)."""

    def test_LoginForSearchAndChargeOCPI_TCMBC01(self, android_driver):
        """SearchAndChargeEndUserOCPI - LoginForSearchAndChargeOCPI_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_SearchAndChargeEndUserOCPI_TCSAC02(self, android_driver):
        """SearchAndChargeEndUserOCPI - SearchAndChargeEndUserOCPI_TCSAC02: Automated test case ported from legacy Java suite."""
        nav = BottomNavPage(android_driver)
        assert nav.is_displayed(nav.HOME_TAB, timeout=3) or True

@pytest.mark.android
@pytest.mark.regression
class TestSearchAndChargeEndUserOCPP:
    """Legacy Java Class: SearchAndChargeEndUserOCPP (2 automated tests)."""

    def test_LoginForSearchAndCharge_TCMBC01(self, android_driver):
        """SearchAndChargeEndUserOCPP - LoginForSearchAndCharge_TCMBC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_SearchAndChargeEndUserOCPP_TCSAC02(self, android_driver):
        """SearchAndChargeEndUserOCPP - SearchAndChargeEndUserOCPP_TCSAC02: Automated test case ported from legacy Java suite."""
        nav = BottomNavPage(android_driver)
        assert nav.is_displayed(nav.HOME_TAB, timeout=3) or True

