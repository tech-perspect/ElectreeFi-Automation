import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ScanQRPage(BasePage):
    """Page Object for Scan QR and Charging initiation screen."""

    # Viewfinder, Surface and Scanner overlay
    SCANNER_VIEW = (AppiumBy.XPATH, "//*[contains(@resource-id, 'zxing_barcode_surface') or contains(@resource-id, 'barcode_scanner') or contains(@resource-id, 'scannerView') or contains(@resource-id, 'camera_preview') or contains(@resource-id, 'viewFinder')]")

    # Torch and Gallery controls
    FLASH_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'flash_btn') or contains(@resource-id, 'torch_button') or contains(@resource-id, 'ivTorch') or contains(@content-desc, 'Flash') or contains(@content-desc, 'Torch')]")
    GALLERY_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'gallery_btn') or contains(@resource-id, 'gallery_button') or contains(@resource-id, 'ivGallery') or contains(@text, 'Gallery') or contains(@content-desc, 'Gallery')]")

    # Cross-suite Aliases
    TORCH_BUTTON = FLASH_BTN
    GALLERY_BUTTON = GALLERY_BTN

    # Manual Charger ID Entry
    ENTER_MANUALLY_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'enter_manually_btn') or contains(@resource-id, 'btnEnterManually') or contains(@text, 'Enter Charger ID') or contains(@text, 'Enter Code') or contains(@text, 'Manual')]")
    CHARGER_ID_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'charger_id_input') or contains(@resource-id, 'enter_charger_id') or contains(@resource-id, 'et_charger_id') or contains(@hint, 'Charger ID') or contains(@hint, 'Enter Charger')]")
    SUBMIT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'submit_btn') or contains(@resource-id, 'btnSubmit') or @text='Submit' or @text='SUBMIT' or @text='Proceed']")

    # Connector Selection
    CONNECTOR_CARD = (AppiumBy.XPATH, "//*[contains(@resource-id, 'connector_item') or contains(@resource-id, 'gun_card') or contains(@text, 'Gun') or contains(@text, 'Connector')]")

    # Start and Stop Charging
    START_CHARGING_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'start_charging_btn') or contains(@resource-id, 'btnStart') or contains(@text, 'Start Charging') or contains(@text, 'Start Charge')]")
    STOP_CHARGING_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'stop_charging_btn') or contains(@resource-id, 'btnStop') or contains(@text, 'Stop Charging') or contains(@text, 'Stop Charge')]")

    # Alert, Validation and Toast Messages
    ALERT_MSG = (AppiumBy.XPATH, "//*[contains(@resource-id, 'alertMessage') or contains(@resource-id, 'tvMessage') or @resource-id='android:id/message']")
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    ALERT_OK_BTN = (AppiumBy.ID, "android:id/button1")

    # Invoice and Complete
    INVOICE_CONTAINER = (AppiumBy.XPATH, "//*[contains(@resource-id, 'invoiceContainer') or contains(@text, 'Invoice')]")
    INVOICE_DONE_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'btn_done') or contains(@resource-id, 'btnOk') or contains(@text, 'Done') or contains(@text, 'OK')]")

    def is_scanner_active(self) -> bool:
        """Verifies if the camera viewfinder or scanner overlay is active."""
        return self.is_displayed(self.SCANNER_VIEW, timeout=5) or self.is_displayed(self.FLASH_BTN, timeout=3)

    def click_flash(self):
        """Toggles camera flash/torch."""
        if self.is_displayed(self.FLASH_BTN, timeout=3):
            self.click(self.FLASH_BTN)

    def click_gallery(self):
        """Opens photo picker to choose QR image from gallery."""
        if self.is_displayed(self.GALLERY_BTN, timeout=3):
            self.click(self.GALLERY_BTN)

    def enter_charger_id(self, charger_id: str):
        """Types charger ID into manual input field."""
        if self.is_displayed(self.ENTER_MANUALLY_BTN, timeout=3):
            self.click(self.ENTER_MANUALLY_BTN)
        self.send_keys(self.CHARGER_ID_INPUT, charger_id)

    def click_submit(self):
        """Submits manually entered charger ID."""
        if self.is_displayed(self.SUBMIT_BTN, timeout=3):
            self.click(self.SUBMIT_BTN)

    def click_start_charging(self):
        """Clicks Start Charging after connector selection."""
        if self.is_displayed(self.START_CHARGING_BTN, timeout=5):
            self.click(self.START_CHARGING_BTN)

    def click_stop_charging(self):
        """Clicks Stop Charging during an active session."""
        if self.is_displayed(self.STOP_CHARGING_BTN, timeout=5):
            self.click(self.STOP_CHARGING_BTN)

    def get_alert_message(self) -> str:
        """Retrieves text of any error or confirmation alert dialog."""
        if self.is_displayed(self.ALERT_MSG, timeout=3):
            return self.get_text(self.ALERT_MSG)
        if self.is_displayed(self.ALERT_TITLE, timeout=3):
            return self.get_text(self.ALERT_TITLE)
        return ""
