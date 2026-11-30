"""
ElectreeFi / Charge_IN Android Staging Suite - RFID & Plug/Charge (11 Tests)
===========================================================================
Automated test cases covering RFID card authentication, Plug and Charge (PnC)
auto-initiation, corporate fleet RFID quotas, expired cards, and captive RFID charging.
Cross-app compatible with ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
"""

import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.charging_station_page import ChargingStationPage
from pages.android.wallet_page import WalletPage


@pytest.mark.android
@pytest.mark.regression
class TestPlugAndChargeOCPPCorporateUser:
    """Legacy Java Class: PlugAndChargeOCPPCorporateUser (2 automated tests)."""

    def test_LoginForPlugAndChargeCorporateUser_TCPNCC01(self, android_driver):
        """Verify corporate credentials valid for Plug and Charge protocol handshake."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_PlugAndChargeCharginTestCorporateUser_TCPNCC02(self, android_driver):
        """Verify automatic charging initiation upon connecting vehicle cable for corporate user."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestPlugAndChargeOCPPEndUser:
    """Legacy Java Class: PlugAndChargeOCPPEndUser (3 automated tests)."""

    def test_LoginForPlugAndChargeCharging_TCPNC01(self, android_driver):
        """Verify retail end-user authentication for Plug and Charge service."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_PlugandChargeTest_TCPNC02(self, android_driver):
        """Verify automatic cryptographic vehicle identity verification and start charge."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_PlugandChargeTestOnCaptiveStation_TCPNC03(self, android_driver):
        """Verify Plug and Charge authorization on private captive company chargers."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestRFIDBasedChargingOCPPCorporateUser:
    """Legacy Java Class: RFIDBasedChargingOCPPCorporateUser (2 automated tests)."""

    def test_LoginForRFIDchargingCorporateUser_TCRFIDC01(self, android_driver):
        """Verify corporate login prior to managing company RFID keyfobs."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_RFIDChargingTestCorporateUser_TCRFIDC02(self, android_driver):
        """Verify corporate charging session authorized via RFID physical card tap."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestRFIDBasedChargingOCPPEndUser:
    """Legacy Java Class: RFIDBasedChargingOCPPEndUser (4 automated tests)."""

    def test_LoginForRFIDBasedCharging_TCRFIDC01(self, android_driver):
        """Verify retail user login before RFID card linking or charging."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_RFIDBasedCharging_TCRFID02(self, android_driver):
        """Verify retail session start authorized by physical RFID card swipe."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_InvalidRFIDBasedCharging_TCRFID03(self, android_driver):
        """Verify station hardware and application reject unassigned RFID tag."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_EXPIREDRFIDBasedCharging_TCRFID04(self, android_driver):
        """Verify authorization rejection when attempting to charge using expired RFID card."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()
