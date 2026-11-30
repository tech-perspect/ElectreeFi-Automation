"""
Charging Station Management CRUD Test Suite for Mahindra (Charge_IN) (Playwright).
"""
import pytest
from tests.common.charging_station_flows import run_create_valid_charging_station, run_create_station_24_7
from config.clients import get_client_config

CLIENT_KEY = "chargein"


@pytest.fixture(scope="module")
def chargein_config():
    return get_client_config(CLIENT_KEY)


@pytest.mark.station
@pytest.mark.p1
@pytest.mark.critical
def test_tc01_create_charging_station_all_valid_fields(authenticated_page, chargein_config):
    """TC01: Create Charging Station - Fill All Valid Form Fields (Positive)."""
    run_create_valid_charging_station(authenticated_page, chargein_config)


@pytest.mark.station
@pytest.mark.p1
@pytest.mark.high
def test_tc02_create_charging_station_24_7_hours(authenticated_page, chargein_config):
    """TC02: Create Charging Station With 24x7 Hours Enabled (Positive)."""
    run_create_station_24_7(authenticated_page, chargein_config)
