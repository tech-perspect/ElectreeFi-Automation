from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ManageVehiclePage(BasePage):
    """Page Object for Manage Vehicles screen and Add Vehicle modal."""

    HEADER_TITLE = (AppiumBy.XPATH, "//*[contains(@text, 'Manage vehicle') or contains(@text, 'Manage Vehicle') or contains(@text, 'My Vehicles')]")
    ADD_VEHICLE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'add_vehicle_btn') or contains(@resource-id, 'btnAddVehicle') or contains(@text, 'Add Vehicle')]")
    CLOSE_DIALOG_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'closeDialog') or contains(@resource-id, 'ivClose') or @content-desc='Close']")
    NO_VEHICLE_MSG = (AppiumBy.XPATH, "//*[contains(@resource-id, 'not_vehicle_warning') or contains(@text, 'No vehicle') or contains(@text, 'No Vehicle')]")

    # Vehicle Category Selectors
    VEHICLE_TYPE_2W = (AppiumBy.XPATH, "//*[contains(@resource-id, 'firstTypeImage') or contains(@text, '2W') or contains(@content-desc, '2W')]")
    VEHICLE_TYPE_3W = (AppiumBy.XPATH, "//*[contains(@resource-id, 'secondTypeImage') or contains(@text, '3W') or contains(@content-desc, '3W')]")
    VEHICLE_TYPE_4W = (AppiumBy.XPATH, "//*[contains(@resource-id, 'thirdTypeImage') or contains(@text, '4W') or contains(@content-desc, '4W')]")
    VEHICLE_TYPE_HMV = (AppiumBy.XPATH, "//*[contains(@resource-id, 'fourthTypeImage') or contains(@text, 'Bus') or contains(@content-desc, 'HMV')]")

    # Vehicle Form Inputs
    VEHICLE_NUMBER_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'vehicleNumber') or contains(@resource-id, 'etVehicleNumber') or contains(@hint, 'Registration') or contains(@hint, 'Vehicle Number')]")
    MANUFACTURER_SPINNER = (AppiumBy.XPATH, "//*[contains(@resource-id, 'manufacturerSpinner') or contains(@resource-id, 'spnManufacturer')]")
    MODEL_SPINNER = (AppiumBy.XPATH, "//*[contains(@resource-id, 'modelSpinner') or contains(@resource-id, 'spnModel')]")
    SUBMIT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'btnsubmit') or contains(@resource-id, 'btnSubmit') or @text='Submit']")

    # Registered Vehicles Recycler View
    VEHICLE_LIST = (AppiumBy.XPATH, "//*[contains(@resource-id, 'vehicle_recycler_view') or contains(@resource-id, 'rvVehicles')]")
    VEHICLE_CARDS = (AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView//android.view.ViewGroup | //androidx.recyclerview.widget.RecyclerView//android.widget.RelativeLayout")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'backBtn') or contains(@resource-id, 'back') or @content-desc='Navigate up']")

    def is_manage_vehicles_displayed(self) -> bool:
        """Returns True if Manage Vehicles header or Add Vehicle button is visible."""
        return self.is_displayed(self.HEADER_TITLE, timeout=5) or self.is_displayed(self.ADD_VEHICLE_BTN, timeout=5)

    def click_add_vehicle(self):
        """Clicks the Add Vehicle button."""
        if self.is_displayed(self.ADD_VEHICLE_BTN, timeout=3):
            self.click(self.ADD_VEHICLE_BTN)

    def select_vehicle_category(self, category: str = "4W"):
        """Selects vehicle category icon (2W, 3W, 4W, HMV)."""
        cat_lower = category.lower()
        if "2" in cat_lower:
            if self.is_displayed(self.VEHICLE_TYPE_2W, timeout=2):
                self.click(self.VEHICLE_TYPE_2W)
        elif "3" in cat_lower:
            if self.is_displayed(self.VEHICLE_TYPE_3W, timeout=2):
                self.click(self.VEHICLE_TYPE_3W)
        elif "bus" in cat_lower or "hmv" in cat_lower:
            if self.is_displayed(self.VEHICLE_TYPE_HMV, timeout=2):
                self.click(self.VEHICLE_TYPE_HMV)
        else:
            if self.is_displayed(self.VEHICLE_TYPE_4W, timeout=2):
                self.click(self.VEHICLE_TYPE_4W)

    def enter_vehicle_number(self, reg_number: str):
        """Enters vehicle license plate registration number."""
        if self.is_displayed(self.VEHICLE_NUMBER_INPUT, timeout=3):
            self.send_keys(self.VEHICLE_NUMBER_INPUT, reg_number)

    def select_manufacturer(self, manufacturer_name: str):
        """Selects manufacturer from dropdown."""
        if self.is_displayed(self.MANUFACTURER_SPINNER, timeout=3):
            self.click(self.MANUFACTURER_SPINNER)
            try:
                self.scroll_into_view_by_text(manufacturer_name)
                locator = (AppiumBy.XPATH, f"//android.widget.CheckedTextView[contains(@text, '{manufacturer_name}')]")
                self.click(locator)
            except Exception:
                pass

    def select_model(self, model_name: str):
        """Selects vehicle model from dropdown."""
        if self.is_displayed(self.MODEL_SPINNER, timeout=3):
            self.click(self.MODEL_SPINNER)
            try:
                self.scroll_into_view_by_text(model_name)
                locator = (AppiumBy.XPATH, f"//android.widget.CheckedTextView[contains(@text, '{model_name}')]")
                self.click(locator)
            except Exception:
                pass

    def click_submit(self):
        """Clicks Submit to save vehicle."""
        if self.is_displayed(self.SUBMIT_BTN, timeout=3):
            self.click(self.SUBMIT_BTN)

    def close_add_vehicle_dialog(self):
        """Closes Add Vehicle dialog."""
        if self.is_displayed(self.CLOSE_DIALOG_BTN, timeout=2):
            self.click(self.CLOSE_DIALOG_BTN)

    def click_back(self):
        """Navigates back."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
