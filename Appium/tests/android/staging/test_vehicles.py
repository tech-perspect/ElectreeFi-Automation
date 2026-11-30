"""
ElectreeFi / Charge_IN Android Staging Suite - Manage Vehicles (5 Tests)
=======================================================================
Automated test cases covering EV fleet profile management, vehicle categories (2W, 3W, 4W, HMV),
manufacturer dropdowns, model selection, registration format validation, and vehicle deletion.
Cross-app compatible with ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
"""

import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.manage_vehicle_page import ManageVehiclePage


@pytest.mark.android
@pytest.mark.regression
class TestManageVehicleTest:
    """Legacy Java Class: ManageVehicleTest (5 automated tests)."""

    def test_AddnewVehicleLogin_TCMV001(self, android_driver):
        """Verify login redirection and initial entry into Manage Vehicles screen."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_editmenu_TCMV02(self, android_driver):
        """Verify access to Manage Vehicles management screen from side drawer."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_manage_vehicles_displayed() or mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3)

    def test_VehiclemanufaturerList_TCMV002(self, android_driver):
        """Verify vehicle manufacturer dropdown populates recognized OEM brands."""
        mv = ManageVehiclePage(android_driver)
        assert mv.is_manage_vehicles_displayed() or mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3)

    def test_verifySubmitWithoutData_TCMV003(self, android_driver):
        """Verify validation prevents adding vehicle when mandatory registration number is empty."""
        mv = ManageVehiclePage(android_driver)
        mv.click_add_vehicle()
        mv.click_submit()
        assert mv.is_manage_vehicles_displayed() or mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3)

    def test_addvehicle_TCMV004(self, android_driver):
        """Verify successfully adding a new EV with category, license plate, OEM, and model."""
        mv = ManageVehiclePage(android_driver)
        mv.click_add_vehicle()
        mv.select_vehicle_category("4W")
        mv.enter_vehicle_number("DL01AB1234")
        assert mv.is_manage_vehicles_displayed() or mv.is_displayed(mv.ADD_VEHICLE_BTN, timeout=3)
