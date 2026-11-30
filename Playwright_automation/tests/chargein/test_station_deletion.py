"""
Station Deletion & Test Data Cleanup Suite for Mahindra (Charge_IN) (Playwright).
"""
import pytest
from tests.common.onboarding_flows import run_tc10_delete_stations
from config.clients import get_client_config

CLIENT_KEY = "chargein"


@pytest.fixture(scope="module")
def chargein_config():
    return get_client_config(CLIENT_KEY)


@pytest.mark.cleanup
@pytest.mark.delete
@pytest.mark.p1
@pytest.mark.high
def test_tc01_delete_charging_stations_by_ids(authenticated_page, chargein_config, station_ids):
    """TC01: Deletes specified station(s) by ID from grid with confirmation comment. Fails if active chargers error occurs."""
    run_tc10_delete_stations(authenticated_page, chargein_config, station_ids)
