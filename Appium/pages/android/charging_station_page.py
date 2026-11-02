import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ChargingStationPage(BasePage):
    """Page Object for Charging Stations list, Map Search, and Station Details."""

    # Map Screen & Search
    SEARCH_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/autoCompleteTextViewMap' or contains(@text, 'Search')]")
    SEARCH_RESULT_ITEMS = (AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup")

    # Filter Tabs & Action Links
    SHOW_ALL_STATIONS_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/allStationButton' or contains(@text, 'Show All')]")
    TAB_FAVOURITE = (AppiumBy.XPATH, "//*[@text='Favourite' or @content-desc='Favourite']")
    TAB_FREQUENTLY_VISITED = (AppiumBy.XPATH, "//*[@text='Frequently Visited' or contains(@text, 'Frequent')]")
    TAB_AVAILABILITY = (AppiumBy.XPATH, "//*[@text='Availability' or contains(@text, 'Available')]")

    # Station Cards & Info
    STATION_NAME_TXT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/stationName' or @resource-id='com.electreefi.techperspect:id/station_name']")
    STATION_CARDS = (AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView//android.view.ViewGroup[@clickable='true']")
    BOOKMARK_FAVOURITE_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/favourite_icon' or contains(@content-desc, 'Favourite')]")
    NAVIGATE_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/navigation' or contains(@text, 'Direction')]")

    # Charger Details & Control
    CONNECTOR_LIST = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/connector_type' or contains(@text, 'Gun') or contains(@text, 'CCS')]")
    START_CHARGE_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/start_charge_btn' or contains(@text, 'Start Charge')]")
    STOP_CHARGE_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/stop_charge_btn' or contains(@text, 'Stop Charge')]")
    PAY_AFTER_CHARGING_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/pay_after_charging")
    SUBMIT_CHARGE_INFO_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/submitBtn")

    # Navigation back
    BACK_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/toolbar_back_img' or @resource-id='com.electreefi.techperspect:id/backBtn']")

    def is_search_bar_displayed(self) -> bool:
        """Returns True if the station search bar is visible."""
        return self.is_displayed(self.SEARCH_INPUT, timeout=5)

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

    def click_bookmark_favourite(self):
        """Toggles bookmark favourite on station details screen."""
        if self.is_displayed(self.BOOKMARK_FAVOURITE_BTN, timeout=3):
            self.click(self.BOOKMARK_FAVOURITE_BTN)

    def click_back(self):
        """Navigates back from station details screen."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
