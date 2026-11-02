from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class SettingsPage(BasePage):
    """Page Object for App Settings (Station visibility, Notifications, Language preferences)."""

    HEADER_TXT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/header_txt' or @resource-id='com.incharz.servotech:id/header_txt']")
    BACK_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/backBtn' or @resource-id='com.incharz.servotech:id/backBtn']")

    STATION_VISIBILITY = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/charging_station_visibility_constly' or contains(@text, 'Station Visibility')]")
    NOTIFICATIONS = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/notification_setting_constly' or contains(@text, 'Notification')]")
    LANGUAGE_SETTING = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/language_setting_constly' or contains(@text, 'Language')]")
    LOCATION_PREFERENCE = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/location_preference_constly' or contains(@text, 'Location')]")

    HINDI_LAYOUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/hindiLayout' or @text='Hindi']")
    ENGLISH_LAYOUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/englishLayout' or @text='English']")
    CAPTIVE_SWITCH = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/captive_station_switch']")

    def get_header_title(self) -> str:
        """Returns the settings header title."""
        return self.get_text(self.HEADER_TXT) if self.is_displayed(self.HEADER_TXT) else ""

    def click_station_visibility(self):
        """Opens station visibility setting."""
        self.click(self.STATION_VISIBILITY)

    def click_notifications(self):
        """Opens notification preferences."""
        self.click(self.NOTIFICATIONS)

    def click_language(self):
        """Opens language settings."""
        self.click(self.LANGUAGE_SETTING)

    def select_english(self):
        """Selects English language option."""
        self.click(self.ENGLISH_LAYOUT)

    def select_hindi(self):
        """Selects Hindi language option."""
        self.click(self.HINDI_LAYOUT)

    def toggle_captive(self):
        """Toggles captive station visibility switch."""
        self.click(self.CAPTIVE_SWITCH)

    def click_back(self):
        """Navigates back."""
        self.click(self.BACK_BTN)
