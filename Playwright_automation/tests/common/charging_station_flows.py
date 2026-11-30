"""
Charging Station Creation & Validation flows.
"""
from pages.charging_station_page import ChargingStationPage
from tests.common.onboarding_flows import get_timestamp


def run_create_valid_charging_station(page, client_config):
    ts = get_timestamp()
    name = f"Amit Live Station {ts}"
    code = f"SAT{ts}"
    station_pg = ChargingStationPage(page)
    station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
    station_pg.click_create_new()
    station_pg.select_cpo(client_config["cpo_name"])
    station_pg.select_register_as("Community")
    station_pg.select_electricity_line("LT")
    station_pg.select_geographic_location("India", "Haryana", "Gurgaon")
    station_pg.select_location_type("ON_STREET")
    station_pg.fill_station_details(
        station_name=name,
        station_code=code,
        site_code="324234",
        contact_person="amit sheoran",
        designation="sr software engineer",
        contact_number="8824444866",
        email="amit.sheoran@electreefi.com"
    )
    station_pg.fill_address_and_zone(address="121 Sector 5 Gurgaon", zone="East", postal_code="333031")
    station_pg.fill_coordinates(latitude=f"28.63{ts}", longitude=f"77.36{ts}")
    station_pg.fill_operating_timings(open_time="00:01", close_time="23:59")
    station_pg.fill_description("Automated EV Test Station created via Playwright")
    station_pg.submit_station_form()
    station_pg.verify_station_saved_successfully("Create Charging Station")
    station_id = station_pg.extract_station_id_from_url()
    print(f"\n[PASS] Created Station {name} with ID: {station_id}")
    return station_id


def run_create_station_24_7(page, client_config):
    ts = get_timestamp()
    name = f"Amit 24x7 {ts}"
    code = f"S24{ts}"
    station_pg = ChargingStationPage(page)
    station_pg.navigate_to_station_list(client_config["routes"]["CHARGING_STATION"])
    station_pg.click_create_new()
    station_pg.select_cpo(client_config["cpo_name"])
    station_pg.select_register_as("Community")
    station_pg.select_electricity_line("LT")
    station_pg.select_geographic_location("India", "Haryana", "Gurgaon")
    station_pg.select_location_type("ON_STREET")
    station_pg.fill_station_details(station_name=name, station_code=code)
    station_pg.fill_address_and_zone()
    station_pg.fill_coordinates(latitude=f"28.64{ts}", longitude=f"77.35{ts}")
    station_pg.fill_operating_timings(is_24_7=True)
    station_pg.fill_description("24x7 Hours Station created via Playwright")
    station_pg.submit_station_form()
    station_pg.verify_station_saved_successfully("Create 24x7 Station")
    station_id = station_pg.extract_station_id_from_url()
    print(f"\n[PASS] Created 24x7 Station {name} with ID: {station_id}")
    return station_id
