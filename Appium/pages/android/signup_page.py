import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class SignUpPage(BasePage):
    """
    Page Object for User Registration / Sign Up screen.
    Compatible with both ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
    """

    # Navigation & Header
    HEADER_TITLE = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/toolbarTitle') or contains(@resource-id, ':id/title') or contains(@text, 'Registration') or contains(@text, 'Sign Up') or contains(@text, 'Register')]")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/backToolBarButton') or contains(@resource-id, ':id/backBtn') or contains(@content-desc, 'Back') or contains(@content-desc, 'Navigate up')]")

    # Account Type Selection
    RADIO_SELF = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/radioButtonSelf') or contains(@text, 'Self') or contains(@text, 'Individual')]")
    RADIO_CORPORATE = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/radioButtonCorporate') or contains(@text, 'Corporate')]")

    # Form Fields
    NAME_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/appCompatEditText') or contains(@resource-id, ':id/nameEditText') or contains(@hint, 'Name') or contains(@hint, 'Enter your Name')]")
    MOBILE_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/enterMobileNumberEditText') or contains(@resource-id, ':id/mobileEditText') or contains(@hint, 'Mobile') or contains(@hint, 'Phone')]")
    EMAIL_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/emailCompatEditText') or contains(@resource-id, ':id/emailEditText') or contains(@hint, 'Email')]")

    # Country Selector
    COUNTRY_DROPDOWN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/dropDownArrow') or contains(@resource-id, ':id/countryCode')]")
    COUNTRY_INDIA = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/recyclerViewCountryCodes')]//android.view.ViewGroup[1] | //*[contains(@text, 'India') or contains(@text, '+91')]")

    # Agreements & Consents
    TERMS_CHECKBOX = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/checkBox') or @class='android.widget.CheckBox']")
    TERMS_TEXT = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/checkBoxText') or contains(@text, 'terms') or contains(@text, 'agree')]")
    CONSENT_CHECKBOX = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/consentCheckBox') or contains(@resource-id, ':id/dataConsent')]")

    # Action Buttons
    REGISTER_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/continueButton') or contains(@resource-id, ':id/registerButton') or contains(@resource-id, ':id/submitButton') or @text='Register' or @text='Continue']")
    SET_PIN_NOW_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/pinSelect') or contains(@text, 'Set PIN Now') or contains(@text, 'Set PIN')]")
    DONT_SET_PIN_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/otpSelect') or contains(@text, 'Don') or contains(@text, 'Later') or contains(@text, 'Not Now')]")

    # PIN Boxes
    PIN_BOX_1 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/edt_1Txt') or contains(@resource-id, ':id/pinDigit1')]")
    PIN_BOX_2 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/edt_2Txt') or contains(@resource-id, ':id/pinDigit2')]")
    PIN_BOX_3 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/edt_3Txt') or contains(@resource-id, ':id/pinDigit3')]")
    PIN_BOX_4 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/edt_4Txt') or contains(@resource-id, ':id/pinDigit4')]")

    # Re-enter PIN Boxes
    REPIN_BOX_1 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/re_edt_1Txt') or contains(@resource-id, ':id/reEnterPin1')]")
    REPIN_BOX_2 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/re_edt_2Txt') or contains(@resource-id, ':id/reEnterPin2')]")
    REPIN_BOX_3 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/re_edt_3Txt') or contains(@resource-id, ':id/reEnterPin3')]")
    REPIN_BOX_4 = (AppiumBy.XPATH, "//*[contains(@resource-id, ':id/re_edt_4Txt') or contains(@resource-id, ':id/reEnterPin4')]")

    # Policy and Agreement Links
    PRIVACY_POLICY_LINK = (AppiumBy.XPATH, "//*[contains(@text, 'Privacy Policy') or contains(@text, 'privacy policy')]")
    TERMS_CONDITIONS_LINK = (AppiumBy.XPATH, "//*[contains(@text, 'Terms') or contains(@text, 'terms & conditions') or contains(@text, 'Terms of Use')]")
    REFUND_POLICY_LINK = (AppiumBy.XPATH, "//*[contains(@text, 'Refund Policy') or contains(@text, 'refund policy')]")

    # Alerts & Dialogs
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_MSG = (AppiumBy.ID, "android:id/message")
    ALERT_OK = (AppiumBy.ID, "android:id/button1")
    TOAST_MSG = (AppiumBy.XPATH, "//android.widget.Toast")

    def is_signup_screen_displayed(self, timeout: int = 5) -> bool:
        """Returns True if SignUp title or Mobile / Name input is visible."""
        return (self.is_displayed(self.HEADER_TITLE, timeout=timeout) or
                self.is_displayed(self.MOBILE_INPUT, timeout=timeout) or
                self.is_displayed(self.NAME_INPUT, timeout=timeout))

    def get_page_title(self) -> str:
        """Returns the title text of the registration screen."""
        if self.is_displayed(self.HEADER_TITLE, timeout=3):
            return self.get_text(self.HEADER_TITLE)
        return ""

    def select_account_type(self, account_type: str = "self"):
        """Selects Individual (Self) or Corporate account type."""
        if "corp" in account_type.lower():
            if self.is_displayed(self.RADIO_CORPORATE, timeout=2):
                self.click(self.RADIO_CORPORATE)
        else:
            if self.is_displayed(self.RADIO_SELF, timeout=2):
                self.click(self.RADIO_SELF)

    def has_name_field(self) -> bool:
        """Checks if the Name field is present on this app build."""
        return self.is_displayed(self.NAME_INPUT, timeout=3)

    def enter_full_name(self, name: str):
        """Enters name into Full Name input field if present."""
        if self.has_name_field():
            self.send_keys(self.NAME_INPUT, name)

    def get_name_value(self) -> str:
        """Returns current text in Name input field."""
        if self.has_name_field():
            return self.get_text(self.NAME_INPUT)
        return ""

    def get_name_placeholder(self) -> str:
        """Returns placeholder or hint of Name input field."""
        if self.has_name_field():
            el = self.find_element(self.NAME_INPUT)
            return (el.get_attribute("hint") or el.text or "").strip()
        return ""

    def clear_name(self):
        """Clears the Name input field."""
        if self.has_name_field():
            try:
                el = self.find_element(self.NAME_INPUT)
                el.clear()
            except Exception:
                pass

    def select_country_india(self):
        """Selects India from country code dropdown if present."""
        if self.is_displayed(self.COUNTRY_DROPDOWN, timeout=2):
            self.click(self.COUNTRY_DROPDOWN)
            time.sleep(0.5)
            if self.is_displayed(self.COUNTRY_INDIA, timeout=3):
                self.click(self.COUNTRY_INDIA)

    def enter_mobile_number(self, mobile: str):
        """Enters mobile number into phone field."""
        if self.is_displayed(self.MOBILE_INPUT, timeout=3):
            self.send_keys(self.MOBILE_INPUT, mobile)

    def get_mobile_value(self) -> str:
        """Returns current text in Mobile input field."""
        if self.is_displayed(self.MOBILE_INPUT, timeout=3):
            return self.get_text(self.MOBILE_INPUT)
        return ""

    def get_mobile_placeholder(self) -> str:
        """Returns placeholder or hint of Mobile input field."""
        if self.is_displayed(self.MOBILE_INPUT, timeout=3):
            el = self.find_element(self.MOBILE_INPUT)
            return (el.get_attribute("hint") or el.text or "").strip()
        return ""

    def clear_mobile(self):
        """Clears the Mobile input field."""
        if self.is_displayed(self.MOBILE_INPUT, timeout=3):
            try:
                el = self.find_element(self.MOBILE_INPUT)
                el.clear()
            except Exception:
                pass

    def enter_email(self, email: str):
        """Enters email address if field is present."""
        if self.is_displayed(self.EMAIL_INPUT, timeout=2):
            self.send_keys(self.EMAIL_INPUT, email)

    def toggle_terms_agreement(self, accept: bool = True):
        """Ensures Terms & Conditions checkbox matches the requested state."""
        if self.is_displayed(self.TERMS_CHECKBOX, timeout=3):
            el = self.find_element(self.TERMS_CHECKBOX)
            is_checked = el.get_attribute("checked") == "true"
            if is_checked != accept:
                el.click()
                time.sleep(0.3)

    def is_terms_checked(self) -> bool:
        """Returns whether the Terms checkbox is currently checked."""
        if self.is_displayed(self.TERMS_CHECKBOX, timeout=2):
            el = self.find_element(self.TERMS_CHECKBOX)
            return el.get_attribute("checked") == "true"
        return False

    def get_terms_text(self) -> str:
        """Returns the agreement label text."""
        if self.is_displayed(self.TERMS_TEXT, timeout=3):
            return self.get_text(self.TERMS_TEXT)
        return ""

    def get_register_button_text(self) -> str:
        """Returns the text on the Register / Continue button."""
        if self.is_displayed(self.REGISTER_BTN, timeout=3):
            return self.get_text(self.REGISTER_BTN)
        return ""

    def click_register(self):
        """Clicks Register / Continue button."""
        if self.is_displayed(self.REGISTER_BTN, timeout=3):
            self.click(self.REGISTER_BTN)

    def click_register_rapidly(self, times: int = 4):
        """Clicks Register button multiple times in rapid succession."""
        if self.is_displayed(self.REGISTER_BTN, timeout=3):
            el = self.find_element(self.REGISTER_BTN)
            for _ in range(times):
                try:
                    el.click()
                except Exception:
                    break

    def click_set_pin_now(self):
        """Clicks Set PIN Now button if prompt appears."""
        if self.is_displayed(self.SET_PIN_NOW_BTN, timeout=5):
            self.click(self.SET_PIN_NOW_BTN)

    def click_dont_set_pin(self):
        """Clicks Don't Set PIN Now (or Set Later) button."""
        if self.is_displayed(self.DONT_SET_PIN_BTN, timeout=5):
            self.click(self.DONT_SET_PIN_BTN)

    def enter_pin_digits(self, pin: str):
        """Enters 4-digit PIN into first PIN boxes."""
        boxes = [self.PIN_BOX_1, self.PIN_BOX_2, self.PIN_BOX_3, self.PIN_BOX_4]
        pin_clean = str(pin).strip()
        for idx in range(min(len(pin_clean), len(boxes))):
            if self.is_displayed(boxes[idx], timeout=2):
                self.send_keys(boxes[idx], pin_clean[idx])

    def reenter_pin_digits(self, pin: str):
        """Re-enters 4-digit PIN into confirmation PIN boxes."""
        boxes = [self.REPIN_BOX_1, self.REPIN_BOX_2, self.REPIN_BOX_3, self.REPIN_BOX_4]
        pin_clean = str(pin).strip()
        for idx in range(min(len(pin_clean), len(boxes))):
            if self.is_displayed(boxes[idx], timeout=2):
                self.send_keys(boxes[idx], pin_clean[idx])

    def click_privacy_policy_link(self):
        """Clicks Privacy Policy link."""
        if self.is_displayed(self.PRIVACY_POLICY_LINK, timeout=3):
            self.click(self.PRIVACY_POLICY_LINK)

    def click_terms_link(self):
        """Clicks Terms and Conditions link."""
        if self.is_displayed(self.TERMS_CONDITIONS_LINK, timeout=3):
            self.click(self.TERMS_CONDITIONS_LINK)

    def click_back(self):
        """Clicks Back toolbar button."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
        else:
            try:
                self.driver.back()
            except Exception:
                pass

    def get_alert_message(self, timeout: int = 3) -> str:
        """Returns text of validation alert dialog or toast message."""
        if self.is_displayed(self.ALERT_MSG, timeout=timeout):
            return self.get_text(self.ALERT_MSG)
        if self.is_displayed(self.ALERT_TITLE, timeout=timeout):
            return self.get_text(self.ALERT_TITLE)
        if self.is_displayed(self.TOAST_MSG, timeout=timeout):
            return self.get_text(self.TOAST_MSG)
        return ""

    def dismiss_alert(self):
        """Dismisses the open alert popup by clicking OK."""
        if self.is_displayed(self.ALERT_OK, timeout=2):
            self.click(self.ALERT_OK)
