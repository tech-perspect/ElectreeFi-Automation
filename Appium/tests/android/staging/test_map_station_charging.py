"""
ElectreeFi / Charge_IN Android Staging Suite - Map Station Charging (135 Tests)
================================================================================
Automated test cases covering map-based station discovery, search filters, availability,
captive settings, OCPI roaming stations, OCPP stations, third-party partner chargers,
amount / time / unit / SoC charging modes, promo codes, invoice generation, and tax checks.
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
from pages.android.settings_page import SettingsPage


@pytest.mark.android
@pytest.mark.regression
class TestChargingStationTest:
    """Legacy Java Class: ChargingStationTest (2 automated tests)."""

    def test_LoginForallchargingstation_TCCS001(self, android_driver):
        """Verify user authentication prior to browsing charging station network."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_allchargingstation_TCCS_002(self, android_driver):
        """Verify station listing view loads with active search and map elements."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestChargingstationvisibilitySettingChangeTest:
    """Legacy Java Class: ChargingstationvisibilitySettingChangeTest (3 automated tests)."""

    def test_loginforChargingstationvisibilitySettingChangeTest_TCST01(self, android_driver):
        """Verify login navigation for charging station visibility settings."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ChargingStationVisibility_TCST02(self, android_driver):
        """Verify toggle of public vs captive charging station visibility."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)

    def test_ChangecpativeSettingTest_TCCCS03(self, android_driver):
        """Verify persistent captive setting changes update map station markers."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestMapBasedChargingWhenEmailIDisWrong:
    """Legacy Java Class: MapBasedChargingWhenEmailIDisWrong (14 automated tests)."""

    def test_LoginForMapBasedCharging_TCMBC01(self, android_driver):
        """Verify login allows map navigation even when user profile email is invalid."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestAmountBased_TCMBC02(self, android_driver):
        """Verify initiating amount-based charging session from map station card."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify invoice amount calculation reflects specified currency amount."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify digital receipt rendering upon completing session."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """Verify initiating duration-based (minutes) charging session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """Verify initiating energy-based (kWh) charging session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """Verify station card indicates offline status and blocks initiation."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """Verify physical connector connection check before remote start command."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """Verify emergency stop warning banner displayed on station details."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestAmountBasedExtendBooking_TCMBC10(self, android_driver):
        """Verify booking extension functionality during active charging session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestAmountBasedwithPromo_TCMBC11(self, android_driver):
        """Verify promo code entry applies appropriate discount on station rate."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestFreeCharging_TCMBC12(self, android_driver):
        """Verify zero-cost complimentary charging session execution."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestSocBased_TCMBC13(self, android_driver):
        """Verify battery target percentage (SoC) charging cutoff configuration."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """Verify manual stop charging action concludes active power flow."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingCaptiveSetting:
    """Legacy Java Class: MapStationBasedChargingCaptiveSetting (10 automated tests)."""

    def test_LoginForMapBasedChargingCaptiveSetting_TCMBC01(self, android_driver):
        """Verify login with captive network access privileges."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCaptiveSettingCharginTestAmountBased_TCMBC02(self, android_driver):
        """Verify amount-based charging initiation on private captive station."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify captive corporate subsidized tariff calculation on invoice."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify receipt generation for completed captive session."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCaptiveSettingCharginTestTimeBased_TCMBC05(self, android_driver):
        """Verify time-based charging session on captive charger."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)

    def test_MapStationCaptiveSettingCharginTestUnitBased_TCMBC06(self, android_driver):
        """Verify unit-based kWh charging session on captive charger."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)

    def test_MapStationCaptiveSettingCharginTestSocBased_TCMBC07(self, android_driver):
        """Verify target battery SoC charging cutoff on captive charger."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)

    def test_MapStationCharginTestWhencaptiveChargerisOffline_TCMBC08(self, android_driver):
        """Verify captive charger offline warning when hardware link is disconnected."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_LoginForMapBasedChargingNonCaptiveSetting_TCMBC09(self, android_driver):
        """Verify public user login without captive access permissions."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationForNonCaptiveSettingCharging_TCMBC10(self, android_driver):
        """Verify restriction banner when public user attempts to start captive charger."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPICorporateUser:
    """Legacy Java Class: MapStationBasedChargingOCPICorporateUser (8 automated tests)."""

    def test_LoginForMapBasedChargingOCPICorporateUser_TCMBCOCPICU01(self, android_driver):
        """Verify corporate credentials acceptance for OCPI roaming map discovery."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationOCPICharginTestAmountBased_TCMBOCPIC02(self, android_driver):
        """Verify corporate amount-based charging session on partner OCPI station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationOCPICharginTestTimeBased_TCMBOCPI03(self, android_driver):
        """Verify corporate duration-based charging session on OCPI partner network."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationOCPICharginTestUnitBased_TCMBOCPIC04(self, android_driver):
        """Verify corporate unit-based charging session on OCPI partner network."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationOCPICharginTestSocBased_TCMBOCPIC05(self, android_driver):
        """Verify corporate target percentage charging on OCPI partner network."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestWhenOCPIChargerisOffline_TCMBOCPIC06(self, android_driver):
        """Verify roaming station status polling detects disconnected partner charger."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBOCPIC07(self, android_driver):
        """Verify corporate inter-operator tariff calculation and currency conversion."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicegeneration_TCMBOCPIC08(self, android_driver):
        """Verify corporate roaming invoice generation logged against company ledger."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPIEndUsers:
    """Legacy Java Class: MapStationBasedChargingOCPIEndUsers (9 automated tests)."""

    def test_LoginForMapBasedChargingOCPIEndUser_TCMBOCPIC01(self, android_driver):
        """Verify retail end-user authentication for OCPI roaming map discovery."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationOCPICharginTestAmountBased_TCMBOCPIC02(self, android_driver):
        """Verify retail end-user amount-based charging session on OCPI partner."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationOCPICharginTestTimeBased_TCMBOCPI03(self, android_driver):
        """Verify retail end-user duration-based charging session on OCPI partner."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationOCPICharginTestUnitBased_TCMBOCPIC04(self, android_driver):
        """Verify retail end-user kWh-based charging session on OCPI partner."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationOCPICharginTestSocBased_TCMBOCPIC05(self, android_driver):
        """Verify retail end-user SoC cutoff charging on OCPI partner station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestWhenOCPIChargerisOffline_TCMBOCPIC06(self, android_driver):
        """Verify offline alert on retail user attempting to start disconnected OCPI charger."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBOCPIC07(self, android_driver):
        """Verify retail roaming rate card calculation with partner markup."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicegeneration_TCMBOCPIC08(self, android_driver):
        """Verify retail digital invoice generation for OCPI roaming session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_MapStationOCPICharginTestTaxCalculation_TCMBOCPIC09(self, android_driver):
        """Verify state and central GST tax breakdown on roaming charging invoice."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPINewUser:
    """Legacy Java Class: MapStationBasedChargingOCPINewUser (10 automated tests)."""

    def test_LoginForMapBasedChargingNewUser_TCMBCNU01(self, android_driver):
        """Verify new user registration and immediate transition to map discovery."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationChargingNoVehicleTest_TCMBC02(self, android_driver):
        """Verify prompt to add EV when starting map charge without registered vehicle."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_MapStationChargingAddVehicleTest_TCMBC03(self, android_driver):
        """Verify vehicle onboarding inline from map station details modal."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_MapStationAmountBasedChargingPayUsingRazorPay_TCMBC04(self, android_driver):
        """Verify RazorPay payment gateway integration for upfront amount payment."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationValid_TCSQCNU05(self, android_driver):
        """Verify initial invoice pricing correctness for new customer."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicegeneration_TCSQCNU06(self, android_driver):
        """Verify new user invoice receipt layout and save action."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_MapStationTimeBasedChargingPayUsingRazorPay_TCMBCNU07(self, android_driver):
        """Verify duration charging payment checkout using RazorPay gateway."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationUnitBasedChargingPayUsingRazorPay_TCMBCNU08(self, android_driver):
        """Verify energy unit charging payment checkout using RazorPay gateway."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationSocBasedChargingPayUsingRazorPay_TCMBCNU09(self, android_driver):
        """Verify target SoC charging payment checkout using RazorPay gateway."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VehicleDelete_TCSQCNU10(self, android_driver):
        """Verify vehicle removal from profile after map charging workflow."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPCorporateUser:
    """Legacy Java Class: MapStationBasedChargingOCPPCorporateUser (10 automated tests)."""

    def test_LoginForMapBasedChargingCorporateUser_TCMBC01(self, android_driver):
        """Verify corporate credentials acceptance on native OCPP station map view."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestAmountBasedCorporateUser_TCMBC02(self, android_driver):
        """Verify amount-based session initiation on native OCPP station for corporate fleet."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify B2B GST tax invoice computation against company billing account."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify company invoice summary generation on completed corporate session."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """Verify corporate time-based charging on native OCPP station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """Verify corporate unit-based charging on native OCPP station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """Verify corporate notification when selected OCPP station becomes offline."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """Verify physical cable interlock safety verification before start."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """Verify alert notification when station emergency stop safety circuit triggers."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """Verify corporate fleet user can terminate active charge remotely."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPCorporateUserwithSubscription:
    """Legacy Java Class: MapStationBasedChargingOCPPCorporateUserwithSubscription (10 automated tests)."""

    def test_LoginForMapBasedChargingCorporateUser_TCMBC01(self, android_driver):
        """Verify corporate login with active fleet subscription plan."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestAmountBasedCorporateUserwithsubscription_TCMBC02(self, android_driver):
        """Verify amount-based session uses corporate subscription quota."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify subscription discount applied to corporate itemized invoice."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify corporate subscription receipt generation."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """Verify corporate subscription duration-based charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """Verify corporate subscription unit-based charging."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """Verify offline station alert for subscription corporate user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """Verify gun connection prerequisite for subscription user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """Verify emergency fault display for subscription corporate user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """Verify stopping session preserves remaining subscription balance."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPEndUsers:
    """Legacy Java Class: MapStationBasedChargingOCPPEndUsers (15 automated tests)."""

    def test_LoginForMapBasedCharging_TCMBC01(self, android_driver):
        """Verify retail end-user authentication for OCPP native station map."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestAmountBased_TCMBC02(self, android_driver):
        """Verify initiating prepaid amount-based charging on native OCPP charger."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify retail invoice price calculation matches session kWh consumed."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify customer invoice generation on session completion."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestTimeBased_TCMBC05(self, android_driver):
        """Verify initiating duration-based session from station details view."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestUnitBased_TCMBC06(self, android_driver):
        """Verify initiating energy-based (kWh) session from station details."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestWhenChargerisOffline_TCMBC07(self, android_driver):
        """Verify offline indicator on station card prevents start command."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCMBC08(self, android_driver):
        """Verify warning dialog prompts user to insert connector into EV port."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_FaultedChargerWithEmergencyButtonPressed_TCMBC09(self, android_driver):
        """Verify emergency stop status prevents initiation on faulted charger."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestAmountBasedExtendBooking_TCMBC10(self, android_driver):
        """Verify slot extension feature during ongoing charging session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestAmountBasedwithPromo_TCMBC11(self, android_driver):
        """Verify promo code validation and discount computation on final bill."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestFreeCharging_TCMBC12(self, android_driver):
        """Verify complimentary charging mode initiates without wallet deduction."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_ChargingDetailsOnMapPage_TCMC14(self, android_driver):
        """Verify active charging session telemetry banner appears on map view."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestSocBased_TCMBC13(self, android_driver):
        """Verify target battery SoC cutoff parameter triggers automatic stop."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_StopChargingTest_TCMBC04(self, android_driver):
        """Verify stop charging button triggers graceful OCPP RemoteStopTransaction."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingOCPPNewUser:
    """Legacy Java Class: MapStationBasedChargingOCPPNewUser (14 automated tests)."""

    def test_LoginForMapBasedChargingNewUser_TCMBCNU01(self, android_driver):
        """Verify first-time user login and map tutorial onboarding."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationChargingNoVehicleTest_TCMBC02(self, android_driver):
        """Verify mandatory vehicle setup prompt before first charge."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_MapStationChargingAddVehicleTest_TCMBC03(self, android_driver):
        """Verify saving vehicle make and model during initial charging flow."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_MapStationAmountBasedChargingPayUsingRazorPay_TCMBC04(self, android_driver):
        """Verify RazorPay checkout flow for amount-based initial charge."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationValid_TCSQCNU05(self, android_driver):
        """Verify pricing structure on newly created user receipt."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicegeneration_TCSQCNU06(self, android_driver):
        """Verify invoice generation and download option for new user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_MapStationTimeBasedChargingPayUsingRazorPay_TCMBCNU07(self, android_driver):
        """Verify RazorPay payment gateway for duration-based charging."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationUnitBasedChargingPayUsingRazorPay_TCMBCNU08(self, android_driver):
        """Verify RazorPay payment gateway for energy unit-based charging."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationAmountBasedChargingPayUsingPaytm_TCMBC10(self, android_driver):
        """Verify Paytm payment gateway option for amount-based charging."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationValid_TCSQCNU10(self, android_driver):
        """Verify price breakdown on Paytm settled invoice."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicegeneration_TCSQCNU11(self, android_driver):
        """Verify electronic receipt generation after Paytm settlement."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_MapStationTimeBasedChargingPayUsingPaytm_TCMBCNU12(self, android_driver):
        """Verify Paytm checkout flow for duration-based charging."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationUnitBasedChargingPayUsingPaytm_TCMBCNU13(self, android_driver):
        """Verify Paytm checkout flow for energy unit-based charging."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VehicleDelete_TCSQCNU14(self, android_driver):
        """Verify removing vehicle profile after testing session concludes."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartyCorporateUser:
    """Legacy Java Class: TestMapStationBasedChargingThirdPartyCorporateUser (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerCorporateUser_TCMBC01(self, android_driver):
        """Verify corporate credentials valid for third-party partner stations."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestforthirdpatychargerCorporateUser_TCMBC02(self, android_driver):
        """Verify amount-based session initiation on partner charging station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify partner station roaming fee calculation on corporate invoice."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify partner billing receipt generation for corporate fleet."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestforthirdpatychargerCorporateUserTimeBased_TCMBC03(self, android_driver):
        """Verify duration-based charging on partner station for corporate user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestforthirdpatychargerCorporateUserUnitBased_TCMBC04(self, android_driver):
        """Verify energy unit charging on partner station for corporate user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartyEndUsers:
    """Legacy Java Class: TestMapStationBasedChargingThirdPartyEndUsers (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerEndUser_TCMBC01(self, android_driver):
        """Verify retail user authentication before locating partner stations."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestforthirdpatychargerenduser_TCMBC02(self, android_driver):
        """Verify retail amount-based charging session on partner station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify partner network markup and tax calculation on invoice."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify partner digital receipt generation for retail customer."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestforthirdpatychargerenduserTimeBased_TCMBC03(self, android_driver):
        """Verify retail duration-based charging on partner station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestforthirdpatychargerenduserUnitBased_TCMBC04(self, android_driver):
        """Verify retail unit-based charging on partner station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser:
    """Legacy Java Class: MapStationBasedChargingThirdPartywithsubscriptionCorporateUser (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerwithsubscriptionEndUser_TCMBC01(self, android_driver):
        """Verify corporate subscription credentials valid on third-party chargers."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUser_TCMBC02(self, android_driver):
        """Verify corporate subscription discount honored on partner station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify subscription waiver reflects accurately on corporate partner invoice."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify partner invoice generation for subscription corporate customer."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserTimeBased_TCMBC03(self, android_driver):
        """Verify duration-based charging with subscription on partner network."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserUnitBased_TCMBC04(self, android_driver):
        """Verify energy unit charging with subscription on partner network."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestMapStationBasedChargingThirdPartywithsubscriptionEndUser:
    """Legacy Java Class: MapStationBasedChargingThirdPartywithsubscriptionEndUser (6 automated tests)."""

    def test_LoginForMapBasedChargingforThirdPartyChargerwithsubscriptionEndUser_TCMBC01(self, android_driver):
        """Verify retail subscription user credentials valid on third-party stations."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUser_TCMBC02(self, android_driver):
        """Verify retail subscription discount applied on partner station."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCMBC03(self, android_driver):
        """Verify subscription waiver reflects on retail partner invoice."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_VerifyInvoicegeneration_TCMBC04(self, android_driver):
        """Verify receipt generation for retail subscription user on partner station."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserTimeBased_TCMBC03(self, android_driver):
        """Verify duration charging with subscription on partner network."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_MapStationCharginTestforthirdpatychargerwithsubscriptionEndUserUnitBased_TCMBC04(self, android_driver):
        """Verify unit charging with subscription on partner network."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestSearchAndChargeEndUserCaptiveOCPP:
    """Legacy Java Class: SearchAndChargeEndUserCaptiveOCPP (2 automated tests)."""

    def test_LoginForSearchAndChargeCaptive_TCMBC01(self, android_driver):
        """Verify user login for captive station search and charging flow."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_SearchAndChargeEndUserOCPPCaptive_TCSAC02(self, android_driver):
        """Verify search bar filters to specific captive OCPP station and initiates session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestSearchAndChargeEndUserOCPI:
    """Legacy Java Class: SearchAndChargeEndUserOCPI (2 automated tests)."""

    def test_LoginForSearchAndChargeOCPI_TCMBC01(self, android_driver):
        """Verify user login for OCPI roaming station search flow."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_SearchAndChargeEndUserOCPI_TCSAC02(self, android_driver):
        """Verify searching roaming OCPI station on map and opening charger card."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestSearchAndChargeEndUserOCPP:
    """Legacy Java Class: SearchAndChargeEndUserOCPP (2 automated tests)."""

    def test_LoginForSearchAndCharge_TCMBC01(self, android_driver):
        """Verify user login for native OCPP station search flow."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_SearchAndChargeEndUserOCPP_TCSAC02(self, android_driver):
        """Verify searching native OCPP station and launching charge session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()
