"""Charge_IN iOS Account suites (Change PIN, Manage Vehicles, Edit Profile) - 14 tests."""
import pytest

from tests.ios.conftest import make_param, execute_ios_handler
from utils.ios_auth_account_tests import HANDLERS_CP, HANDLERS_MV, HANDLERS_EP

pytestmark = [pytest.mark.ios, pytest.mark.regression]

CHANGE_PIN_CASES = [
    make_param("IOS-CP-01", "Change PIN", "Verify Change PIN displays header, 3 PIN fields, Clear and Submit"),
    make_param("IOS-CP-02", "Change PIN", "Verify Change PIN renders eye masking toggle buttons on all PIN fields"),
    make_param("IOS-CP-03", "Change PIN", "Verify Clear button resets entered Current, New and Confirm PIN fields"),
    make_param("IOS-CP-04", "Change PIN", "Verify mismatched New PIN and Confirm PIN stays rejected on Change PIN"),
    make_param("IOS-CP-05", "Change PIN", "Verify Back arrow on Change PIN returns cleanly to More menu"),
]

VEHICLE_CASES = [
    make_param("IOS-MV-01", "Manage Vehicles", "Verify My Vehicles lists Vehicle No, Manufacturer, Model and Capacity"),
    make_param("IOS-MV-02", "Manage Vehicles", "Verify Assigned Vehicles tab opens and switches back to My Vehicles"),
    make_param("IOS-MV-03", "Manage Vehicles", "Verify Add Vehicle modal switches cleanly across 2W, 3W, LMV and HMV"),
    make_param("IOS-MV-04", "Manage Vehicles", "Verify Add Vehicle selecting LMV and manufacturer loads vehicle models"),
    make_param("IOS-MV-05", "Manage Vehicles", "Verify blank Submit on Add Vehicle keeps modal open without saving"),
    make_param("IOS-MV-06", "Manage Vehicles", "Verify closing Add Vehicle via CrossBlack and Back returns cleanly to More"),
]

PROFILE_CASES = [
    make_param("IOS-EP-01", "Edit Profile", "Verify pencil icon on More opens Edit Profile screen and EDIT PROFILE button"),
    make_param("IOS-EP-02", "Edit Profile", "Verify Edit Profile displays pre-filled Name, Mobile, Address, State, City and PIN Code"),
    make_param("IOS-EP-03", "Edit Profile", "Verify Edit Profile displays GSTIN note and Back arrow returns safely"),
]


@pytest.mark.parametrize("tid", CHANGE_PIN_CASES)
def test_ios_change_pin(tid, wda_session, request):
    """Charge_IN iOS Change PIN check."""
    execute_ios_handler(tid, HANDLERS_CP, wda_session, request)


@pytest.mark.parametrize("tid", VEHICLE_CASES)
def test_ios_manage_vehicles(tid, wda_session, request):
    """Charge_IN iOS Manage Vehicles check."""
    execute_ios_handler(tid, HANDLERS_MV, wda_session, request)


@pytest.mark.parametrize("tid", PROFILE_CASES)
def test_ios_edit_profile(tid, wda_session, request):
    """Charge_IN iOS Edit Profile check (read-only)."""
    execute_ios_handler(tid, HANDLERS_EP, wda_session, request)
