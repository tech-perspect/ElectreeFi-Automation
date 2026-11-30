"""
Reusable Onboarding Test Implementations covering all 11 steps, Chained & Standalone modes.
Can be executed for any client (VIDA, ElectreeFi, Mahindra).
"""
import time
from datetime import datetime
from playwright.sync_api import Page
from pages.charging_station_page import ChargingStationPage
from pages.charger_page import ChargerPage
from pages.price_page import PricePage
from pages.station_settings_page import StationSettingsPage
from pages.load_management_page import LoadManagementPage
from pages.tabs_page import TabsPage


def get_timestamp() -> str:
    return datetime.now().strftime("%H%M%S")


def run_tc01_create_station_and_add_charger(page: Page, client_config: dict):
    """
    TC01: Step 1 & Step 2: Creates a new station, extracts dynamic ID, opens Chargers tab, and creates an operational charger.
    """
    ts = get_timestamp()
    station_name = f"Auto Chain Station {ts}"
    station_code = f"CHN{ts}"
    charger_code = f"CHG{ts}"
    serial_number = f"SN{ts}"

    station_pg = ChargingStationPage(page)
    charger_pg = ChargerPage(page)

    # Step 1: Create Charging Station
    station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
    station_pg.click_create_new()
    station_pg.select_cpo(client_config["cpo_name"])
    station_pg.select_register_as("Community")
    station_pg.select_electricity_line("LT")
    station_pg.select_geographic_location("India", "Haryana", "Gurgaon")
    station_pg.select_location_type("ON_STREET")
    station_pg.fill_station_details(
        station_name=station_name,
        station_code=station_code,
        site_code="888123",
        contact_person="amit sheoran",
        designation="sr software engineer",
        contact_number="8824444866",
        email="amit.sheoran@electreefi.com"
    )
    station_pg.fill_address_and_zone(address="121 Sector 5 Gurgaon", zone="East", postal_code="333031")
    station_pg.fill_coordinates(latitude=f"28.63{ts}", longitude=f"77.36{ts}")
    station_pg.fill_operating_timings(open_time="00:01", close_time="23:59")
    station_pg.fill_description("Chained Automated Onboarding Station via Playwright")

    station_pg.submit_station_form()
    station_pg.verify_station_saved_successfully("Step 1 Station Creation")
    station_id = station_pg.extract_station_id_from_url()
    print(f"\n[STEP 1 COMPLETE] Created Station ID: {station_id}")

    # Step 2: Create Charger on this Station
    charger_pg.switch_to_chargers_tab()
    charger_pg.open_create_charger_modal()
    charger_pg.fill_charger_details_tab(
        charger_code=charger_code,
        manufacturer="EXICOM",
        model="Type 7 12kW",
        comm_channel="LAN",
        serial_number=serial_number
    )
    charger_pg.fill_booking_configuration_tab(max_booking_time="60", reserved_time="15", free_time="5")
    charger_pg.fill_ocpp_setting_tab(ocpp_version="OCPP 1.6")
    charger_pg.submit_charger_form()
    charger_pg.verify_charger_saved_successfully("Step 2 Charger Creation")
    charger_pg.verify_charger_visible_in_grid(charger_code)
    print(f"\n[STEP 2 COMPLETE] Added Charger {charger_code} to Station {station_id}!")
    return station_id


