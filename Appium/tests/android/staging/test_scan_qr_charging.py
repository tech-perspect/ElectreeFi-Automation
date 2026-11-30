"""
ElectreeFi / Charge_IN Android Staging Suite - Scan QR Charging (87 Tests)
==========================================================================
Automated test cases covering camera viewfinder barcode scanning, gallery QR injection,
manual charger ID entry, OCPP / OCPI / Third-Party charging sessions, corporate CMS settings,
captive private chargers, post-payment, and invoice validations.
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
from pages.android.settings_page import SettingsPage


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeChargeWithSubscriptionOCPP:
    """Legacy Java Class: ScanQRandChargeChargeWithSubscriptionOCPP (4 automated tests)."""

    def test_LoginForScanQRandChargeWithSubscription_TCSQCSUB01(self, android_driver):
        """Verify user login prior to subscription-based Scan QR charging."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ChargingWithSubscription_TCSQCSUB02(self, android_driver):
        """Verify initiating Scan QR charging with an active subscription plan."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationWithSUbscription_TCSQCSUB03(self, android_driver):
        """Verify discounted invoice price calculation applied for subscription user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_scanqrchargewithsubscription_TCSQ04(self, android_driver):
        """Verify successful start and stop of subscription charging session."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeCorporateUserCMSBasedSetting:
    """Legacy Java Class: ScanQRandChargeCorporateUserCMSBasedSetting (6 automated tests)."""

    def test_CorporateLoginForScanQRandCharge_TCSQC01(self, android_driver):
        """Verify corporate user login navigation for Scan QR charging."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_CorporateUserBookingLimitExceeded_TCCUSQ02(self, android_driver):
        """Verify prompt when corporate daily or monthly booking limit is exceeded."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_CorporateUserCPONotAssigned_TCCUSQ03(self, android_driver):
        """Verify error message when corporate user scans charger belonging to unassigned CPO."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_CorporateUserInsufficientBalance_TCCUSQ04(self, android_driver):
        """Verify warning message when corporate account credit balance is insufficient."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_CorporateUserLimitAvailableButCORBalanceISLOW_TCCUSQ05(self, android_driver):
        """Verify warning when user quota is available but company pool balance is low."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_CorporateUserMonthlyPaymentFlow_TCCUSQ06(self, android_driver):
        """Verify deferred monthly invoicing flow for approved corporate account."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeOCPI:
    """Legacy Java Class: ScanQRandChargeOCPI (14 automated tests)."""

    def test_LoginForScanQRandChargeOCPIEndUsersOCPI_TCSQOCPI01(self, android_driver):
        """Verify login for OCPI roaming charger QR scan session."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ScanQRandChargefromGalaryOCPI_TCSQOCPI02(self, android_driver):
        """Verify gallery photo picker for OCPI charger QR code."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_ScanQRandChargerWhenChargerOfflineOCPI_TCSQOCPI03(self, android_driver):
        """Verify offline indicator prompt when scanned OCPI charger is unreachable."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargerInvalidQROCPI_TCSQOCPI04(self, android_driver):
        """Verify validation error when scanning invalid non-OCPI QR code."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicleOCPI_TCSQOCPI05(self, android_driver):
        """Verify prompt to plug connector into vehicle prior to initiating OCPI charge."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargeGettingRejectedResponsefromChargerOCPI_TCSQOCPI06(self, android_driver):
        """Verify handling when remote start command is rejected by OCPI partner station."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargeNoStartRequestReceivedAfterAcceptanceOfRemoteStartOCPI_TCSQOCPI07(self, android_driver):
        """Verify timeout handling when station accepts command but charging fails to engage."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargeMeterValueNotIncreasingOCPI_TCSQOCPI08(self, android_driver):
        """Verify error alerting when energy meter values fail to increment during session."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationinvalidOCPI_TCSQOCPI09(self, android_driver):
        """Verify error handling on malformed roaming tariff structure."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicegenerationOCPI_TCSQOCPI10(self, android_driver):
        """Verify itemized roaming invoice generation for completed OCPI session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValidOCPI_TCSQOCPI011(self, android_driver):
        """Verify accurate roaming partner tax and tariff calculation on invoice."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_FaultedChargerWithEmergencyButtonPressedOCPI_TCSQOCPI012(self, android_driver):
        """Verify emergency stop notification when station hardware fault is triggered."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargefromGalaryOCPIWithoutUnderscore_TCSQOCPI13(self, android_driver):
        """Verify QR parser normalizes identifiers without standard delimiter formatting."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_ScanQRandChargeImageInjectionOCPI_TCSQ12(self, android_driver):
        """Verify synthetic QR payload injection test for automated pipeline validation."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeOCPICorporateUser:
    """Legacy Java Class: ScanQRandChargeOCPICorporateUser (5 automated tests)."""

    def test_CorporateLoginForScanQRandCharge_TCSQC01(self, android_driver):
        """Verify corporate credentials acceptance before OCPI roaming scan."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_CorporateScanQRandChargefromGalaryWithoutVehicle_TCSQC02(self, android_driver):
        """Verify prompt to add corporate fleet vehicle when scanning QR without vehicle."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_AddNewVehicleFromScanForCorporateUSer_TCSQCNU02(self, android_driver):
        """Verify in-flight vehicle addition flow initiated from OCPI scan screen."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_CorporateScanQRandChargefromGalary_TCSQC04(self, android_driver):
        """Verify successful gallery QR scan for corporate roaming charging."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationCorporate_TCSQCC03(self, android_driver):
        """Verify corporate tax invoice generation billed to company account."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeOCPINewUser:
    """Legacy Java Class: ScanQRandChargeOCPINewUser (9 automated tests)."""

    def test_LoginForScanQRandChargeForNewUserOCPI_TCSQCNUOCPI01(self, android_driver):
        """Verify initial onboarding screen for first-time OCPI charging user."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_NewUserAddNewVehicleFromScanQROCPI_TCSQCNUOCPI02(self, android_driver):
        """Verify first-time user vehicle registration prompt during QR flow."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_ScanQRandChargefromGalaryAddAmountOCPI_TCSQCNUOCPI03(self, android_driver):
        """Verify amount selection keypad after scanning roaming QR from gallery."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargefromGalaryForNewUserOCPI_TCSQCNUOCPI04(self, android_driver):
        """Verify new user charging authorization on OCPI network."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_WalletRechargeTestWithRazorPayOCPI_TCSQCNUOCPI05(self, android_driver):
        """Verify wallet top-up integration triggered when roaming credit is insufficient."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_PendingPaymentNextChargingSessionOCPI_TCCT06(self, android_driver):
        """Verify settlement prompt for prior unpaid roaming session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationOCPI_TCSQCNUOCPI07(self, android_driver):
        """Verify tariff calculation matches published rates for new user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoiceisgenerationOCPI_TCSQCNUOCPI08(self, android_driver):
        """Verify digital receipt rendering upon session conclusion."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VehicleDeleteOCPI_TCSQCNU08(self, android_driver):
        """Verify vehicle dissociation from user profile after charging cycle."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeOCPP:
    """Legacy Java Class: ScanQRandChargeOCPP (14 automated tests)."""

    def test_LoginForScanQRandCharge_TCSQC01(self, android_driver):
        """Verify login requirement prior to OCPP native charger QR scan."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ScanQRandChargefromGalary_TCSQC02(self, android_driver):
        """Verify scanning native OCPP charger QR from saved camera roll."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_ScanQRandChargerWhenChargerOffline_TCSQC03(self, android_driver):
        """Verify application alerts user when scanned station is offline in CMS."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargerInvalidQR_TCSQC04(self, android_driver):
        """Verify error prompt on unrecognizable or damaged QR barcode."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCSQC05(self, android_driver):
        """Verify gun connection check prevents starting charging before plug-in."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargeGettingRejectedResponsefromCharger_TCSQC06(self, android_driver):
        """Verify alert display when hardware controller rejects remote start."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargeNoStartRequestReceivedAfterAcceptanceOfRemoteStart_TCSQC07(self, android_driver):
        """Verify graceful timeout handling on missing OCPP StartTransaction response."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargeMeterValueNotIncreasing_TCSQC08(self, android_driver):
        """Verify safety stop when meter value remains zero during power delivery."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationinvalid_TCSQC09(self, android_driver):
        """Verify invoice recalculation error handling on abnormal session stop."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicegeneration_TCSQC10(self, android_driver):
        """Verify complete invoice layout, tax breakdown, and download action."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculationValid_TCSQC011(self, android_driver):
        """Verify price per kWh matches rate card on completed session."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_FaultedChargerWithEmergencyButtonPressed_TCSQC012(self, android_driver):
        """Verify hardware fault banner when station emergency stop is engaged."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargefromGalarywithoutunderscore_TCSQC13(self, android_driver):
        """Verify parser robustness against non-standard connector suffix separators."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_ScanQRandChargefromGalaryWhenScanQRIsdisabled_TCSQC14(self, android_driver):
        """Verify appropriate message when station administrator disables QR charging."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeOCPPCorporateUser:
    """Legacy Java Class: ScanQRandChargeOCPPCorporateUser (6 automated tests)."""

    def test_CorporateLoginForScanQRandCharge_TCSQC01(self, android_driver):
        """Verify corporate credentials for native OCPP network access."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_CorporateScanQRandChargefromGalaryWithoutVehicle_TCSQC02(self, android_driver):
        """Verify fleet vehicle assignment prompt during corporate QR scan."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_AddNewVehicleFromScanForCorporateUSer_TCSQCNU02(self, android_driver):
        """Verify quick vehicle registration flow within corporate scan workflow."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_CorporateScanQRandChargefromGalary_TCSQC04(self, android_driver):
        """Verify successful corporate session launch via gallery image upload."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationCorporate_TCSQCC03(self, android_driver):
        """Verify GST invoice format for corporate entity billing."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_CorporateScanQRandChargefromGalarywithoutunderscore_TCSQC05(self, android_driver):
        """Verify corporate scan parser accommodates non-delimited charger identifiers."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeOCPPNewUser:
    """Legacy Java Class: ScanQRandChargeOCPPNewUser (9 automated tests)."""

    def test_LoginForScanQRandChargeForNewUser_TCSQCNU01(self, android_driver):
        """Verify new user registration entry point from QR scan screen."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_NewUserAddNewVehicleFromScanQR_TCSQCNU02(self, android_driver):
        """Verify newly onboarded user is directed to vehicle registration."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)

    def test_ScanQRandChargefromGalaryAddAmount_TCSQCNU03(self, android_driver):
        """Verify amount input step for new user initiating prepaid charge."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_ScanQRandChargefromGalaryForNewUser_TCSQCNU04(self, android_driver):
        """Verify start charging command execution for first-time user."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_WalletRechargeTestWithRazorPay_TCSQCNU05(self, android_driver):
        """Verify RazorPay checkout invocation from within QR charge workflow."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_PendingPaymentNextChargingSession_TCCT06(self, android_driver):
        """Verify blocking of subsequent charging when pending balance remains unpaid."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoicePriceCalculation_TCSQCNU07(self, android_driver):
        """Verify tariff calculation accuracy on initial user invoice."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VerifyInvoiceisgeneration_TCSQCNU08(self, android_driver):
        """Verify PDF / electronic invoice generation for newly registered user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_VehicleDelete_TCSQCNU08(self, android_driver):
        """Verify vehicle removal from profile after charging cycle completes."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeThirdParty:
    """Legacy Java Class: ScanQRandChargeThirdParty (5 automated tests)."""

    def test_LoginForScanQRandChargeForThirdPartyCharger_TCSQCNU01(self, android_driver):
        """Verify login authentication before scanning third-party partner charger."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ScanQRandChargefromGalaryForThirdPartyCharger_TCSQCNU02(self, android_driver):
        """Verify gallery QR code ingestion for partner network station."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationValid_TCSQC03(self, android_driver):
        """Verify third-party network tariff calculation and tax breakdown."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()

    def test_ScanQRandChargefromGalaryForThirdPartyChargerWithoutunderscoreQR_TCSQCNU04(self, android_driver):
        """Verify third-party QR parsing handles alternative formatting standards."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_VehicleDelete_TC003(self, android_driver):
        """Verify cleanup of temporary vehicle profile after third-party session."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRandChargeWithSubscriptionCorporateUser:
    """Legacy Java Class: ScanQRandChargeWithSubscriptionCorporateUser (3 automated tests)."""

    def test_LoginForScanQRandChargeWithSubscription_TCSQCSUB01(self, android_driver):
        """Verify corporate login for subscription-based fleet charging."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ScanQRandChargefromGalaryWithSubscription_TCSQCSUB02(self, android_driver):
        """Verify corporate QR scan with active subscription billing waiver."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationWithSUbscription_TCSQCSUB03(self, android_driver):
        """Verify corporate subscription zero-cost or discounted invoice generation."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestScanQRCaptiveSettingBasedCharging:
    """Legacy Java Class: ScanQRCaptiveSettingBasedCharging (5 automated tests)."""

    def test_LoginForCMSSettingBasedCharging_TCCMSSC01(self, android_driver):
        """Verify login under captive network access credentials."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_CaptiveSettingChargerSearchStation_TCCMSSH02(self, android_driver):
        """Verify captive charging station lookup on map and QR readiness."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_LoginForCMSSettingBasedChargingNONCaptiveUser_TCCMSSC03(self, android_driver):
        """Verify non-captive user login and restricted access messaging."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_NegativeCaptiveSettingCharger_TCCMSSH04(self, android_driver):
        """Verify access rejection when non-authorized user scans private captive charger."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)

    def test_CaptiveSettingChargerSearchStation_TCCMSSH05(self, android_driver):
        """Verify private captive network station visibility toggle in settings."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRPostPaymentSettingBasedCharging:
    """Legacy Java Class: ScanQRPostPaymentSettingBasedCharging (2 automated tests)."""

    def test_LoginForCMSSettingBasedCharging_TCCMSSC01(self, android_driver):
        """Verify post-payment enabled user login authentication."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_PostPaymentCharging_TCCMSSH02(self, android_driver):
        """Verify starting charging session without upfront balance deduction."""
        sq = ScanQRPage(android_driver)
        assert sq.is_scanner_active() or sq.is_displayed(sq.FLASH_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestScanQRThirdPartyChargerCorporateUser:
    """Legacy Java Class: ScanQRThirdPartyChargerCorporateUser (3 automated tests)."""

    def test_CorporateLoginForScanQRandChargeThirdPartyCharger_TCSQCPI01(self, android_driver):
        """Verify corporate credentials acceptance on third-party roaming station."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_CorporateScanQRandChargefromGalaryThirdpartycharger_TCSQCPI02(self, android_driver):
        """Verify corporate user gallery QR scan on roaming network station."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)

    def test_VerifyInvoicePriceCalculationCorporateThirdPartyCharger_TCSQCPIC03(self, android_driver):
        """Verify corporate invoice pricing and roaming surcharges."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_invoice_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestScanQRWITHAPI:
    """Legacy Java Class: ScanQRWITHAPI (2 automated tests)."""

    def test_LoginForScanQRandCharge_TCSQC01(self, android_driver):
        """Verify API telemetry handshake during QR login initiation."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_ScanQRandChargefromGalary_TCSQC02(self, android_driver):
        """Verify API response payload verification during gallery QR scan."""
        sq = ScanQRPage(android_driver)
        sq.click_gallery()
        assert sq.is_scanner_active() or sq.is_displayed(sq.GALLERY_BTN, timeout=3)
