import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Page Object for ElectreeFi / Charge_IN Android Login Screen."""

    # Language selection & Onboarding prompts
    LANG_ENGLISH = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/english_constrate_ly' or contains(@text, 'English')]")
    LANG_SUBMIT_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/submitLanguageSelect' or @resource-id='com.electreefi.techperspect:id/get_started_btn']")
    INTRO_SKIP_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/skip' or @text='Skip']")
    GOOGLE_CANCEL_BTN = (AppiumBy.ID, "com.google.android.gms:id/cancel")

    # Android OS Permission Handlers
    PERMISSION_WHILE_USING = (AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_foreground_only_button")
    PERMISSION_ONE_TIME = (AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_one_time_button")
    PERMISSION_ALLOW = (AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_button")
    PERMISSION_DENY = (AppiumBy.ID, "com.android.permissioncontroller:id/permission_deny_button")

    # Personal Information consent modal
    INFO_ACCEPT_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/accept_btn")
    INFO_REJECT_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/reject_btn")

    # Login Input Fields & Action Buttons
    LOGIN_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/loginID_edtxt' or @resource-id='com.incharz.servotech:id/loginID_edtxt']")
    LOGIN_SUBMIT_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/login_btn' or @resource-id='com.incharz.servotech:id/login_btn']")
    SIGNUP_LINK = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/signup_txt' or contains(@text, 'Sign Up')]")
    SKIP_LOGIN_LINK = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/linkforskiplogin' or contains(@text, 'Skip')]")
    GUEST_USER_PIN = (AppiumBy.ID, "com.electreefi.techperspect:id/guestUserPinType")

    # Country Code Dropdown
    COUNTRY_DROPDOWN = (AppiumBy.ID, "com.electreefi.techperspect:id/dropDownArrow")
    COUNTRY_LIST = (AppiumBy.ID, "com.electreefi.techperspect:id/recyclerViewCountryCodes")

    # Alert & Toast messages
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_MESSAGE = (AppiumBy.ID, "android:id/message")
    ALERT_OK_BTN = (AppiumBy.ID, "android:id/button1")
    TOAST_MSG = (AppiumBy.XPATH, "//android.widget.Toast")

    def handle_initial_screens(self):
        """Dismisses language selection, intros, and OS permission popups if displayed."""
        if self.is_displayed(self.GOOGLE_CANCEL_BTN, timeout=2):
            try:
                self.click(self.GOOGLE_CANCEL_BTN)
            except Exception:
                pass

        if self.is_displayed(self.INTRO_SKIP_BTN, timeout=2):
            try:
                self.click(self.INTRO_SKIP_BTN)
            except Exception:
                pass

        if self.is_displayed(self.LANG_ENGLISH, timeout=2):
            try:
                self.click(self.LANG_ENGLISH)
                if self.is_displayed(self.LANG_SUBMIT_BTN, timeout=2):
                    self.click(self.LANG_SUBMIT_BTN)
            except Exception:
                pass

        # Handle OS runtime permissions
        for perm_locator in [self.PERMISSION_WHILE_USING, self.PERMISSION_ALLOW]:
            if self.is_displayed(perm_locator, timeout=2):
                try:
                    self.click(perm_locator)
                except Exception:
                    pass

        # Accept terms / personal info modal if shown
        if self.is_displayed(self.INFO_ACCEPT_BTN, timeout=2):
            try:
                self.click(self.INFO_ACCEPT_BTN)
            except Exception:
                pass

    def enter_mobile_number(self, mobile_number: str):
        """Enters mobile number into login input field."""
        self.send_keys(self.LOGIN_INPUT, mobile_number)

    def clear_mobile_number(self):
        """Clears the mobile number field."""
        el = self.find_element(self.LOGIN_INPUT)
        el.clear()

    def click_login(self):
        """Clicks the Login / Continue button."""
        self.click(self.LOGIN_SUBMIT_BTN)

    def click_signup(self):
        """Clicks the Sign Up link."""
        self.click(self.SIGNUP_LINK)

    def click_skip_login(self):
        """Clicks the Skip Login link."""
        self.click(self.SKIP_LOGIN_LINK)

    def is_login_screen_displayed(self) -> bool:
        """Returns True if Login input or button is visible."""
        return self.is_displayed(self.LOGIN_INPUT, timeout=5) or self.is_displayed(self.LOGIN_SUBMIT_BTN, timeout=5)

    def get_alert_text(self) -> str:
        """Retrieves text from system alert dialog if present."""
        if self.is_displayed(self.ALERT_MESSAGE, timeout=3):
            return self.get_text(self.ALERT_MESSAGE)
        if self.is_displayed(self.ALERT_TITLE, timeout=3):
            return self.get_text(self.ALERT_TITLE)
        return ""

    def dismiss_alert(self):
        """Dismisses system alert dialog."""
        if self.is_displayed(self.ALERT_OK_BTN, timeout=2):
            self.click(self.ALERT_OK_BTN)
