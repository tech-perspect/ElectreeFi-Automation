from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ManageVehiclePage(BasePage):
    """Page Object for Manage Vehicles screen and Add Vehicle modal."""

    HEADER_TITLE = (AppiumBy.XPATH, "//*[contains(@text, 'Manage vehicle') or contains(@text, 'Manage Vehicle')]")
    ADD_VEHICLE_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/add_vehicle_btn' or contains(@text, 'Add Vehicle')]")
    CLOSE_DIALOG_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/closeDialog")
    NO_VEHICLE_MSG = (AppiumBy.ID, "com.electreefi.techperspect:id/not_vehicle_warning")

    # Vehicle Category Selectors
    VEHICLE_TYPE_2W = (AppiumBy.ID, "com.electreefi.techperspect:id/firstTypeImage")
    VEHICLE_TYPE_3W = (AppiumBy.ID, "com.electreefi.techperspect:id/secondTypeImage")
    VEHICLE_TYPE_4W = (AppiumBy.ID, "com.electreefi.techperspect:id/thirdTypeImage")
    VEHICLE_TYPE_HMV = (AppiumBy.ID, "com.electreefi.techperspect:id/fourthTypeImage")

    # Vehicle Form Inputs
    VEHICLE_NUMBER_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/vehicleNumber' or contains(@text, 'Registration')]")
    MANUFACTURER_SPINNER = (AppiumBy.ID, "com.electreefi.techperspect:id/manufacturerSpinner")
    MODEL_SPINNER = (AppiumBy.ID, "com.electreefi.techperspect:id/modelSpinner")
    SUBMIT_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/btnsubmit' or @text='Submit']")

    # Registered Vehicles Recycler View
    VEHICLE_LIST = (AppiumBy.ID, "com.electreefi.techperspect:id/vehicle_recycler_view")
    VEHICLE_CARDS = (AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView[@resource-id='com.electreefi.techperspect:id/vehicle_recycler_view']/android.view.ViewGroup")

    def is_manage_vehicles_displayed(self) -> bool:
        """Returns True if Manage Vehicles header or Add Vehicle button is visible."""
        return self.is_displayed(self.HEADER_TITLE, timeout=5) or self.is_displayed(self.ADD_VEHICLE_BTN, timeout=5)

    def click_add_vehicle(self):
        """Clicks the Add Vehicle button."""
        self.click(self.ADD_VEHICLE_BTN)

    def select_vehicle_category(self, category: str = "4W"):
        """Selects vehicle category icon (2W, 3W, 4W, HMV)."""
        cat_lower = category.lower()
        if "2" in cat_lower:
            self.click(self.VEHICLE_TYPE_2W)
        elif "3" in cat_lower:
            self.click(self.VEHICLE_TYPE_3W)
        elif "bus" in cat_lower or "hmv" in cat_lower:
            self.click(self.VEHICLE_TYPE_HMV)
        else:
            self.click(self.VEHICLE_TYPE_4W)

    def enter_vehicle_number(self, reg_number: str):
        """Enters vehicle license plate registration number."""
        self.send_keys(self.VEHICLE_NUMBER_INPUT, reg_number)

    def select_manufacturer(self, manufacturer_name: str):
        """Selects manufacturer from dropdown."""
        self.click(self.MANUFACTURER_SPINNER)
        self.scroll_into_view_by_text(manufacturer_name)
        locator = (AppiumBy.XPATH, f"//android.widget.CheckedTextView[contains(@text, '{manufacturer_name}')]")
        self.click(locator)

    def select_model(self, model_name: str):
        """Selects vehicle model from dropdown."""
        self.click(self.MODEL_SPINNER)
        self.scroll_into_view_by_text(model_name)
        locator = (AppiumBy.XPATH, f"//android.widget.CheckedTextView[contains(@text, '{model_name}')]")
        self.click(locator)

    def click_submit(self):
        """Clicks Submit to save vehicle."""
        self.click(self.SUBMIT_BTN)

    def close_add_vehicle_dialog(self):
        """Closes Add Vehicle dialog."""
        if self.is_displayed(self.CLOSE_DIALOG_BTN, timeout=2):
            self.click(self.CLOSE_DIALOG_BTN)