def run_tc02_configure_settings_and_load_management(page: Page, client_config: dict):
    """
    TC02: Step 4 & Step 5: Creates station, configures station settings, and sets load management limits.
    """
    ts = get_timestamp()
    station_name = f"Settings Station {ts}"
    station_code = f"SET{ts}"

    station_pg = ChargingStationPage(page)
    settings_pg = StationSettingsPage(page)
    load_pg = LoadManagementPage(page)

    station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
    station_pg.click_create_new()
    station_pg.select_cpo(client_config["cpo_name"])
    station_pg.select_register_as("Community")
    station_pg.select_electricity_line("LT")
    station_pg.select_geographic_location("India", "Haryana", "Gurgaon")
    station_pg.select_location_type("ON_STREET")
    station_pg.fill_station_details(station_name=station_name, station_code=station_code)
    station_pg.fill_address_and_zone()
    station_pg.fill_coordinates(latitude=f"28.65{ts}", longitude=f"77.34{ts}")
    station_pg.fill_operating_timings()
    station_pg.fill_description("Settings & Load Management Station via Playwright")

    station_pg.submit_station_form()
    station_pg.verify_station_saved_successfully("Step 1 Station Creation")
    station_id = station_pg.extract_station_id_from_url()

    # Step 4: Configure Station Settings
    settings_pg.configure_and_submit_station_settings(booking_level="1")
    print(f"\n[STEP 4 COMPLETE] Configured Station Settings for Station {station_id}!")

    # Step 5: Configure Load Management
    load_pg.configure_and_submit_load_management(max_current_kw="50")
    print(f"\n[STEP 5 COMPLETE] Configured Load Management (50 kW) for Station {station_id}!")
    return station_id


def run_tc03_create_charger_on_existing_station(page: Page, client_config: dict, station_id: str = ""):
    """
    TC03: Direct charger creation on an existing station without creating a new station.
    """
    ts = get_timestamp()
    charger_code = f"CH_{ts}"
    serial_number = f"SN_{ts}"

    target_id = station_id or client_config.get("default_station_id")
    station_pg = ChargingStationPage(page)
    charger_pg = ChargerPage(page)

    if target_id:
        page.goto(f"{client_config['routes']['CHARGING_STATION_EDIT']}?chargingStationID={target_id}")
    else:
        station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
        station_pg.click_edit_station_on_first_record()

    active_station_id = station_pg.extract_station_id_from_url()
    charger_pg.switch_to_chargers_tab()
    charger_pg.open_create_charger_modal()
    charger_pg.fill_charger_details_tab(charger_code=charger_code, serial_number=serial_number)
    charger_pg.fill_booking_configuration_tab()
    charger_pg.fill_ocpp_setting_tab()
    charger_pg.submit_charger_form()
    charger_pg.verify_charger_saved_successfully("Step 2 Standalone Charger Creation")
    charger_pg.verify_charger_visible_in_grid(charger_code)
    print(f"\n[PASS] TC03: Charger {charger_code} successfully added to Station {active_station_id}!")
    return active_station_id


