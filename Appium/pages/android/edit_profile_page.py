from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class EditProfilePage(BasePage):
    """Page Object for User Edit Profile screen."""

    HEADER_TITLE = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/header_txt' or @resource-id='com.incharz.servotech:id/header_txt' or @text='Edit Profile']")
    BACK_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/backBtn")
    HOME_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/help_icon")

    # Action Buttons
    UPDATE_PROFILE_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/update_profile' or @text='Update Profile' or @text='Submit']")
    DELETE_PROFILE_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/delete_profile")
    GST_PROFILE_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/bussiness_profile_btn")

    # Editable Profile Fields
    NAME_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/name_edtxt' or @resource-id='com.incharz.servotech:id/name_edtxt']")
    EMAIL_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/email_edtxt' or @resource-id='com.incharz.servotech:id/email_edtxt']")
    MOBILE_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/mobile_edtxt' or @resource-id='com.incharz.servotech:id/mobile_edtxt']")
    ADDRESS_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/address_edtxt' or @resource-id='com.incharz.servotech:id/address_edtxt']")
    DOB_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/dob_edtxt' or @resource-id='com.incharz.servotech:id/dob_edtxt']")
    ZIP_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/zip_code_edtxt' or @resource-id='com.incharz.servotech:id/zip_code_edtxt']")

    # Dropdowns & Pickers
    STATE_DROPDOWN = (AppiumBy.XPATH, "//*[@resource-id='android:id/text1']")
    STATE_ITEMS = (AppiumBy.XPATH, "//android.widget.CheckedTextView[@resource-id='android:id/text1']")

    # Toast & Alert
    TOAST_MSG = (AppiumBy.XPATH, "//android.widget.Toast")

    def is_edit_profile_screen_displayed(self) -> bool:
        """Returns True if Edit Profile title or Name input is visible."""
        return self.is_displayed(self.HEADER_TITLE, timeout=5) or self.is_displayed(self.NAME_INPUT, timeout=5)

    def get_name(self) -> str:
        return self.get_text(self.NAME_INPUT) if self.is_displayed(self.NAME_INPUT) else ""

    def get_email(self) -> str:
        return self.get_text(self.EMAIL_INPUT) if self.is_displayed(self.EMAIL_INPUT) else ""

    def get_mobile(self) -> str:
        return self.get_text(self.MOBILE_INPUT) if self.is_displayed(self.MOBILE_INPUT) else ""

    def set_name(self, name: str):
        self.send_keys(self.NAME_INPUT, name)

    def set_email(self, email: str):
        self.send_keys(self.EMAIL_INPUT, email)

    def set_address(self, address: str):
        self.scroll_into_view_by_text("Address")
        self.send_keys(self.ADDRESS_INPUT, address)

    def set_zip_code(self, zip_code: str):
        self.scroll_into_view_by_text("Zip")
        self.send_keys(self.ZIP_INPUT, zip_code)

    def click_update_profile(self):
        self.scroll_into_view_by_text("Update Profile")
        self.click(self.UPDATE_PROFILE_BTN)

    def click_back(self):
        self.click(self.BACK_BTN)
