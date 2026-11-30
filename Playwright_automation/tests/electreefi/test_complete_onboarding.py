"""
End-to-End Chained Onboarding Suite for ElectreeFi Charging Stations (Playwright).
Covers Step 1 to Step 11, Chained and Standalone test scenarios.
"""
import pytest
from tests.common.onboarding_flows import (
    run_tc01_create_station_and_add_charger,
    run_tc02_configure_settings_and_load_management,
    run_tc03_create_charger_on_existing_station,
    run_tc04_master_end_to_end_onboarding_11_steps,
    run_tc05_standalone_add_connector,
    run_tc06_standalone_configure_price,
    run_tc07_standalone_configure_station_settings,
    run_tc08_standalone_configure_load_management,
    run_tc09_standalone_verify_tabs,
    run_tc10_delete_stations
)
from config.clients import get_client_config

CLIENT_KEY = "electreefi"


@pytest.fixture(scope="module")
def electreefi_config():
    return get_client_config(CLIENT_KEY)


@pytest.mark.onboarding
@pytest.mark.chained
@pytest.mark.p1
@pytest.mark.critical
def test_tc01_complete_chained_flow_create_station_and_add_charger(authenticated_page, electreefi_config):
    """TC01: Step 1 & Step 2: Creates a new station, extracts dynamic ID, and creates an operational charger."""
    run_tc01_create_station_and_add_charger(authenticated_page, electreefi_config)


@pytest.mark.onboarding
@pytest.mark.chained
@pytest.mark.p1
@pytest.mark.high
def test_tc02_complete_chained_flow_configure_settings_and_load_management(authenticated_page, electreefi_config):
    """TC02: Step 4 & Step 5: Creates station, configures station settings, and sets load management limits."""
    run_tc02_configure_settings_and_load_management(authenticated_page, electreefi_config)


@pytest.mark.charger
@pytest.mark.standalone
@pytest.mark.p2
def test_tc03_create_charger_on_existing_station(authenticated_page, electreefi_config):
    """TC03: Direct charger creation on an existing station without creating a new station."""
    run_tc03_create_charger_on_existing_station(authenticated_page, electreefi_config)


@pytest.mark.onboarding
@pytest.mark.chained
@pytest.mark.master
@pytest.mark.p1
@pytest.mark.critical
def test_tc04_master_end_to_end_onboarding_11_steps(authenticated_page, electreefi_config):
    """TC04: Master End-to-End Onboarding - Complete 11 Steps Sequential Flow (Positive Chained)."""
    run_tc04_master_end_to_end_onboarding_11_steps(authenticated_page, electreefi_config)


@pytest.mark.connector
@pytest.mark.standalone
@pytest.mark.p2
def test_tc05_standalone_add_connector(authenticated_page, electreefi_config):
    """TC05: Standalone Step 2B - Adds a Type-2 AC connector to a charger on an existing station."""
    run_tc05_standalone_add_connector(authenticated_page, electreefi_config)


@pytest.mark.price
@pytest.mark.standalone
@pytest.mark.p2
def test_tc06_standalone_configure_price(authenticated_page, electreefi_config):
    """TC06: Standalone Step 3 - Configures Fixed Pricing (15.00/kWh Draft) on an existing station."""
    run_tc06_standalone_configure_price(authenticated_page, electreefi_config)


@pytest.mark.station_settings
@pytest.mark.standalone
@pytest.mark.p2
def test_tc07_standalone_configure_station_settings(authenticated_page, electreefi_config):
    """TC07: Standalone Step 4 - Configures operational station settings (Booking Level, Quick Charge)."""
    run_tc07_standalone_configure_station_settings(authenticated_page, electreefi_config)


@pytest.mark.load_management
@pytest.mark.standalone
@pytest.mark.p2
def test_tc08_standalone_configure_load_management(authenticated_page, electreefi_config):
    """TC08: Standalone Step 5 - Configures smart load limits (50 kW) on an existing station."""
    run_tc08_standalone_configure_load_management(authenticated_page, electreefi_config)


@pytest.mark.tabs
@pytest.mark.standalone
@pytest.mark.p2
def test_tc09_standalone_verify_tabs_6_to_11(authenticated_page, electreefi_config):
    """TC09: Standalone Steps 6 to 11 - Verifies Upload Photos, Staff, Captive, Layout, Additional, and Audit tabs."""
    run_tc09_standalone_verify_tabs(authenticated_page, electreefi_config)


@pytest.mark.cleanup
@pytest.mark.delete
@pytest.mark.p1
@pytest.mark.high
def test_tc10_delete_charging_stations(authenticated_page, electreefi_config, station_ids):
    """TC10: Deletes specified station(s) by ID from grid with confirmation comment. Fails if active chargers error occurs."""
    run_tc10_delete_stations(authenticated_page, electreefi_config, station_ids)
