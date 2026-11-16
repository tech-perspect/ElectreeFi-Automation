import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ChargingStationPage(BasePage):
    """Page Object for Charging Stations list, Map Search, Station Details, and Live Charging."""

    # Map Screen, Search, and Map View Container
    SEARCH_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'autoCompleteTextViewMap') or contains(@resource-id, 'search_bar') or contains(@hint, 'Search') or contains(@text, 'Search')]")
    SEARCH_RESULT_ITEMS = (AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup | //androidx.recyclerview.widget.RecyclerView/android.widget.RelativeLayout")
    MAP_VIEW = (AppiumBy.XPATH, "//*[contains(@resource-id, 'map') or contains(@resource-id, 'mapView') or contains(@class, 'MapView') or contains(@content-desc, 'Google Map')]")

    # Filter Tabs and Action Links
    SHOW_ALL_STATIONS_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'allStationButton') or contains(@resource-id, 'btnShowAll') or contains(@text, 'Show All') or contains(@text, 'All Stations')]")
    TAB_FAVOURITE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'tab_favourite') or @text='Favourite' or @content-desc='Favourite' or contains(@text, 'Favorite')]")
    TAB_FREQUENTLY_VISITED = (AppiumBy.XPATH, "//*[contains(@resource-id, 'tab_frequent') or @text='Frequently Visited' or contains(@text, 'Frequent')]")
    TAB_AVAILABILITY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'tab_available') or @text='Availability' or contains(@text, 'Available')]")

    # Station Cards and Metadata
    STATION_NAME_TXT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'stationName') or contains(@resource-id, 'station_name') or contains(@resource-id, 'tvStationTitle')]")
    STATION_CARDS = (AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView//android.view.ViewGroup[@clickable='true'] | //androidx.recyclerview.widget.RecyclerView//android.widget.RelativeLayout[@clickable='true']")
    STATION_DISTANCE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'station_distance') or contains(@resource-id, 'tvDistance')]")
    STATION_STATUS = (AppiumBy.XPATH, "//*[contains(@resource-id, 'station_status') or contains(@resource-id, 'tvStatus')]")
    BOOKMARK_FAVOURITE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'favourite_icon') or contains(@resource-id, 'ivBookmark') or contains(@content-desc, 'Favourite')]")
    NAVIGATE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'navigation') or contains(@resource-id, 'btnNavigate') or contains(@text, 'Direction') or contains(@text, 'Navigate')]")

    # Connector Selection and Status
    CONNECTOR_LIST = (AppiumBy.XPATH, "//*[contains(@resource-id, 'connector_type') or contains(@resource-id, 'connectorList') or contains(@text, 'Gun') or contains(@text, 'CCS') or contains(@text, 'Type 2')]")
    CONNECTOR_AVAILABLE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'status_available') or contains(@text, 'Available')]")
    CONNECTOR_BUSY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'status_busy') or contains(@text, 'Busy') or contains(@text, 'Occupied')]")
    CONNECTOR_OFFLINE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'status_offline') or contains(@text, 'Offline')]")

    # Charging Parameters (Amount / Time / Unit)
    CHARGING_TYPE_AMOUNT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'rb_amount') or contains(@text, 'Amount') or contains(@content-desc, 'Amount')]")
    CHARGING_TYPE_TIME = (AppiumBy.XPATH, "//*[contains(@resource-id, 'rb_time') or contains(@text, 'Time') or contains(@content-desc, 'Time')]")
    CHARGING_TYPE_UNIT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'rb_unit') or contains(@text, 'Unit') or contains(@content-desc, 'Unit')]")
    AMOUNT_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_amount') or contains(@resource-id, 'etAmount') or contains(@hint, 'Enter Amount') or contains(@hint, 'Amount')]")
    TIME_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_time') or contains(@resource-id, 'etTime') or contains(@hint, 'Enter Time') or contains(@hint, 'Minutes')]")
    UNIT_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_unit') or contains(@resource-id, 'etUnit') or contains(@hint, 'Enter Unit') or contains(@hint, 'Units')]")

    # Charging Session Controls
    START_CHARGE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'start_charge_btn') or contains(@resource-id, 'btnStartCharging') or contains(@text, 'Start Charge') or contains(@text, 'Start Charging')]")
    STOP_CHARGE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'stop_charge_btn') or contains(@resource-id, 'btnStopCharging') or contains(@text, 'Stop Charge') or contains(@text, 'Stop Charging')]")
    PAY_AFTER_CHARGING_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'pay_after_charging') or contains(@resource-id, 'postPaymentSwitch') or contains(@text, 'Pay After Charging')]")
    SUBMIT_CHARGE_INFO_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'submitBtn') or contains(@resource-id, 'btnProceed') or contains(@text, 'Proceed')]")

    # Live Charging Telemetry Indicators
    CHARGING_STATUS_TXT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'tvChargingStatus') or contains(@resource-id, 'charging_status') or contains(@text, 'Charging')]")
    CHARGING_PERCENT_TXT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'tvPercentage') or contains(@resource-id, 'battery_percentage')]")
    CHARGING_TIMER_TXT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'tvTimer') or contains(@resource-id, 'elapsed_time')]")

    # Invoice and Billing
    INVOICE_CONTAINER = (AppiumBy.XPATH, "//*[contains(@resource-id, 'invoice_layout') or contains(@resource-id, 'invoiceContainer') or contains(@text, 'Invoice')]")
    INVOICE_TOTAL_AMOUNT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'total_amount') or contains(@resource-id, 'tvTotalBill')]")
    INVOICE_DONE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'btn_done') or contains(@resource-id, 'btnOk') or contains(@text, 'Done') or contains(@text, 'OK')]")

    # Captive / Private Station Controls
    CAPTIVE_SWITCH = (AppiumBy.XPATH, "//*[contains(@resource-id, 'captive_switch') or contains(@resource-id, 'switchCaptive') or contains(@text, 'Captive')]")
    CAPTIVE_SETTING_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'captive_setting') or contains(@text, 'Private Stations')]")

    # Navigation back
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'toolbar_back_img') or contains(@resource-id, 'backBtn') or contains(@resource-id, 'back') or @content-desc='Navigate up']")

    def is_search_bar_displayed(self) -> bool:
        """Returns True if the station search bar is visible."""
        return self.is_displayed(self.SEARCH_INPUT, timeout=5)

    def is_map_view_displayed(self) -> bool:
        """Returns True if map view or station list is visible."""
        return self.is_displayed(self.MAP_VIEW, timeout=5) or self.is_displayed(self.SEARCH_INPUT, timeout=3)

    def search_station(self, station_name: str):
        """Enters station name in map search input."""
        self.send_keys(self.SEARCH_INPUT, station_name)
        time.sleep(1)

    def click_favourite_tab(self):
        """Clicks Favourite tab filter."""
        self.click(self.TAB_FAVOURITE)

    def click_show_all_stations(self):
        """Clicks Show All Stations button."""
        if self.is_displayed(self.SHOW_ALL_STATIONS_BTN, timeout=3):
            self.click(self.SHOW_ALL_STATIONS_BTN)

    def click_first_station_card(self):
        """Clicks the first available station card in the list."""
        if self.is_displayed(self.STATION_CARDS, timeout=5):
            self.click(self.STATION_CARDS)

    def select_charging_mode(self, mode: str = "amount", value: str = "100"):
        """Configures charging mode (amount, time, or unit)."""
        mode_lower = mode.lower()
        if "time" in mode_lower:
            if self.is_displayed(self.CHARGING_TYPE_TIME, timeout=2):
                self.click(self.CHARGING_TYPE_TIME)
            if self.is_displayed(self.TIME_INPUT, timeout=2):
                self.send_keys(self.TIME_INPUT, value)
        elif "unit" in mode_lower:
            if self.is_displayed(self.CHARGING_TYPE_UNIT, timeout=2):
                self.click(self.CHARGING_TYPE_UNIT)
            if self.is_displayed(self.UNIT_INPUT, timeout=2):
                self.send_keys(self.UNIT_INPUT, value)
        else:
            if self.is_displayed(self.CHARGING_TYPE_AMOUNT, timeout=2):
                self.click(self.CHARGING_TYPE_AMOUNT)
            if self.is_displayed(self.AMOUNT_INPUT, timeout=2):
                self.send_keys(self.AMOUNT_INPUT, value)

    def click_start_charge(self):
        """Clicks Start Charge button."""
        if self.is_displayed(self.START_CHARGE_BTN, timeout=3):
            self.click(self.START_CHARGE_BTN)

    def click_stop_charge(self):
        """Clicks Stop Charge button."""
        if self.is_displayed(self.STOP_CHARGE_BTN, timeout=3):
            self.click(self.STOP_CHARGE_BTN)

    def click_pay_after_charging(self):
        """Toggles Pay After Charging."""
        if self.is_displayed(self.PAY_AFTER_CHARGING_BTN, timeout=3):
            self.click(self.PAY_AFTER_CHARGING_BTN)

    def click_bookmark_favourite(self):
        """Toggles bookmark favourite on station details screen."""
        if self.is_displayed(self.BOOKMARK_FAVOURITE_BTN, timeout=3):
            self.click(self.BOOKMARK_FAVOURITE_BTN)

    def click_back(self):
        """Navigates back from station details screen."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)

    def is_invoice_displayed(self) -> bool:
        """Returns True if invoice or receipt is displayed."""
        return self.is_displayed(self.INVOICE_CONTAINER, timeout=5) or self.is_displayed(self.INVOICE_DONE_BTN, timeout=5)
