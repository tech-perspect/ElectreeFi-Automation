from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class PinVerificationPage(BasePage):
    """Page Object for PIN Entry, Verification, and PIN Management."""

    PIN_BOX_1 = (AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_1Txt') or contains(@resource-id, 'pin_digit_1') or contains(@resource-id, 'otp_1')]")
    PIN_BOX_2 = (AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_2Txt') or contains(@resource-id, 'pin_digit_2') or contains(@resource-id, 'otp_2')]")
    PIN_BOX_3 = (AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_3Txt') or contains(@resource-id, 'pin_digit_3') or contains(@resource-id, 'otp_3')]")
    PIN_BOX_4 = (AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_4Txt') or contains(@resource-id, 'pin_digit_4') or contains(@resource-id, 'otp_4')]")

    VERIFY_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'verify') or contains(@resource-id, 'btnVerify') or @text='Verify' or @text='VERIFY' or @text='Submit']")
    FORGOT_PIN_LINK = (AppiumBy.XPATH, "//*[contains(@resource-id, 'forgetPin') or contains(@resource-id, 'forgotPassword') or contains(@text, 'Forgot') or contains(@text, 'Reset PIN')]")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'backToolBarButton') or contains(@resource-id, 'btnBack') or contains(@resource-id, 'back') or @content-desc='Navigate up']")

    PAGE_TITLE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'toolbar_title') or contains(@resource-id, 'title') or contains(@text, 'PIN') or contains(@text, 'Enter PIN')]")
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_MESSAGE = (AppiumBy.ID, "android:id/message")
    ALERT_OK = (AppiumBy.ID, "android:id/button1")
    ALERT_CANCEL = (AppiumBy.ID, "android:id/button2")

    def enter_pin(self, pin: str):
        """Enters 4-digit PIN across individual digit input boxes."""
        pin_str = str(pin).strip()
        boxes = [self.PIN_BOX_1, self.PIN_BOX_2, self.PIN_BOX_3, self.PIN_BOX_4]
        for idx in range(min(len(pin_str), len(boxes))):
            try:
                self.send_keys(boxes[idx], pin_str[idx])
            except Exception:
                pass

    def clear_pin(self):
        """Clears all 4 digit input boxes."""
        boxes = [self.PIN_BOX_1, self.PIN_BOX_2, self.PIN_BOX_3, self.PIN_BOX_4]
        for box in boxes:
            try:
                el = self.find_element(box)
                el.clear()
            except Exception:
                pass

    def click_verify(self):
        """Clicks the Verify or Submit PIN button."""
        self.click(self.VERIFY_BTN)

    def click_forgot_pin(self):
        """Clicks the Forgot PIN link."""
        self.click(self.FORGOT_PIN_LINK)

    def click_back(self):
        """Clicks the Back button."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)

    def is_pin_screen_displayed(self) -> bool:
        """Returns True if PIN input boxes or Verify button are displayed."""
        return self.is_displayed(self.PIN_BOX_1, timeout=5) or self.is_displayed(self.VERIFY_BTN, timeout=5)

    def get_alert_message(self) -> str:
        """Returns alert message text if present."""
        if self.is_displayed(self.ALERT_MESSAGE, timeout=3):
            return self.get_text(self.ALERT_MESSAGE)
        if self.is_displayed(self.ALERT_TITLE, timeout=3):
            return self.get_text(self.ALERT_TITLE)
        return ""
