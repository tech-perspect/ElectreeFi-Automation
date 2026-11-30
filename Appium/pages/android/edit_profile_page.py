import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class EditProfilePage(BasePage):
    """
    Page Object for User Edit Profile screen.
    Compatible with both ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
    """

    # Navigation & Header
    HEADER_TITLE = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/header_txt') or contains(@resource-id, ':id/toolbarTitle') or contains(@text, 'Edit Profile') or contains(@text, 'Profile Details')]")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/backBtn') or contains(@resource-id, ':id/backToolBarButton') or contains(@content-desc, 'Back') or contains(@content-desc, 'Navigate up')]")
    HOME_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/help_icon') or contains(@resource-id, ':id/homeBtn')]")

    # Tabs (Personal / Business Profile)
    PERSONAL_TAB = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/personal_profile_btn') or contains(@text, 'Personal')]")
    BUSINESS_TAB = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/bussiness_profile_btn') or contains(@text, 'Business')]")

    # Editable Profile Fields
    NAME_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/name_edtxt') or contains(@resource-id, ':id/nameEditText') or contains(@hint, 'Name') or contains(@hint, 'Full Name')]")
    EMAIL_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/email_edtxt') or contains(@resource-id, ':id/emailEditText') or contains(@hint, 'Email')]")
    MOBILE_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/mobile_edtxt') or contains(@resource-id, ':id/mobileEditText') or contains(@hint, 'Mobile') or contains(@hint, 'Phone')]")
    ADDRESS_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/address_edtxt') or contains(@resource-id, ':id/addressEditText') or contains(@hint, 'Address')]")
    DOB_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/dob_edtxt') or contains(@hint, 'DOB') or contains(@hint, 'Date of Birth')]")
    STATE_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/state_edtxt') or contains(@resource-id, ':id/state') or @resource-id='android:id/text1']")
    CITY_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/city_edtxt') or contains(@resource-id, ':id/city') or contains(@hint, 'City')]")
    ZIP_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/zip_code_edtxt') or contains(@resource-id, ':id/pincode') or contains(@hint, 'Zip') or contains(@hint, 'Pin')]")

    # Business / GST Fields
    GST_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/gst_edtxt') or contains(@resource-id, ':id/gstNumber') or contains(@hint, 'GST')]")
    COMPANY_NAME_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/company_name_edtxt') or contains(@hint, 'Company Name')]")
    COMPANY_ADDRESS_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/company_address_edtxt') or contains(@hint, 'Company Address')]")
    SAME_AS_DEFAULT_CHECKBOX = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/company_address_chk') or contains(@resource-id, ':id/same_as_default_chk') or contains(@text, 'Same as')]")

    # Action Buttons
    UPDATE_PROFILE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/update_profile') or contains(@resource-id, ':id/submitButton') or @text='Update Profile' or @text='Submit' or @text='Save']")
    CANCEL_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/cancel_btn') or @text='Cancel']")
    DELETE_PROFILE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/delete_profile') or contains(@text, 'Delete Account')]")

    # Alerts & Toasts
    TOAST_MSG = (AppiumBy.XPATH, "//android.widget.Toast")
    ALERT_MSG = (AppiumBy.ID, "android:id/message")
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_OK = (AppiumBy.ID, "android:id/button1")

    # Alias for legacy compatibility
    SAVE_BUTTON = UPDATE_PROFILE_BTN

    def is_edit_profile_screen_displayed(self, timeout: int = 5) -> bool:
        """Returns True if Edit Profile title or Name input is visible."""
        return (self.is_displayed(self.HEADER_TITLE, timeout=timeout) or
                self.is_displayed(self.NAME_INPUT, timeout=timeout) or
                self.is_displayed(self.EMAIL_INPUT, timeout=timeout))

    def get_header_text(self) -> str:
        """Returns the header text of the screen."""
        if self.is_displayed(self.HEADER_TITLE, timeout=3):
            return self.get_text(self.HEADER_TITLE)
        return ""

    def get_name(self) -> str:
        """Returns the current value in Name field."""
        if self.is_displayed(self.NAME_INPUT, timeout=3):
            return self.get_text(self.NAME_INPUT)
        return ""

    def get_email(self) -> str:
        """Returns the current value in Email field."""
        if self.is_displayed(self.EMAIL_INPUT, timeout=3):
            return self.get_text(self.EMAIL_INPUT)
        return ""

    def get_mobile(self) -> str:
        """Returns the current value in Mobile field."""
        if self.is_displayed(self.MOBILE_INPUT, timeout=3):
            return self.get_text(self.MOBILE_INPUT)
        return ""

    def set_name(self, name: str):
        """Enters name into Name input field."""
        if self.is_displayed(self.NAME_INPUT, timeout=3):
            self.send_keys(self.NAME_INPUT, name)

    def set_email(self, email: str):
        """Enters email into Email input field."""
        if self.is_displayed(self.EMAIL_INPUT, timeout=3):
            self.send_keys(self.EMAIL_INPUT, email)

    def set_address(self, address: str):
        """Enters address into Address input field."""
        try:
            self.scroll_into_view_by_text("Address")
        except Exception:
            pass
        if self.is_displayed(self.ADDRESS_INPUT, timeout=3):
            self.send_keys(self.ADDRESS_INPUT, address)

    def set_city(self, city: str):
        """Enters city into City input field."""
        if self.is_displayed(self.CITY_INPUT, timeout=2):
            self.send_keys(self.CITY_INPUT, city)

    def set_zip_code(self, zip_code: str):
        """Enters postal code into Zip Code input field."""
        try:
            self.scroll_into_view_by_text("Zip")
        except Exception:
            pass
        if self.is_displayed(self.ZIP_INPUT, timeout=3):
            self.send_keys(self.ZIP_INPUT, zip_code)

    def set_gst_number(self, gst: str):
        """Enters GST identification number into business field."""
        if self.is_displayed(self.BUSINESS_TAB, timeout=2):
            self.click(self.BUSINESS_TAB)
            time.sleep(0.5)
        try:
            self.scroll_into_view_by_text("GST")
        except Exception:
            pass
        if self.is_displayed(self.GST_INPUT, timeout=3):
            self.send_keys(self.GST_INPUT, gst)

    def set_company_name(self, company_name: str):
        """Enters company name into business field."""
        if self.is_displayed(self.COMPANY_NAME_INPUT, timeout=3):
            self.send_keys(self.COMPANY_NAME_INPUT, company_name)

    def click_update_profile(self):
        """Clicks Update Profile / Submit button."""
        try:
            self.scroll_into_view_by_text("Update Profile")
        except Exception:
            pass
        if self.is_displayed(self.UPDATE_PROFILE_BTN, timeout=3):
            self.click(self.UPDATE_PROFILE_BTN)

    def click_back(self):
        """Clicks Back toolbar button."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
        else:
            try:
                self.driver.back()
            except Exception:
                pass

    def get_alert_or_toast_message(self, timeout: int = 3) -> str:
        """Returns confirmation or validation message text."""
        if self.is_displayed(self.TOAST_MSG, timeout=timeout):
            return self.get_text(self.TOAST_MSG)
        if self.is_displayed(self.ALERT_MSG, timeout=timeout):
            return self.get_text(self.ALERT_MSG)
        if self.is_displayed(self.ALERT_TITLE, timeout=timeout):
            return self.get_text(self.ALERT_TITLE)
        return ""

    def dismiss_alert(self):
        """Dismisses active alert modal."""
        if self.is_displayed(self.ALERT_OK, timeout=2):
            self.click(self.ALERT_OK)
