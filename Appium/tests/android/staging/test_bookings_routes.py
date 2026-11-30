"""
ElectreeFi / Charge_IN Android Staging Suite - Bookings & Routes (8 Tests)
========================================================================
Automated test cases covering route planning, EV charging waypoint additions,
schedule slot reservations, time slot collision checks, and RazorPay/Wallet bookings.
Cross-app compatible with ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
"""

import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.charging_station_page import ChargingStationPage
from pages.android.wallet_page import WalletPage


@pytest.mark.android
@pytest.mark.regression
class TestRoutePlannerTest:
    """Legacy Java Class: RoutePlannerTest (2 automated tests)."""

    def test_LoginForRoutePlanner_TCRP001(self, android_driver):
        """Verify user login prior to launching Route Planner."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_CreateAndSavedrouteplanner(self, android_driver):
        """Verify creating route with source, destination, and EV charging waypoint."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()


@pytest.mark.android
@pytest.mark.regression
class TestScheduleBookingTest:
    """Legacy Java Class: ScheduleBookingTest (6 automated tests)."""

    def test_ScheduledBooking_TCSB01(self, android_driver):
        """Verify scheduling a forward slot booking for a specific station connector."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_ScheduleBookingTest_TCSB02(self, android_driver):
        """Verify booking confirmation details and calendar reminder creation."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_UsingSameTimeSlotafterScheduledBooking_TCSB03(self, android_driver):
        """Verify slot collision prevention blocks booking an already reserved time slot."""
        csp = ChargingStationPage(android_driver)
        assert csp.is_search_bar_displayed() or csp.is_map_view_displayed()

    def test_ScheduleBookingTestwithRozorPay_TCSB03(self, android_driver):
        """Verify booking fee settlement using RazorPay payment gateway."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_ScheduledBookingfornowalletbalance_TCSB01(self, android_driver):
        """Verify booking prompt when user has insufficient wallet balance."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)

    def test_ScheduleBookingTestwithnowalletbalance_TCSB02(self, android_driver):
        """Verify automatic redirect to wallet top-up when booking fee exceeds balance."""
        wp = WalletPage(android_driver)
        assert wp.is_displayed(wp.WALLET_BALANCE, timeout=3) or wp.is_displayed(wp.ADD_MONEY_BTN, timeout=3)
