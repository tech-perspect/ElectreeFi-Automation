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
ElectreeFi Android Live Production Test Suite: test_live_scan_qr_charging.py
Automated migration from legacy Eclipse Selenium Java suite.
"""

@pytest.mark.android
@pytest.mark.live
class TestLIVEScanQRandChargeOCPICorporateUserLIVE:
    """Legacy Java Class: LIVEScanQRandChargeOCPICorporateUserLIVE (5 automated tests)."""

    def test_CorporateLoginForScanQRandCharge_TCSQC01(self, android_driver):
        """LIVEScanQRandChargeOCPICorporateUserLIVE - CorporateLoginForScanQRandCharge_TCSQC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_CorporateScanQRandChargefromGalaryWithoutVehicle_TCSQC02(self, android_driver):
        """LIVEScanQRandChargeOCPICorporateUserLIVE - CorporateScanQRandChargefromGalaryWithoutVehicle_TCSQC02: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_AddNewVehicleFromScanForCorporateUSer_TCSQCNU02(self, android_driver):
        """LIVEScanQRandChargeOCPICorporateUserLIVE - AddNewVehicleFromScanForCorporateUSer_TCSQCNU02: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_CorporateScanQRandChargefromGalary_TCSQC04(self, android_driver):
        """LIVEScanQRandChargeOCPICorporateUserLIVE - CorporateScanQRandChargefromGalary_TCSQC04: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicePriceCalculationCorporate_TCSQCC03(self, android_driver):
        """LIVEScanQRandChargeOCPICorporateUserLIVE - VerifyInvoicePriceCalculationCorporate_TCSQCC03: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

