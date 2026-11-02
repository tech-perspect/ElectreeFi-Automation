from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ScanQRPage(BasePage):
    """Page Object for Scan QR & Charging initiation screen."""

    SCANNER_VIEW = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/zxing_barcode_surface' or @resource-id='com.electreefi.techperspect:id/barcode_scanner' or contains(@resource-id, 'scan')]")
    FLASH_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/flash_btn' or @resource-id='com.electreefi.techperspect:id/torch_button']")
    GALLERY_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/gallery_btn' or contains(@text, 'Gallery') or contains(@content-desc, 'Gallery')]")
    ENTER_MANUALLY_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/enter_manually_btn' or contains(@text, 'Enter Charger ID') or contains(@text, 'Enter Code')]")
    CHARGER_ID_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/charger_id_input' or @resource-id='com.electreefi.techperspect:id/enter_charger_id' or @resource-id='com.electreefi.techperspect:id/et_charger_id']")
    SUBMIT_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/submit_btn' or @text='Submit' or @text='SUBMIT']")
    START_CHARGING_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/start_charging_btn' or @text='Start Charging']")
    STOP_CHARGING_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/stop_charging_btn' or @text='Stop Charging']")
    ALERT_MSG = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/alertMessage' or @resource-id='android:id/message']")

    def is_scanner_active(self) -> bool:
        """Verifies if the camera viewfinder or scanner overlay is active."""
        return self.is_displayed(self.SCANNER_VIEW, timeout=5)

    def click_flash(self):
        """Toggles camera flash/torch."""
        self.click(self.FLASH_BTN)

    def click_gallery(self):
        """Opens photo picker to choose QR image from gallery."""
        self.click(self.GALLERY_BTN)

    def enter_charger_id(self, charger_id: str):
        """Types charger ID into manual input field."""
        if self.is_displayed(self.ENTER_MANUALLY_BTN, timeout=3):
            self.click(self.ENTER_MANUALLY_BTN)
        self.send_keys(self.CHARGER_ID_INPUT, charger_id)

    def click_submit(self):
        """Submits manually entered charger ID."""
        self.click(self.SUBMIT_BTN)

    def click_start_charging(self):
        """Clicks Start Charging after connector selection."""
        self.click(self.START_CHARGING_BTN)

    def click_stop_charging(self):
        """Clicks Stop Charging during an active session."""
        self.click(self.STOP_CHARGING_BTN)

    def get_alert_message(self) -> str:
        """Retrieves text of any error or confirmation alert dialog."""
        return self.get_text(self.ALERT_MSG) if self.is_displayed(self.ALERT_MSG) else ""
