from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class MorePage(BasePage):
    """Page Object for More / Settings / Profile screen."""

    USER_NAME = (AppiumBy.XPATH, "//*[contains(@resource-id, 'user_name_txt') or contains(@resource-id, 'tvUserName') or contains(@resource-id, 'userName')]")
    USER_MOBILE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'user_mobile_txt') or contains(@resource-id, 'tvUserMobile') or contains(@resource-id, 'userMobile')]")
    USER_EDIT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'user_edit_txt') or contains(@resource-id, 'ivEditProfile') or contains(@content-desc, 'Edit')]")
    APP_VERSION = (AppiumBy.XPATH, "//*[contains(@resource-id, 'app_version_txt') or contains(@resource-id, 'tvAppVersion') or contains(@text, 'v') or contains(@text, 'Version')]")
    LOGOUT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'logout') or contains(@resource-id, 'btnLogout') or @text='Logout' or contains(@text, 'Sign Out')]")

    MENU_CHANGE_PIN = (AppiumBy.XPATH, "//*[contains(@text, 'Change PIN') or contains(@text, 'Change Pin')]")
    MENU_WALLET = (AppiumBy.XPATH, "//*[contains(@text, 'Wallet')]")
    MENU_MANAGE_VEHICLES = (AppiumBy.XPATH, "//*[contains(@text, 'Manage vehicles') or contains(@text, 'Manage Vehicles') or contains(@text, 'Vehicles')]")
    MENU_LEGAL_DOCS = (AppiumBy.XPATH, "//*[contains(@text, 'Legal Documents') or contains(@text, 'Legal')]")
    MENU_CONTACT_US = (AppiumBy.XPATH, "//*[contains(@text, 'Contact Us') or contains(@text, 'Support')]")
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
        if self.is_displayed(self.USER_EDIT_BTN, timeout=3):
            self.click(self.USER_EDIT_BTN)

    def click_change_pin(self):
        try:
            el = self.scroll_into_view_by_text("Change PIN")
            el.click()
        except Exception:
            if self.is_displayed(self.MENU_CHANGE_PIN, timeout=3):
                self.click(self.MENU_CHANGE_PIN)

    def click_wallet(self):
        try:
            el = self.scroll_into_view_by_text("Wallet")
            el.click()
        except Exception:
            if self.is_displayed(self.MENU_WALLET, timeout=3):
                self.click(self.MENU_WALLET)

    def click_manage_vehicles(self):
        try:
            el = self.scroll_into_view_by_text("Manage vehicles")
            el.click()
        except Exception:
            if self.is_displayed(self.MENU_MANAGE_VEHICLES, timeout=3):
                self.click(self.MENU_MANAGE_VEHICLES)

    def click_legal_documents(self):
        try:
            el = self.scroll_into_view_by_text("Legal Documents")
            el.click()
        except Exception:
            if self.is_displayed(self.MENU_LEGAL_DOCS, timeout=3):
                self.click(self.MENU_LEGAL_DOCS)

    def click_contact_us(self):
        try:
            el = self.scroll_into_view_by_text("Contact Us")
            el.click()
        except Exception:
            if self.is_displayed(self.MENU_CONTACT_US, timeout=3):
                self.click(self.MENU_CONTACT_US)

    def click_faqs(self):
        try:
            el = self.scroll_into_view_by_text("FAQ")
            el.click()
        except Exception:
            if self.is_displayed(self.MENU_FAQS, timeout=3):
                self.click(self.MENU_FAQS)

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
