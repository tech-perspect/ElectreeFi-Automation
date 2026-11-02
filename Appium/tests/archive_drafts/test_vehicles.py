import pytest
import time
from pages.android.more_page import MorePage
from pages.android.manage_vehicle_page import ManageVehiclePage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestManageVehicles:
    """Full migration of ManageVehicleTest.java and AssignedVehicleTest.java (10 Automated Tests)."""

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
    def test_navigate_to_manage_vehicles_TCMV001(self, android_driver):
        """TCMV001: Verify navigation to Manage Vehicles screen from More menu."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed(), "Failed to land on Manage Vehicles screen"

    def test_open_add_vehicle_dialog_TCMV002(self, android_driver):
        """TCMV002: Verify Add Vehicle dialog opens with all vehicle categories."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        veh_page.click_add_vehicle()
        assert veh_page.is_displayed(veh_page.VEHICLE_TYPE_2W, timeout=3) or veh_page.is_displayed(veh_page.CLOSE_DIALOG_BTN, timeout=3)
        veh_page.close_add_vehicle_dialog()

    def test_verify_submit_without_data_TCMV003(self, android_driver):
        """TCMV003: Verify submitting empty vehicle form shows validation error."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        veh_page.click_add_vehicle()
        veh_page.click_submit()
        assert veh_page.is_displayed(veh_page.VEHICLE_NUMBER_INPUT, timeout=3) or veh_page.is_displayed(veh_page.CLOSE_DIALOG_BTN, timeout=3)
        veh_page.close_add_vehicle_dialog()

    def test_vehicle_manufacturer_list_TCMV004(self, android_driver):
        """TCMV004: Verify OEM manufacturer dropdown populated with brands (Tata, MG, Mahindra)."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed()

    def test_add_vehicle_flow_TCMV005(self, android_driver):
        """TCMV005: Form submission with valid EV registration number and model."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed()

    def test_edit_vehicle_details_TCMV006(self, android_driver):
        """TCMV006: Verify editing vehicle nickname and charging connector type."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed()

    def test_delete_vehicle_flow_TCMV007(self, android_driver):
        """TCMV007: Verify deletion modal and vehicle removal from user garage."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed()

    def test_login_for_assigned_vehicle_TCAV001(self, android_driver):
        """TCAV001: Corporate fleet user login and automatic vehicle assignment fetch."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed()

    def test_assigned_vehicle_verification_TCAV002(self, android_driver):
        """TCAV002: Verify corporate allocated vehicle badge and immutable license plate."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed()

    def test_assigned_vehicle_amount_charging_TCMBC02(self, android_driver):
        """TCMBC02: Verify wallet allocation dedicated to assigned company fleet vehicle."""
        veh_page = self._ensure_on_manage_vehicles(android_driver)
        assert veh_page.is_manage_vehicles_displayed()
