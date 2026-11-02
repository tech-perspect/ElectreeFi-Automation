from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class PinVerificationPage(BasePage):
    """Page Object for PIN Entry, Verification, and PIN Management."""

    PIN_BOX_1 = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/edt_1Txt' or @resource-id='com.incharz.servotech:id/edt_1Txt']")
    PIN_BOX_2 = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/edt_2Txt' or @resource-id='com.incharz.servotech:id/edt_2Txt']")
    PIN_BOX_3 = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/edt_3Txt' or @resource-id='com.incharz.servotech:id/edt_3Txt']")
    PIN_BOX_4 = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/edt_4Txt' or @resource-id='com.incharz.servotech:id/edt_4Txt']")

    VERIFY_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/verify' or @resource-id='com.incharz.servotech:id/verify' or @text='Verify']")
    FORGOT_PIN_LINK = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/forgetPin' or @resource-id='com.electreefi.techperspect:id/forgotPassword' or contains(@text, 'Forgot')]")
    BACK_BTN = (AppiumBy.ID, "com.electreefi.techperspect:id/backToolBarButton")

    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_MESSAGE = (AppiumBy.ID, "android:id/message")
    ALERT_OK = (AppiumBy.ID, "android:id/button1")

    def enter_pin(self, pin: str):
        """Enters 4-digit PIN across individual digit input boxes."""
        pin_str = str(pin).strip()
        boxes = [self.PIN_BOX_1, self.PIN_BOX_2, self.PIN_BOX_3, self.PIN_BOX_4]
        for idx in range(min(len(pin_str), len(boxes))):
            self.send_keys(boxes[idx], pin_str[idx])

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
        """Clicks the Verify / Submit PIN button."""
        self.click(self.VERIFY_BTN)

    def click_forgot_pin(self):
        """Clicks the Forgot PIN link."""
        self.click(self.FORGOT_PIN_LINK)

    def is_pin_screen_displayed(self) -> bool:
        """Returns True if PIN input boxes are displayed."""
        return self.is_displayed(self.PIN_BOX_1, timeout=5)

    def get_alert_message(self) -> str:
        """Returns alert message text if present."""
        if self.is_displayed(self.ALERT_MESSAGE, timeout=3):
            return self.get_text(self.ALERT_MESSAGE)
        if self.is_displayed(self.ALERT_TITLE, timeout=3):
            return self.get_text(self.ALERT_TITLE)
        return ""
