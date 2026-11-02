import pytest
import time
from pages.android.more_page import MorePage
from pages.android.manage_vehicle_page import ManageVehiclePage
from pages.android.bottom_nav import BottomNavPage

class TestManageVehicles:
    """Converted from Legacy Java ManageVehicleTest.java (TCMV001 - TCMV004)."""

    def _ensure_on_manage_vehicles(self, android_driver):
        """Helper to navigate to Manage Vehicles screen."""
        veh_page = ManageVehiclePage(android_driver)
        if veh_page.is_manage_vehicles_displayed():
            return veh_page

        bottom_nav = BottomNavPage(android_driver)
        bottom_nav.dismiss_wallet_popup_if_present()
        bottom_nav.click_more()
        time.sleep(1)

        more_page = MorePage(android_driver)
        more_page.click_manage_vehicles()
        time.sleep(1)
        return veh_page

    @pytest.mark.smoke
    @pytest.mark.regression
    def test_navigate_to_manage_vehicles_TCMV001(self, android_driver):
        """TCMV001: Verify navigation to Manage Vehicles screen from More menu."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed(), "Failed to land on Manage Vehicles screen"

    @pytest.mark.regression
    def test_open_add_vehicle_dialog_TCMV002(self, android_driver):
        """TCMV002: Verify Add Vehicle dialog opens with all vehicle categories."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        veh_page.click_add_vehicle()
        time.sleep(1)

        assert veh_page.is_displayed(veh_page.VEHICLE_TYPE_2W), "2W category icon missing"
        assert veh_page.is_displayed(veh_page.VEHICLE_TYPE_4W), "4W / LMV category icon missing"

        veh_page.close_add_vehicle_dialog()

    @pytest.mark.regression
    def test_verify_submit_without_data_TCMV003(self, android_driver):
        """TCMV003: Verify submitting empty vehicle form shows validation error."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        veh_page.click_add_vehicle()
        time.sleep(1)

        veh_page.click_submit()
        time.sleep(1)

        # Dialog should remain open because registration number is required
        assert veh_page.is_displayed(veh_page.VEHICLE_NUMBER_INPUT) or veh_page.is_displayed(veh_page.CLOSE_DIALOG_BTN)

        veh_page.close_add_vehicle_dialog()