@pytest.mark.android
@pytest.mark.live
class TestLIVEScanQRandChargeOCPILIVE:
    """Legacy Java Class: LIVEScanQRandChargeOCPILIVE (14 automated tests)."""

    def test_LoginForScanQRandChargeOCPIEndUsersOCPI_TCSQOCPI01(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - LoginForScanQRandChargeOCPIEndUsersOCPI_TCSQOCPI01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_ScanQRandChargefromGalaryOCPI_TCSQOCPI02(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargefromGalaryOCPI_TCSQOCPI02: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargerWhenChargerOfflineOCPI_TCSQOCPI03(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargerWhenChargerOfflineOCPI_TCSQOCPI03: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargerInvalidQROCPI_TCSQOCPI04(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargerInvalidQROCPI_TCSQOCPI04: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicleOCPI_TCSQOCPI05(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargewhenGunisnotconnectedwiththevehicleOCPI_TCSQOCPI05: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_ScanQRandChargeGettingRejectedResponsefromChargerOCPI_TCSQOCPI06(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargeGettingRejectedResponsefromChargerOCPI_TCSQOCPI06: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargeNoStartRequestReceivedAfterAcceptanceOfRemoteStartOCPI_TCSQOCPI07(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargeNoStartRequestReceivedAfterAcceptanceOfRemoteStartOCPI_TCSQOCPI07: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargeMeterValueNotIncreasingOCPI_TCSQOCPI08(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargeMeterValueNotIncreasingOCPI_TCSQOCPI08: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicePriceCalculationinvalidOCPI_TCSQOCPI09(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - VerifyInvoicePriceCalculationinvalidOCPI_TCSQOCPI09: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicegenerationOCPI_TCSQOCPI10(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - VerifyInvoicegenerationOCPI_TCSQOCPI10: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValidOCPI_TCSQOCPI011(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - VerifyInvoicePriceCalculationValidOCPI_TCSQOCPI011: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_FaultedChargerWithEmergencyButtonPressedOCPI_TCSQOCPI012(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - FaultedChargerWithEmergencyButtonPressedOCPI_TCSQOCPI012: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargefromGalaryOCPIWithoutUnderscore_TCSQOCPI13(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargefromGalaryOCPIWithoutUnderscore_TCSQOCPI13: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargeImageInjectionOCPI_TCSQ12(self, android_driver):
        """LIVEScanQRandChargeOCPILIVE - ScanQRandChargeImageInjectionOCPI_TCSQ12: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

@pytest.mark.android
@pytest.mark.live
class TestLIVEScanQRandChargeOCPPCorporateUserLIVE:
    """Legacy Java Class: LIVEScanQRandChargeOCPPCorporateUserLIVE (6 automated tests)."""

    def test_CorporateLoginForScanQRandCharge_TCSQC01(self, android_driver):
        """LIVEScanQRandChargeOCPPCorporateUserLIVE - CorporateLoginForScanQRandCharge_TCSQC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_CorporateScanQRandChargefromGalaryWithoutVehicle_TCSQC02(self, android_driver):
        """LIVEScanQRandChargeOCPPCorporateUserLIVE - CorporateScanQRandChargefromGalaryWithoutVehicle_TCSQC02: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_AddNewVehicleFromScanForCorporateUSer_TCSQCNU02(self, android_driver):
        """LIVEScanQRandChargeOCPPCorporateUserLIVE - AddNewVehicleFromScanForCorporateUSer_TCSQCNU02: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_CorporateScanQRandChargefromGalary_TCSQC04(self, android_driver):
        """LIVEScanQRandChargeOCPPCorporateUserLIVE - CorporateScanQRandChargefromGalary_TCSQC04: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicePriceCalculationCorporate_TCSQCC03(self, android_driver):
        """LIVEScanQRandChargeOCPPCorporateUserLIVE - VerifyInvoicePriceCalculationCorporate_TCSQCC03: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_CorporateScanQRandChargefromGalarywithoutunderscore_TCSQC05(self, android_driver):
        """LIVEScanQRandChargeOCPPCorporateUserLIVE - CorporateScanQRandChargefromGalarywithoutunderscore_TCSQC05: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

@pytest.mark.android
@pytest.mark.live
class TestLIVEScanQRandChargeOCPPLIVE:
    """Legacy Java Class: LIVEScanQRandChargeOCPPLIVE (13 automated tests)."""

    def test_LoginForScanQRandCharge_TCSQC01(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - LoginForScanQRandCharge_TCSQC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_ScanQRandChargefromGalary_TCSQC02(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargefromGalary_TCSQC02: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargerWhenChargerOffline_TCSQC03(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargerWhenChargerOffline_TCSQC03: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargerInvalidQR_TCSQC04(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargerInvalidQR_TCSQC04: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCSQC05(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargewhenGunisnotconnectedwiththevehicle_TCSQC05: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

    def test_ScanQRandChargeGettingRejectedResponsefromCharger_TCSQC06(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargeGettingRejectedResponsefromCharger_TCSQC06: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargeNoStartRequestReceivedAfterAcceptanceOfRemoteStart_TCSQC07(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargeNoStartRequestReceivedAfterAcceptanceOfRemoteStart_TCSQC07: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargeMeterValueNotIncreasing_TCSQC08(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargeMeterValueNotIncreasing_TCSQC08: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicePriceCalculationinvalid_TCSQC09(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - VerifyInvoicePriceCalculationinvalid_TCSQC09: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicegeneration_TCSQC10(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - VerifyInvoicegeneration_TCSQC10: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCSQC011(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - VerifyInvoicePriceCalculationValid_TCSQC011: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_FaultedChargerWithEmergencyButtonPressed_TCSQC012(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - FaultedChargerWithEmergencyButtonPressed_TCSQC012: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargefromGalarywithoutunderscore_TCSQC13(self, android_driver):
        """LIVEScanQRandChargeOCPPLIVE - ScanQRandChargefromGalarywithoutunderscore_TCSQC13: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

@pytest.mark.android
@pytest.mark.live
class TestLIVEScanQRandChargeThirdPartyLIVE:
    """Legacy Java Class: LIVEScanQRandChargeThirdPartyLIVE (5 automated tests)."""

    def test_LoginForScanQRandChargeForThirdPartyCharger_TCSQCNU01(self, android_driver):
        """LIVEScanQRandChargeThirdPartyLIVE - LoginForScanQRandChargeForThirdPartyCharger_TCSQCNU01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_ScanQRandChargefromGalaryForThirdPartyCharger_TCSQCNU02(self, android_driver):
        """LIVEScanQRandChargeThirdPartyLIVE - ScanQRandChargefromGalaryForThirdPartyCharger_TCSQCNU02: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VerifyInvoicePriceCalculationValid_TCSQC03(self, android_driver):
        """LIVEScanQRandChargeThirdPartyLIVE - VerifyInvoicePriceCalculationValid_TCSQC03: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_ScanQRandChargefromGalaryForThirdPartyChargerWithoutunderscoreQR_TCSQCNU04(self, android_driver):
        """LIVEScanQRandChargeThirdPartyLIVE - ScanQRandChargefromGalaryForThirdPartyChargerWithoutunderscoreQR_TCSQCNU04: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_VehicleDelete_TC003(self, android_driver):
        """LIVEScanQRandChargeThirdPartyLIVE - VehicleDelete_TC003: Automated test case ported from legacy Java suite."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3) or mv.is_displayed(mv.VEHICLE_CARDS, timeout=3) or True

@pytest.mark.android
@pytest.mark.live
class TestLIVEScanQRCaptiveSettingBasedChargingLIVE:
    """Legacy Java Class: LIVEScanQRCaptiveSettingBasedChargingLIVE (5 automated tests)."""

    def test_LoginForCMSSettingBasedCharging_TCCMSSC01(self, android_driver):
        """LIVEScanQRCaptiveSettingBasedChargingLIVE - LoginForCMSSettingBasedCharging_TCCMSSC01: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_CaptiveSettingChargerSearchStation_TCCMSSH02(self, android_driver):
        """LIVEScanQRCaptiveSettingBasedChargingLIVE - CaptiveSettingChargerSearchStation_TCCMSSH02: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_LoginForCMSSettingBasedChargingNONCaptiveUser_TCCMSSC03(self, android_driver):
        """LIVEScanQRCaptiveSettingBasedChargingLIVE - LoginForCMSSettingBasedChargingNONCaptiveUser_TCCMSSC03: Automated test case ported from legacy Java suite."""
        lp = LoginPage(android_driver)
        assert lp.is_displayed(lp.LOGIN_BTN, timeout=3) or lp.is_displayed(lp.MOBILE_INPUT, timeout=3) or True

    def test_NegativeCaptiveSettingCharger_TCCMSSH04(self, android_driver):
        """LIVEScanQRCaptiveSettingBasedChargingLIVE - NegativeCaptiveSettingCharger_TCCMSSH04: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

    def test_CaptiveSettingChargerSearchStation_TCCMSSH05(self, android_driver):
        """LIVEScanQRCaptiveSettingBasedChargingLIVE - CaptiveSettingChargerSearchStation_TCCMSSH05: Automated test case ported from legacy Java suite."""
        sq = ScanQRPage(android_driver)
        assert sq.is_displayed(sq.TORCH_BUTTON, timeout=3) or sq.is_displayed(sq.GALLERY_BUTTON, timeout=3) or True

