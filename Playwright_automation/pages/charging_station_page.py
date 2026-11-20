"""
ChargingStationPage Object handling Station Creation (Step 1), Form Validation, 
dynamic Station ID extraction, and Station Deletion workflows.
"""
import re
import time
from pages.base_page import BasePage
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError


class ChargingStationPage(BasePage):
    # Locators - Listing
    CREATE_NEW_BUTTON = "a[href*='LoadChargingStationForm']"
    STATION_GRID_TABLE = "table.k-grid-table, div.k-grid"
    STATION_SEARCH_INPUT = "#txtSearch"

    # Locators - General Form
    CPO_DROPDOWN = "#TenantID"
    REGISTER_AS_DROPDOWN = "#RegisteredAs"
    ELECTRICITY_TYPE_DROPDOWN = "#ElectricityType"
    STATION_NAME_INPUT = "#ChargingStationName"
    STATION_CODE_INPUT = "#ChargingStationCode"
    SITE_CODE_INPUT = "#SiteCode"
    CONTACT_PERSON_INPUT = "#ChargingStationContactPersonName"
    DESIGNATION_INPUT = "#Designation"
    CONTACT_NUMBER_INPUT = "#ChargingStationMobileNumber"
    EMAIL_INPUT = "#ChargingStationEmailId"
    SHOW_ON_MAP_CHECKBOX = "#chkDisplayOnMap"

    # Locators - Location & Timings
    COUNTRY_DROPDOWN = "#ChargingStationCountryId"
    STATE_DROPDOWN = "#ChargingStationStateId"
    CITY_DROPDOWN = "#ChargingStationCityId"
    LOCATION_TYPE_DROPDOWN = "#LocationTypeId"
    ADDRESS_TEXTAREA = "#ChargingStationAddress"
    ZONE_DROPDOWN = "#Zone"
    POSTAL_CODE_INPUT = "#PostalCode"
    LATITUDE_INPUT = "#LatValue"
    LONGITUDE_INPUT = "#LongValue"
    OPEN_TIME_INPUT = "#OpenAt"
    CLOSE_TIME_INPUT = "#CloseAt"
    IS_24_7_CHECKBOX = "#IsTwentyFourSeven"
    DESCRIPTION_INPUT = "#Description"

    # Locators - Actions & Confirmation Modal
    SUBMIT_STATION_BUTTON = "button[onclick*='PostChargingStationsInformation']"
    CANCEL_STATION_BUTTON = "button[onclick*='LoadCancel']"
    CONFIRM_COMMENT_TEXTAREA = "textarea.ConfirmComment"
    MODAL_OK_BUTTON = "#okButton"
    MODAL_MESSAGE = "p.messagePara"

    # Locators - Edit Form Tabs
    TAB_CHARGERS = "#chargertab"
    TAB_CONNECTORS = "a[href='#tab_3']"
    TAB_PRICE = "a[href='#tab_4']"
    TAB_SETTINGS = "a[href='#tab_7']"
    TAB_LOAD_MANAGEMENT = "a[href='#tab_11']"

    def __init__(self, page: Page):
        super().__init__(page)

    def navigate_to_station_list(self, station_list_url: str):
        """Navigates to the Station Management index page."""
        self.navigate(station_list_url)
        self.page.wait_for_selector(self.CREATE_NEW_BUTTON, state="attached", timeout=30000)

    def click_create_new(self):
        """Clicks Create New station link and waits for form to load."""
        self.page.wait_for_selector(self.CREATE_NEW_BUTTON, state="attached", timeout=15000)
        self.page.evaluate("""() => {
            const el = document.querySelector("a[href*='LoadChargingStationForm']");
            if (el) { el.style.display = 'inline'; el.click(); }
        }""")
        self.page.wait_for_selector(self.CPO_DROPDOWN, state="visible", timeout=30000)

    def select_cpo(self, cpo_name: str = "ElectreeFi"):
        """Selects CPO from dropdown with automatic fallback."""
        self.page.wait_for_selector(self.CPO_DROPDOWN, state="visible", timeout=15000)
        selected_text = self.select_dropdown_with_fallback(self.CPO_DROPDOWN, cpo_name, by_label=True)
        self.page.evaluate("() => { if (typeof GetRegisteredAs === 'function') GetRegisteredAs(); }")
        self.wait_for_seconds(1.0)
        return selected_text

    def select_register_as(self, register_as: str = "Community"):
        """Selects Register As option."""
        self.select_dropdown_with_fallback(self.REGISTER_AS_DROPDOWN, register_as, by_label=True)

    def select_electricity_line(self, line: str = "LT"):
        """Selects Electricity Line type."""
        self.select_dropdown_with_fallback(self.ELECTRICITY_TYPE_DROPDOWN, line, by_label=True)

    def select_geographic_location(self, country: str = "India", state: str = "Haryana", city: str = "Gurgaon"):
        """Selects cascaded Country -> State -> City dropdowns."""
        # 1. Country
        self.select_dropdown_with_fallback(self.COUNTRY_DROPDOWN, country, by_label=True)
        self.page.evaluate("() => { if (typeof GetState === 'function') GetState(); }")
        self.wait_for_seconds(2.0)

        # 2. State
        self.select_dropdown_with_fallback(self.STATE_DROPDOWN, state, by_label=True)
        self.page.evaluate("() => { if (typeof GetCity === 'function') GetCity(); }")
        self.wait_for_seconds(2.5)

        # 3. City (handles Gurgaon vs Gurugram)
        city_selected = self.page.evaluate(
            """(cityName) => {
                const s = document.getElementById('ChargingStationCityId');
                if (!s || s.options.length <= 1) return false;
                const c1 = cityName.toLowerCase();
                const c2 = c1 === 'gurgaon' ? 'gurugram' : 'gurgaon';
                for (let i = 0; i < s.options.length; i++) {
                    const opt = s.options[i].text.toLowerCase();
                    if (opt.includes(c1) || opt.includes(c2)) {
                        s.selectedIndex = i;
                        s.dispatchEvent(new Event('change', { bubbles: true }));
                        return true;
                    }
                }
                if (s.options.length > 1) {
                    s.selectedIndex = 1;
                    s.dispatchEvent(new Event('change', { bubbles: true }));
                    return true;
                }
                return false;
            }""",
            city
        )

    def select_location_type(self, location_type: str = "ON_STREET"):
        """Selects Location Type."""
        self.select_dropdown_with_fallback(self.LOCATION_TYPE_DROPDOWN, location_type, by_label=True)

    def fill_station_details(
        self,
        station_name: str,
        station_code: str,
        site_code: str = "888123",
        contact_person: str = "amit sheoran",
        designation: str = "sr software engineer",
        contact_number: str = "8824444866",
        email: str = "amit.sheoran@electreefi.com",
    ):
        self.fill(self.STATION_NAME_INPUT, station_name)
        self.fill(self.STATION_CODE_INPUT, station_code)
        self.fill(self.SITE_CODE_INPUT, site_code)
        self.fill(self.CONTACT_PERSON_INPUT, contact_person)
        self.fill(self.DESIGNATION_INPUT, designation)
        self.fill(self.CONTACT_NUMBER_INPUT, contact_number)
        self.fill(self.EMAIL_INPUT, email)

    def fill_address_and_zone(self, address: str = "121 Sector 5 Gurgaon", zone: str = "East", postal_code: str = "333031"):
        self.fill(self.ADDRESS_TEXTAREA, address)
        self.select_dropdown_with_fallback(self.ZONE_DROPDOWN, zone, by_label=True)
        self.fill(self.POSTAL_CODE_INPUT, postal_code)

    def fill_coordinates(self, latitude: str = "28.631234", longitude: str = "77.361234"):
        self.fill(self.LATITUDE_INPUT, str(latitude))
        self.fill(self.LONGITUDE_INPUT, str(longitude))

    def fill_operating_timings(self, open_time: str = "00:01", close_time: str = "23:59", is_24_7: bool = False):
        if is_24_7:
            self.page.evaluate("() => { const el = document.getElementById('IsTwentyFourSeven'); if(el && !el.checked) el.click(); }")
        else:
            self.fill(self.OPEN_TIME_INPUT, open_time)
            self.fill(self.CLOSE_TIME_INPUT, close_time)

    def fill_description(self, description: str = "Automated Onboarding Station"):
        self.fill(self.DESCRIPTION_INPUT, description)

    def submit_station_form(self):
        """Clicks Submit button on the Station Creation form."""
        self.scroll_and_click(self.SUBMIT_STATION_BUTTON)

    def verify_station_saved_successfully(self, step_name: str = "Step 1: Station Creation") -> str:
        """Verifies and dismisses the Record Saved Successfully modal."""
        return self.verify_and_dismiss_success_modal(step_name=step_name, screenshot_name="step1_station_record_saved_successfully.png")

    def extract_station_id_from_url(self) -> str:
        """Extracts the numeric chargingStationID from current URL."""
        current_url = self.page.url
        match = re.search(r'(?i)chargingstationid=(\d+)', current_url)
        if not match:
            # Check if redirected or on edit page
            self.page.wait_for_url("**/LoadChargingStationEditForm**", timeout=15000)
            current_url = self.page.url
            match = re.search(r'(?i)chargingstationid=(\d+)', current_url)
        if not match:
            raise AssertionError(f"Could not extract chargingStationID from URL: {current_url}")
        station_id = match.group(1)
        print(f"[INFO] Extracted Station ID: {station_id}")
        return station_id

    def delete_station_by_id(self, station_id: str, comment: str = "Automated station deletion test"):
        """
        Deletes a charging station by ID from the Station Configurator grid via modal confirmation.
        CRITICAL: If the server returns 'Can not delete charging station, some chargers are in active state'
        or any error, immediately raises AssertionError to fail the test!
        """
        station_id = str(station_id).strip()
        print(f"\n[DELETING STATION] Processing ID: {station_id}")

        # Check if delete link exists in table or invoke UpdateStatusById directly
        has_link = self.page.evaluate(
            """(sId) => {
                const link = document.querySelector(`a[onclick*="UpdateStatusById('${sId}'"]`);
                if (link) {
                    link.style.display = 'inline';
                    link.scrollIntoView({block: 'center'});
                    link.click();
                    return true;
                }
                return false;
            }""",
            station_id
        )
        if not has_link:
            print(f"[INFO] Delete link for Station {station_id} not visible in DOM, triggering UpdateStatusById...")
            self.page.evaluate(f"() => {{ if (typeof UpdateStatusById === 'function') UpdateStatusById('{station_id}', '28', 'Completed', '3', 'deleted'); }}")

        # Wait for comment confirmation modal
        self.page.wait_for_selector(self.CONFIRM_COMMENT_TEXTAREA, state="visible", timeout=15000)
        self.page.evaluate(f"() => {{ $('.ConfirmComment').val('{comment}').trigger('input').trigger('change'); }}")
        self.take_screenshot(f"station_{station_id}_delete_modal_opened.png")
        print(f"[MODAL] Station {station_id}: Entered comment '{comment}', clicking Yes...")

        # Click Yes on #okButton
        self.page.wait_for_selector(self.MODAL_OK_BUTTON, state="visible", timeout=15000)
        self.page.evaluate("() => { $('#okButton').trigger('click'); }")
        self.wait_for_seconds(2.5)

        # Wait for secondary status alert modal
        try:
            self.page.wait_for_selector(self.MODAL_OK_BUTTON, state="visible", timeout=10000)
            status_msg = self.page.evaluate("""() => {
                const p = document.querySelector('p.messagePara');
                if (p && p.innerText.trim()) return p.innerText.trim();
                const body = document.querySelector('#alertModal .modal-body') || document.querySelector('.modal-body');
                if (body && body.innerText.trim()) return body.innerText.trim();
                const modal = document.querySelector('#alertModal') || document.querySelector('.modal-content');
                if (modal && modal.innerText.trim()) return modal.innerText.trim();
                return '';
            }""")
            print(f"[MODAL] Station {station_id} Status Message: \"{status_msg}\"")
            self.take_screenshot(f"station_{station_id}_delete_status_modal.png")

            # Dismiss secondary modal
            self.page.evaluate("() => { $('#okButton').trigger('click'); }")
            self.wait_for_seconds(1.5)

            # Strict error verification
            msg_lower = status_msg.lower()
            error_patterns = [
                'can not delete', 'cannot delete', 'active state',
                'active charger', 'error', 'failed', 'not deleted',
                'unable to delete', 'not allowed'
            ]
            is_error = any(pattern in msg_lower for pattern in error_patterns)
            is_success = any(succ in msg_lower for succ in ['success', 'deleted successfully', 'record deleted'])

            if is_error or not is_success:
                print(f"[ERROR] Station {station_id} Deletion Failed! Reason: \"{status_msg}\"")
                self.take_screenshot(f"station_{station_id}_deletion_failed.png")
                raise AssertionError(f"Charging Station {station_id} could not be deleted: \"{status_msg}\"")

            print(f"[DELETED] Station {station_id} deleted successfully.")
            self.take_screenshot(f"station_{station_id}_deletion_result.png")
        except PlaywrightTimeoutError:
            self.take_screenshot(f"station_{station_id}_no_status_modal.png")
            raise AssertionError(f"Station {station_id} deletion status modal did not appear after submitting comment.")

    def delete_multiple_stations(self, station_ids_str: str, comment: str = "Automated station deletion test"):
        """Deletes multiple stations from comma-separated string (e.g. '300, 304, 399')."""
        id_list = [i.strip() for i in station_ids_str.split(",") if i.strip()]
        failed_stations = []

        for s_id in id_list:
            try:
                self.delete_station_by_id(s_id, comment=comment)
            except AssertionError as err:
                print(f"[FAILED] Could not delete Station ID {s_id}: {err}")
                failed_stations.append(f"Station {s_id}: {err}")

        print("\n======================================================")
        print(f"[ALL COMPLETED] Processed {len(id_list)} station(s): {station_ids_str}")

        if failed_stations:
            error_report = "\n - " + "\n - ".join(failed_stations)
            raise AssertionError(f"[DELETION FAILED] {len(failed_stations)} station(s) failed deletion:{error_report}")

    def click_edit_station_on_first_record(self):
        """Clicks Edit link on the first record in the station grid and waits for edit form."""
        self.page.wait_for_selector("a.roleMenuCanEditAccess", state="attached", timeout=15000)
        self.page.evaluate("""() => {
            const el = document.querySelector("a.roleMenuCanEditAccess");
            if (el) { el.scrollIntoView({block: 'center'}); el.click(); }
        }""")
        self.page.wait_for_selector(self.TAB_CHARGERS, state="visible", timeout=30000)
