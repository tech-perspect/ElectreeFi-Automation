import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class SettingsPage(BasePage):
    """
    Page Object for App Settings screen.
    Compatible with both ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
    """

    # Navigation & Header
    HEADER_TXT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/header_txt') or contains(@resource-id, ':id/toolbarTitle') or contains(@text, 'Settings')]")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/backBtn') or contains(@resource-id, ':id/backToolBarButton') or contains(@content-desc, 'Back') or contains(@content-desc, 'Navigate up')]")

    # Settings Categories
    STATION_VISIBILITY = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/charging_station_visibility_constly') or contains(@text, 'Station Visibility') or contains(@text, 'Charging Station Visibility')]")
    NOTIFICATIONS = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/notification_setting_constly') or contains(@text, 'Notification')]")
    LANGUAGE_SETTING = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/language_setting_constly') or contains(@text, 'Language')]")
    LOCATION_PREFERENCE = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/location_preference_constly') or contains(@text, 'Location')]")

    # Language Options
    ENGLISH_LAYOUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/englishLayout') or contains(@text, 'English')]")
    HINDI_LAYOUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/hindiLayout') or contains(@text, 'Hindi')]")
    ARABIC_LAYOUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/arabicLayout') or contains(@text, 'Arabic')]")

    # Switches & Toggles
    CAPTIVE_SWITCH = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/captive_station_switch') or contains(@resource-id, ':id/switch_captive') or @class='android.widget.Switch']")
    NOTIFICATION_SWITCH = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/notification_switch') or contains(@resource-id, ':id/switch_notification') or @class='android.widget.Switch']")

    # Legacy Compatibility Aliases
    PAGE_TITLE = HEADER_TXT
    BACK_BUTTON = BACK_BTN

    def is_settings_screen_displayed(self, timeout: int = 5) -> bool:
        """Returns True if Settings header or setting categories are visible."""
        return (self.is_displayed(self.HEADER_TXT, timeout=timeout) or
                self.is_displayed(self.STATION_VISIBILITY, timeout=timeout) or
                self.is_displayed(self.LANGUAGE_SETTING, timeout=timeout))

    def get_header_title(self) -> str:
        """Returns the settings screen header title."""
        if self.is_displayed(self.HEADER_TXT, timeout=3):
            return self.get_text(self.HEADER_TXT)
        return ""

    def click_station_visibility(self):
        """Opens station visibility setting."""
        if self.is_displayed(self.STATION_VISIBILITY, timeout=3):
            self.click(self.STATION_VISIBILITY)

    def click_notifications(self):
        """Opens notification preferences."""
        if self.is_displayed(self.NOTIFICATIONS, timeout=3):
            self.click(self.NOTIFICATIONS)

    def click_language(self):
        """Opens language preferences setting."""
        if self.is_displayed(self.LANGUAGE_SETTING, timeout=3):
            self.click(self.LANGUAGE_SETTING)

    def click_location_preference(self):
        """Opens location preference setting."""
        if self.is_displayed(self.LOCATION_PREFERENCE, timeout=3):
            self.click(self.LOCATION_PREFERENCE)

    def select_english(self):
        """Selects English language option."""
        if self.is_displayed(self.ENGLISH_LAYOUT, timeout=3):
            self.click(self.ENGLISH_LAYOUT)

    def select_hindi(self):
        """Selects Hindi language option."""
        if self.is_displayed(self.HINDI_LAYOUT, timeout=3):
            self.click(self.HINDI_LAYOUT)

    def select_arabic(self):
        """Selects Arabic language option."""
        if self.is_displayed(self.ARABIC_LAYOUT, timeout=3):
            self.click(self.ARABIC_LAYOUT)

    def toggle_captive(self):
        """Toggles captive station visibility switch."""
        if self.is_displayed(self.CAPTIVE_SWITCH, timeout=3):
            self.click(self.CAPTIVE_SWITCH)

    def toggle_notifications(self):
        """Toggles notification preference switch."""
        if self.is_displayed(self.NOTIFICATION_SWITCH, timeout=3):
            self.click(self.NOTIFICATION_SWITCH)

    def click_back(self):
        """Clicks Back toolbar button."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
        else:
            try:
                self.driver.back()
            except Exception:
                pass
