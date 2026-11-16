import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Page Object for ElectreeFi / Charge_IN Android Login Screen."""

    # Language selection and Onboarding prompts
    LANG_ENGLISH = (AppiumBy.XPATH, "//*[contains(@resource-id, 'english_constrate_ly') or contains(@text, 'English')]")
    LANG_SUBMIT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'submitLanguageSelect') or contains(@resource-id, 'get_started_btn') or @text='Continue' or @text='Get Started']")
    INTRO_SKIP_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'skip') or @text='Skip' or @content-desc='Skip']")
    GOOGLE_CANCEL_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'cancel') or @text='Cancel' or @text='NONE OF THE ABOVE']")

    # Android OS Permission Handlers
    PERMISSION_WHILE_USING = (AppiumBy.XPATH, "//*[contains(@resource-id, 'permission_allow_foreground_only_button') or contains(@text, 'While using')]")
    PERMISSION_ONE_TIME = (AppiumBy.XPATH, "//*[contains(@resource-id, 'permission_allow_one_time_button') or contains(@text, 'Only this time')]")
    PERMISSION_ALLOW = (AppiumBy.XPATH, "//*[contains(@resource-id, 'permission_allow_button') or contains(@text, 'Allow')]")
    PERMISSION_DENY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'permission_deny_button') or contains(@text, 'Don') or contains(@text, 'Deny')]")

    # Personal Information consent modal
    INFO_ACCEPT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'accept_btn') or @text='Accept' or @text='Agree']")
    INFO_REJECT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'reject_btn') or @text='Reject' or @text='Disagree']")

    # Login Input Fields and Action Buttons
    LOGIN_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'loginID_edtxt') or contains(@resource-id, 'mobileNumber') or contains(@hint, 'Mobile Number') or contains(@text, 'Mobile Number')]")
    LOGIN_SUBMIT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'login_btn') or contains(@resource-id, 'btnLogin') or @text='Login' or @text='LOGIN' or @text='Continue']")
    SIGNUP_LINK = (AppiumBy.XPATH, "//*[contains(@resource-id, 'signup_txt') or contains(@resource-id, 'signUpLink') or contains(@text, 'Sign Up') or contains(@text, 'Register')]")
    SKIP_LOGIN_LINK = (AppiumBy.XPATH, "//*[contains(@resource-id, 'linkforskiplogin') or contains(@resource-id, 'skipLogin') or contains(@text, 'Skip Login') or contains(@text, 'Explore as Guest')]")
    GUEST_USER_PIN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'guestUserPinType')]")

    # Corporate Login Elements
    CORPORATE_LOGIN_TAB = (AppiumBy.XPATH, "//*[contains(@resource-id, 'corporate_tab') or contains(@text, 'Corporate') or contains(@text, 'Business')]")
    CORPORATE_ID_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'corporate_id') or contains(@resource-id, 'company_code') or contains(@hint, 'Corporate ID')]")
    CORPORATE_LOGIN_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'corporate_login_btn') or contains(@text, 'Corporate Login')]")

    # Aliases for cross-suite compatibility
    LOGIN_BTN = LOGIN_SUBMIT_BTN
    MOBILE_INPUT = LOGIN_INPUT

    # Country Code Dropdown
    COUNTRY_DROPDOWN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'dropDownArrow') or contains(@resource-id, 'countryPicker')]")
    COUNTRY_LIST = (AppiumBy.XPATH, "//*[contains(@resource-id, 'recyclerViewCountryCodes') or contains(@resource-id, 'countryList')]")

    # Password / OTP inputs
    PASSWORD_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'password_edtxt') or contains(@hint, 'Password')]")
    OTP_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'otp_edtxt') or contains(@resource-id, 'pinView') or contains(@hint, 'OTP')]")
    REMEMBER_ME_CHECKBOX = (AppiumBy.XPATH, "//*[contains(@resource-id, 'remember_me') or contains(@text, 'Remember')]")

    # Alert, Validation and Toast messages
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_MESSAGE = (AppiumBy.ID, "android:id/message")
    ALERT_OK_BTN = (AppiumBy.ID, "android:id/button1")
    ALERT_CANCEL_BTN = (AppiumBy.ID, "android:id/button2")
    TOAST_MSG = (AppiumBy.XPATH, "//android.widget.Toast")
    ERROR_MSG = (AppiumBy.XPATH, "//*[contains(@resource-id, 'textinput_error') or contains(@resource-id, 'error_msg') or contains(@resource-id, 'errorText')]")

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
        try:
            el = self.find_element(self.LOGIN_INPUT)
            el.clear()
        except Exception:
            pass

    def click_login(self):
        """Clicks the Login or Continue button."""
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

    def enter_corporate_id(self, corp_id: str):
        """Switches to Corporate login tab and enters corporate ID."""
        if self.is_displayed(self.CORPORATE_LOGIN_TAB, timeout=3):
            self.click(self.CORPORATE_LOGIN_TAB)
        if self.is_displayed(self.CORPORATE_ID_INPUT, timeout=3):
            self.send_keys(self.CORPORATE_ID_INPUT, corp_id)

    def click_corporate_login(self):
        """Submits corporate login."""
        if self.is_displayed(self.CORPORATE_LOGIN_BTN, timeout=3):
            self.click(self.CORPORATE_LOGIN_BTN)
        else:
            self.click_login()

    def get_alert_text(self) -> str:
        """Retrieves text from system alert dialog if present."""
        if self.is_displayed(self.ALERT_MESSAGE, timeout=3):
            return self.get_text(self.ALERT_MESSAGE)
        if self.is_displayed(self.ALERT_TITLE, timeout=3):
            return self.get_text(self.ALERT_TITLE)
        if self.is_displayed(self.ERROR_MSG, timeout=3):
            return self.get_text(self.ERROR_MSG)
        return ""

    def dismiss_alert(self):
        """Dismisses system alert dialog."""
        if self.is_displayed(self.ALERT_OK_BTN, timeout=2):
            self.click(self.ALERT_OK_BTN)
