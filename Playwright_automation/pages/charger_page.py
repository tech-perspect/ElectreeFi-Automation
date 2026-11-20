"""
ChargerPage Object handling Step 2 (Charger Creation Modal) and Step 2B (Connector Creation).
"""
import time
from pages.base_page import BasePage
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError


class ChargerPage(BasePage):
    # Edit Station Tabs
    TAB_CHARGERS = "#chargertab"
    CHARGERS_GRID = "#ChargingStationChargersInformationGrid"
    CREATE_CHARGER_BUTTON = "a[onclick*='LoadCreateChargerPopUp']"

    # Charger Modal Tabs
    CHARGER_TAB_DETAILS = "#details-tab"
    CHARGER_TAB_BOOKING = "#booking-tab"
    CHARGER_TAB_AUTH = "#auth-tab"
    CHARGER_TAB_OCPP = "#ocpp-tab"
    CHARGER_TAB_WARRANTY = "#warranty-tab"

    # Tab 1: Charger Details Inputs
    CHARGER_CODE_INPUT = "#ChargerCode"
    CHARGER_MANUFACTURER_DROPDOWN = "#ManufacturerId"
    CHARGER_MODEL_DROPDOWN = "#ChargingStationModelId"
    CHARGER_COMM_CHANNEL_DROPDOWN = "#CommunicationChannel"
    CHARGER_SERIAL_NUMBER_INPUT = "#SerialNumber"
    CHARGER_BOOKING_FEE_INPUT = "#details input[name='BookingFee']"
    CHARGER_CONVENIENCE_FEE_INPUT = "#details input[name='TransactionFee']"
    CHARGER_MIN_CONSUMPTION_INPUT = "#details input[name='MinConsumptionForTransactionFee']"
    CHARGER_END_DATE_INPUT = "#ExpiryDate"

    # Tab 2: Booking Configuration Inputs
    CHARGER_MAX_BOOKING_TIME_INPUT = "#MaximumBookingTime"
    CHARGER_RESERVED_TIME_INPUT = "#BookingTime"
    CHARGER_FREE_TIME_INPUT = "#FreeTime"

    # Tab 4: OCPP Setting Inputs
    CHARGER_OCPP_VERSION_DROPDOWN = "#OCPPVersion"

    # Submit Button
    CHARGER_SUBMIT_BUTTON = "button[onclick*='PostInsertUpdateChargerDetails']"

    # Connector Form (Tab 3 / Add Connector)
    CONNECTOR_VIEW_ADD_LINK = "a[onclick*='AddChargingPoint']"
    CONNECTOR_ROW0_FORMAT = "#z0__ConnectorFormatId"
    CONNECTOR_ROW0_TYPE = "#z0__ConnectorTypeId"
    CONNECTOR_ROW0_POWER_TYPE = "#z0__PowerTypeId"
    CONNECTOR_ROW0_AMPERAGE = "#z0__Amperage"
    CONNECTOR_ROW0_CAPACITY = "#z0__VoltageId"
    CONNECTOR_SUBMIT_BUTTON = "form#CreateConnectorChargingStationForm button[onclick*='ChargerConnectorTypeInformation']"

    def __init__(self, page: Page):
        super().__init__(page)

    def switch_to_chargers_tab(self):
        """Switches to the Chargers tab on the current Station Edit Form."""
        self.page.wait_for_selector(self.TAB_CHARGERS, state="attached", timeout=20000)
        self.page.evaluate("() => { const el = document.getElementById('chargertab') || document.querySelector('a[href=\"#tab_2\"]'); if (el) { el.scrollIntoView({block: 'center'}); el.click(); } }")
        self.page.wait_for_selector(self.CHARGERS_GRID, state="visible", timeout=20000)

    def open_create_charger_modal(self):
        """Clicks Create New on the Chargers tab and waits for modal."""
        self.page.wait_for_selector(self.CREATE_CHARGER_BUTTON, state="attached", timeout=15000)
        self.page.evaluate("() => { const el = document.querySelector(\"a[onclick*='LoadCreateChargerPopUp']\"); if (el) el.click(); }")
        self.page.wait_for_selector(self.CHARGER_CODE_INPUT, state="visible", timeout=25000)

    def select_manufacturer(self, manufacturer_name: str = "EXICOM") -> str:
        """Selects manufacturer and triggers GetChargerModels."""
        self.page.wait_for_selector(self.CHARGER_MANUFACTURER_DROPDOWN, state="visible", timeout=15000)
        chosen = self.select_dropdown_with_fallback(self.CHARGER_MANUFACTURER_DROPDOWN, manufacturer_name, by_label=True)
        self.page.evaluate("() => { if (typeof GetChargerModels === 'function') GetChargerModels(document.getElementById('ManufacturerId')); }")
        self.wait_for_seconds(2.0)
        return chosen

    def select_model(self, model_name: str = "Type 7 12kW") -> str:
        """Selects charger model after dynamic models load."""
        self.page.wait_for_selector(self.CHARGER_MODEL_DROPDOWN, state="attached", timeout=15000)
        chosen = self.select_dropdown_with_fallback(self.CHARGER_MODEL_DROPDOWN, model_name, by_label=True)
        self.page.evaluate("() => { if (typeof GetWarrantyDuration === 'function') GetWarrantyDuration(document.getElementById('ChargingStationModelId')); }")
        self.wait_for_seconds(1.0)
        return chosen

    def select_communication_channel(self, channel_name: str = "LAN"):
        """Selects communication channel."""
        self.select_dropdown_with_fallback(self.CHARGER_COMM_CHANNEL_DROPDOWN, channel_name, by_label=True)
        self.page.evaluate("() => { if (typeof ShowHideSimId === 'function') ShowHideSimId(); }")

    def fill_charger_details_tab(
        self,
        charger_code: str,
        manufacturer: str = "EXICOM",
        model: str = "Type 7 12kW",
        comm_channel: str = "LAN",
        serial_number: str = "SN001",
        booking_fee: str = "0",
        convenience_fee: str = "0",
        min_consumption: str = "0",
        expiry_date: str = "31/12/2028"
    ):
        """Fills Tab 1: Charger Details."""
        self.page.click(self.CHARGER_TAB_DETAILS)
        self.fill(self.CHARGER_CODE_INPUT, charger_code)
        self.select_manufacturer(manufacturer)
        self.select_communication_channel(comm_channel)
        self.select_model(model)
        self.fill(self.CHARGER_SERIAL_NUMBER_INPUT, serial_number)
        self.fill(self.CHARGER_BOOKING_FEE_INPUT, booking_fee)
        self.fill(self.CHARGER_END_DATE_INPUT, expiry_date)
        self.fill(self.CHARGER_CONVENIENCE_FEE_INPUT, convenience_fee)
        self.fill(self.CHARGER_MIN_CONSUMPTION_INPUT, min_consumption)

    def fill_booking_configuration_tab(self, max_booking_time: str = "60", reserved_time: str = "15", free_time: str = "5"):
        """Fills Tab 2: Booking Configuration."""
        self.page.click(self.CHARGER_TAB_BOOKING)
        self.fill(self.CHARGER_MAX_BOOKING_TIME_INPUT, str(max_booking_time))
        self.fill(self.CHARGER_RESERVED_TIME_INPUT, str(reserved_time))
        self.fill(self.CHARGER_FREE_TIME_INPUT, str(free_time))

    def fill_ocpp_setting_tab(self, ocpp_version: str = "OCPP 1.6"):
        """Fills Tab 4: OCPP Setting."""
        self.page.click(self.CHARGER_TAB_OCPP)
        self.select_dropdown_with_fallback(self.CHARGER_OCPP_VERSION_DROPDOWN, ocpp_version, by_label=True)

    def submit_charger_form(self):
        """Submits the Charger Creation modal form."""
        self.scroll_and_click(self.CHARGER_SUBMIT_BUTTON)

    def verify_charger_saved_successfully(self, step_name: str = "Step 2: Charger Creation"):
        """Verifies success modal for charger creation."""
        self.verify_and_dismiss_success_modal(step_name=step_name, screenshot_name="step2_charger_record_saved_successfully.png")

    def verify_charger_visible_in_grid(self, charger_code: str):
        """Verifies that the charger code is listed in the grid."""
        self.switch_to_chargers_tab()
        self.page.wait_for_selector(f"text={charger_code}", state="visible", timeout=20000)
        self.take_screenshot("charger_verified_in_grid.png")
        print(f"[PASS] Charger {charger_code} created and verified visible in grid!")

    def add_connector_for_charger(
        self,
        format_value: str = "2",
        type_value: str = "335",
        power_type_value: str = "2",
        amperage: str = "16",
        capacity_value: str = "432"
    ):
        """
        Step 2B: Opens connector row on Tab 3 via Charger grid link,
        configures connector details (CABLE, Type-2 AC, AC 3-Phase, 16A, 11kW), and submits.
        """
        self.switch_to_chargers_tab()
        self.page.wait_for_selector(self.CONNECTOR_VIEW_ADD_LINK, state="attached", timeout=15000)
        self.page.evaluate("() => { const el = document.querySelector(\"a[onclick*='AddChargingPoint']\"); if (el) el.click(); }")
        self.page.wait_for_selector(self.CONNECTOR_ROW0_FORMAT, state="visible", timeout=20000)

        # 1. Format (CABLE)
        self.select_dropdown_with_fallback(self.CONNECTOR_ROW0_FORMAT, "cable", by_label=True)
        self.page.evaluate("() => { const s = document.getElementById('z0__ConnectorFormatId'); if(s) { $(s).trigger('change'); if(s.onchange) s.onchange(); } }")
        self.wait_for_seconds(1.5)

        # 2. Connector Type (Type-2 AC)
        self.select_dropdown_with_fallback(self.CONNECTOR_ROW0_TYPE, "type-2", by_label=True)
        self.page.evaluate("() => { const s = document.getElementById('z0__ConnectorTypeId'); if(s) { $(s).trigger('change'); if(s.onchange) s.onchange(); } }")
        self.wait_for_seconds(1.0)

        # 3. Power Type (AC 3-Phase)
        self.select_dropdown_with_fallback(self.CONNECTOR_ROW0_POWER_TYPE, "ac", by_label=True)
        self.page.evaluate("() => { const s = document.getElementById('z0__PowerTypeId'); if(s) { $(s).trigger('change'); if(s.onchange) s.onchange(); } }")
        self.wait_for_seconds(1.0)

        # 4. Amperage
        self.fill(self.CONNECTOR_ROW0_AMPERAGE, str(amperage))

        # 5. Capacity (Voltage/kW)
        self.select_dropdown_with_fallback(self.CONNECTOR_ROW0_CAPACITY, "11", by_label=True)
        self.page.evaluate("() => { const s = document.getElementById('z0__VoltageId'); if(s) { $(s).trigger('change'); if(s.onchange) s.onchange(); } }")
        self.wait_for_seconds(1.0)

        self.take_screenshot("connector_configured.png")
        self.scroll_and_click(self.CONNECTOR_SUBMIT_BUTTON)
        self.verify_and_dismiss_success_modal(step_name="Step 2B: Connector Creation", screenshot_name="step2b_connector_record_saved_successfully.png")
        print("[PASS] Step 2B: Connector added and saved successfully!")
