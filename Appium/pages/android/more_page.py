from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class MorePage(BasePage):
    """Page Object for More / Settings / Profile screen."""

    USER_NAME = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/user_name_txt' or @resource-id='com.incharz.servotech:id/user_name_txt']")
    USER_MOBILE = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/user_mobile_txt' or @resource-id='com.incharz.servotech:id/user_mobile_txt']")
    USER_EDIT_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/user_edit_txt' or @resource-id='com.incharz.servotech:id/user_edit_txt']")
    APP_VERSION = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/app_version_txt' or @resource-id='com.incharz.servotech:id/app_version_txt']")
    LOGOUT_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/logout' or @resource-id='com.incharz.servotech:id/logout' or @text='Logout']")

    MENU_CHANGE_PIN = (AppiumBy.XPATH, "//*[@text='Change PIN']")
    MENU_WALLET = (AppiumBy.XPATH, "//*[@text='Wallet']")
    MENU_MANAGE_VEHICLES = (AppiumBy.XPATH, "//*[@text='Manage vehicles']")
    MENU_LEGAL_DOCS = (AppiumBy.XPATH, "//*[@text='Legal Documents']")
    MENU_CONTACT_US = (AppiumBy.XPATH, "//*[@text='Contact Us']")
    MENU_FAQS = (AppiumBy.XPATH, "//*[contains(@text, 'FAQ')]")

    def get_user_name(self) -> str:
        return self.get_text(self.USER_NAME) if self.is_displayed(self.USER_NAME) else ""

    def get_user_mobile(self) -> str:
        return self.get_text(self.USER_MOBILE) if self.is_displayed(self.USER_MOBILE) else ""

    def get_app_version(self) -> str:
        try:
            self.scroll_into_view_by_text("App version")
        except Exception:
            pass
        return self.get_text(self.APP_VERSION) if self.is_displayed(self.APP_VERSION) else ""

    def click_edit_profile(self):
        self.click(self.USER_EDIT_BTN)

    def click_change_pin(self):
        el = self.scroll_into_view_by_text("Change PIN")
        el.click()

    def click_wallet(self):
        el = self.scroll_into_view_by_text("Wallet")
        el.click()

    def click_manage_vehicles(self):
        el = self.scroll_into_view_by_text("Manage vehicles")
        el.click()

    def click_legal_documents(self):
        el = self.scroll_into_view_by_text("Legal Documents")
        el.click()

    def click_contact_us(self):
        el = self.scroll_into_view_by_text("Contact Us")
        el.click()

    def click_faqs(self):
        el = self.scroll_into_view_by_text("FAQ")
        el.click()

    def is_menu_visible(self, text: str) -> bool:
        try:
            el = self.scroll_into_view_by_text(text)
            return el is not None and el.is_displayed()
        except Exception:
            return False

    def is_logout_visible(self) -> bool:
        try:
            el = self.scroll_into_view_by_text("Logout")
            return el is not None and el.is_displayed()
        except Exception:
            return self.is_displayed(self.LOGOUT_BTN)