def run_tc04_master_end_to_end_onboarding_11_steps(page: Page, client_config: dict):
    """
    TC04: Master End-to-End Onboarding - Complete 11 Steps Sequential Flow (Positive Chained).
    1. Station Creation
    2. Charger Creation
    2B. Connector Creation (Type-2 AC 11kW)
    3. Price Configuration (Fixed 15.00/kWh Draft)
    4. Station Settings (Booking Level, Quick Charge)
    5. Load Management (50 kW)
    6. Upload Photos tab verification
    7. Staff Details tab verification
    8. Captive Permissions tab verification
    9. Site Layout tab verification
    10. Additional Details tab verification
    11. Audit History tab verification
    """
    ts = get_timestamp()
    station_name = f"Master Station {ts}"
    station_code = f"MST{ts}"
    charger_code = f"CHM{ts}"
    serial_number = f"SNM{ts}"

    station_pg = ChargingStationPage(page)
    charger_pg = ChargerPage(page)
    price_pg = PricePage(page)
    settings_pg = StationSettingsPage(page)
    load_pg = LoadManagementPage(page)
    tabs_pg = TabsPage(page)

    # Step 1: Create Charging Station
    station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
    station_pg.click_create_new()
    station_pg.select_cpo(client_config["cpo_name"])
    station_pg.select_register_as("Community")
    station_pg.select_electricity_line("LT")
    station_pg.select_geographic_location("India", "Haryana", "Gurgaon")
    station_pg.select_location_type("ON_STREET")
    station_pg.fill_station_details(
        station_name=station_name,
        station_code=station_code,
        site_code="999123",
        contact_person="amit sheoran",
        designation="sr software engineer",
        contact_number="8824444866",
        email="amit.sheoran@electreefi.com"
    )
    station_pg.fill_address_and_zone(address="Master Onboarding Hub 101 Sector 5", zone="East", postal_code="333031")
    station_pg.fill_coordinates(latitude=f"28.45{ts}", longitude=f"77.02{ts}")
    station_pg.fill_operating_timings(open_time="00:01", close_time="23:59")
    station_pg.fill_description(f"Master 11-Step End-to-End Onboarding Station for {client_config['name']}")

    station_pg.submit_station_form()
    station_pg.verify_station_saved_successfully("Step 1 Station Creation")
    station_id = station_pg.extract_station_id_from_url()
    print(f"\n======================================================")
    print(f"[STEP 1 COMPLETE] Created Station ID: {station_id}")

    # Step 2: Create Charger
    charger_pg.switch_to_chargers_tab()
    charger_pg.open_create_charger_modal()
    charger_pg.fill_charger_details_tab(charger_code=charger_code, serial_number=serial_number)
    charger_pg.fill_booking_configuration_tab()
    charger_pg.fill_ocpp_setting_tab()
    charger_pg.submit_charger_form()
    charger_pg.verify_charger_saved_successfully("Step 2 Charger Creation")
    charger_pg.verify_charger_visible_in_grid(charger_code)
    print(f"[STEP 2 COMPLETE] Added Charger {charger_code} to Station {station_id}")

    # Step 2B: Add Connector
    charger_pg.add_connector_for_charger(format_value="2", type_value="335", power_type_value="2", amperage="16", capacity_value="432")
    print(f"[STEP 2B COMPLETE] Added Type-2 AC Connector to Charger {charger_code}")

    # Step 3: Configure Price
    price_pg.configure_and_submit_price_draft(category_value="1", type_value="1", price_per_kwh="15.00")
    print(f"[STEP 3 COMPLETE] Configured Price (Fixed 15.00/kWh) for Station {station_id}")

    # Step 4: Configure Station Settings
    settings_pg.configure_and_submit_station_settings(booking_level="1")
    print(f"[STEP 4 COMPLETE] Configured Station Settings for Station {station_id}")

    # Step 5: Configure Load Management
    load_pg.configure_and_submit_load_management(max_current_kw="50")
    print(f"[STEP 5 COMPLETE] Configured Load Management (50 kW) for Station {station_id}")

    # Step 6: Verify Upload Photos
    tabs_pg.verify_upload_photos_tab()
    print("[STEP 6 COMPLETE] Upload Photos Tab Verified")

    # Step 7: Verify Staff Details
    tabs_pg.verify_staff_details_tab()
    print("[STEP 7 COMPLETE] Staff Details Tab Verified")

    # Step 8: Verify Captive Permissions
    tabs_pg.verify_captive_permissions_tab()
    print("[STEP 8 COMPLETE] Captive Permissions Tab Verified")

    # Step 9: Verify Site Layout
    tabs_pg.verify_site_layout_tab()
    print("[STEP 9 COMPLETE] Site Layout Tab Verified")

    # Step 10: Verify Additional Details
    tabs_pg.verify_additional_details_tab()
    print("[STEP 10 COMPLETE] Additional Details Tab Verified")

    # Step 11: Verify Audit History
    tabs_pg.verify_audit_history_tab()
    print("[STEP 11 COMPLETE] Audit History Tab Verified")

    print("======================================================")
    print(f"[SUCCESS] ALL 11 STEPS COMPLETED FOR STATION {station_id}!\n")
    return station_id


def run_tc05_standalone_add_connector(page: Page, client_config: dict, station_id: str = ""):
    target_id = station_id or client_config.get("default_station_id")
    station_pg = ChargingStationPage(page)
    charger_pg = ChargerPage(page)
    if target_id:
        page.goto(f"{client_config['routes']['CHARGING_STATION_EDIT']}?chargingStationID={target_id}")
    else:
        station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
        station_pg.click_edit_station_on_first_record()
    s_id = station_pg.extract_station_id_from_url()
    charger_pg.add_connector_for_charger()
    print(f"\n[PASS] TC05: Added Connector to Charger on Station {s_id}!")


