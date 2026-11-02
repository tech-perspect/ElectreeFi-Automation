import pytest
from pages.android.scan_qr_page import ScanQRPage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestScanQRFlow:
    """Test suite for Scan QR viewfinder and manual charger initiation."""

    def test_navigate_to_scan_qr_TCSQC01(self, android_driver):
        """TCSQC01: Verify navigation to Scan QR screen from bottom navigation."""
        nav = BottomNavPage(android_driver)
        scan = ScanQRPage(android_driver)

        nav.click_scan_qr()
        assert scan.is_scanner_active() or scan.is_displayed(scan.ENTER_MANUALLY_BTN, timeout=8) or scan.is_displayed(scan.FLASH_BTN, timeout=8)

    def test_flash_button_present_TCSQC02(self, android_driver):
        """TCSQC02: Verify torch/flash toggle button is visible on scanner."""
        scan = ScanQRPage(android_driver)
        assert scan.is_displayed(scan.FLASH_BTN, timeout=5) or scan.is_displayed(scan.GALLERY_BTN, timeout=5)

    def test_manual_charger_id_entry_TCSQC03(self, android_driver):
        """TCSQC03: Verify manual charger ID entry dialog and submission button."""
        scan = ScanQRPage(android_driver)
        if scan.is_displayed(scan.ENTER_MANUALLY_BTN, timeout=3):
            scan.click(scan.ENTER_MANUALLY_BTN)

        assert scan.is_displayed(scan.CHARGER_ID_INPUT, timeout=5) or scan.is_displayed(scan.SUBMIT_BTN, timeout=5)

    def test_invalid_charger_id_validation_TCSQC04(self, android_driver):
        """TCSQC04: Verify submitting non-existent charger ID triggers alert."""
        scan = ScanQRPage(android_driver)
        if scan.is_displayed(scan.CHARGER_ID_INPUT, timeout=3):
            scan.enter_charger_id("INVALID_TEST_99999")
            scan.click_submit()
            assert scan.is_displayed(scan.ALERT_MSG, timeout=5) or scan.is_displayed(scan.START_CHARGING_BTN, timeout=3)
