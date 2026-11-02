from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class SignUpPage(BasePage):
    """Page Object for User Registration / Sign Up screen."""

    HEADER_TITLE = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/toolbarTitle' or contains(@text, 'Sign Up') or contains(@text, 'Register')]")
    BACK_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/backToolBarButton")

    # Account Type Selection
    RADIO_SELF = (AppiumBy.ID, "com.electreefi.techperspect:id/radioButtonSelf")
    RADIO_CORPORATE = (AppiumBy.ID, "com.electreefi.techperspect:id/radioButtonCorporate")

    # Registration Inputs
    NAME_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/appCompatEditText' or @resource-id='com.incharz.servotech:id/appCompatEditText']")
    MOBILE_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/enterMobileNumberEditText' or @resource-id='com.incharz.servotech:id/enterMobileNumberEditText']")
    EMAIL_INPUT = (AppiumBy.ID, "com.electreefi.techperspect:id/emailCompatEditText")

    # Consent & Agreements
    TERMS_CHECKBOX = (AppiumBy.ID, "com.electreefi.techperspect:id/checkBox")
    TERMS_TEXT = (AppiumBy.ID, "com.electreefi.techperspect:id/checkBoxText")

    # Action Buttons
    CONTINUE_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/continueButton' or @text='Continue']")
    OTP_OPTION = (AppiumBy.ID, "com.electreefi.techperspect:id/otpSelect")
    PIN_OPTION = (AppiumBy.ID, "com.electreefi.techperspect:id/pinSelect")

    # Alerts & Dialogs
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_MSG = (AppiumBy.ID, "android:id/message")
    ALERT_OK = (AppiumBy.ID, "android:id/button1")

    def is_signup_screen_displayed(self) -> bool:
        """Returns True if SignUp title or Name input is visible."""
        return self.is_displayed(self.HEADER_TITLE, timeout=5) or self.is_displayed(self.NAME_INPUT, timeout=5)

    def select_account_type(self, account_type: str = "self"):
        """Selects Individual (Self) or Corporate account type."""
        if "corp" in account_type.lower():
            self.click(self.RADIO_CORPORATE)
        else:
            self.click(self.RADIO_SELF)

    def enter_full_name(self, name: str):
        """Enters name into Full Name input field."""
        self.send_keys(self.NAME_INPUT, name)

    def enter_mobile_number(self, mobile: str):
        """Enters mobile number into phone field."""
        self.send_keys(self.MOBILE_INPUT, mobile)

    def enter_email(self, email: str):
        """Enters email address if field is present."""
        if self.is_displayed(self.EMAIL_INPUT, timeout=2):
            self.send_keys(self.EMAIL_INPUT, email)

    def toggle_terms_agreement(self, accept: bool = True):
        """Ensures Terms & Conditions checkbox is checked or unchecked."""
        if self.is_displayed(self.TERMS_CHECKBOX, timeout=3):
            # Android checkbox toggle
            self.click(self.TERMS_CHECKBOX)

    def click_continue(self):
        """Clicks Continue to proceed with registration."""
        self.click(self.CONTINUE_BTN)

    def click_back(self):
        """Clicks Back toolbar button."""
        self.click(self.BACK_BTN)

    def get_alert_message(self) -> str:
        """Returns text of validation alert dialog."""
        if self.is_displayed(self.ALERT_MSG, timeout=3):
            return self.get_text(self.ALERT_MSG)
        if self.is_displayed(self.ALERT_TITLE, timeout=3):
            return self.get_text(self.ALERT_TITLE)
        return ""
