"""
Station Deletion & Test Data Cleanup Suite for ElectreeFi (Playwright).
"""
import pytest
from tests.common.onboarding_flows import run_tc10_delete_stations
from config.clients import get_client_config

CLIENT_KEY = "electreefi"


@pytest.fixture(scope="module")
def electreefi_config():
    return get_client_config(CLIENT_KEY)


@pytest.mark.cleanup
@pytest.mark.delete
@pytest.mark.p1
@pytest.mark.high
def test_tc01_delete_charging_stations_by_ids(authenticated_page, electreefi_config, station_ids):
    """TC01: Deletes specified station(s) by ID from grid with confirmation comment. Fails if active chargers error occurs."""
    run_tc10_delete_stations(authenticated_page, electreefi_config, station_ids)