def run_tc06_standalone_configure_price(page: Page, client_config: dict, station_id: str = ""):
    target_id = station_id or client_config.get("default_station_id")
    station_pg = ChargingStationPage(page)
    price_pg = PricePage(page)
    if target_id:
        page.goto(f"{client_config['routes']['CHARGING_STATION_EDIT']}?chargingStationID={target_id}")
    else:
        station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
        station_pg.click_edit_station_on_first_record()
    s_id = station_pg.extract_station_id_from_url()
    price_pg.configure_and_submit_price_draft(price_per_kwh="15.00")
    print(f"\n[PASS] TC06: Configured Price on Station {s_id}!")


def run_tc07_standalone_configure_station_settings(page: Page, client_config: dict, station_id: str = ""):
    target_id = station_id or client_config.get("default_station_id")
    station_pg = ChargingStationPage(page)
    settings_pg = StationSettingsPage(page)
    if target_id:
        page.goto(f"{client_config['routes']['CHARGING_STATION_EDIT']}?chargingStationID={target_id}")
    else:
        station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
        station_pg.click_edit_station_on_first_record()
    s_id = station_pg.extract_station_id_from_url()
    settings_pg.configure_and_submit_station_settings(booking_level="1")
    print(f"\n[PASS] TC07: Configured Station Settings on Station {s_id}!")


# Alias for backward compatibility
run_tc07_standalone_configure_settings = run_tc07_standalone_configure_station_settings


def run_tc08_standalone_configure_load_management(page: Page, client_config: dict, station_id: str = ""):
    target_id = station_id or client_config.get("default_station_id")
    station_pg = ChargingStationPage(page)
    load_pg = LoadManagementPage(page)
    if target_id:
        page.goto(f"{client_config['routes']['CHARGING_STATION_EDIT']}?chargingStationID={target_id}")
    else:
        station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
        station_pg.click_edit_station_on_first_record()
    s_id = station_pg.extract_station_id_from_url()
    load_pg.configure_and_submit_load_management(max_current_kw="50")
    print(f"\n[PASS] TC08: Configured Load Management on Station {s_id}!")


def run_tc09_standalone_verify_tabs(page: Page, client_config: dict, station_id: str = ""):
    target_id = station_id or client_config.get("default_station_id")
    station_pg = ChargingStationPage(page)
    tabs_pg = TabsPage(page)
    if target_id:
        page.goto(f"{client_config['routes']['CHARGING_STATION_EDIT']}?chargingStationID={target_id}")
    else:
        station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
        station_pg.click_edit_station_on_first_record()
    s_id = station_pg.extract_station_id_from_url()
    tabs_pg.verify_upload_photos_tab()
    tabs_pg.verify_staff_details_tab()
    tabs_pg.verify_captive_permissions_tab()
    tabs_pg.verify_site_layout_tab()
    tabs_pg.verify_additional_details_tab()
    tabs_pg.verify_audit_history_tab()
    print(f"\n[PASS] TC09: Verified Steps 6 to 11 on Station {s_id}!")


def run_tc10_delete_stations(page: Page, client_config: dict, station_ids_str: str):
    """
    TC10: Deletes specified station(s) by ID from the Station Configurator grid with confirmation comment.
    Fails test if active chargers error occurs or deletion fails.
    """
    if not station_ids_str or not station_ids_str.strip():
        print("\n[SKIP] No station IDs provided for deletion. Pass via --station-ids=<ids>")
        return

    station_pg = ChargingStationPage(page)
    station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
    station_pg.delete_multiple_stations(station_ids_str)
    print(f"\n[SUCCESS] TC10: Deletion of Station ID(s) {station_ids_str} completed successfully!")
