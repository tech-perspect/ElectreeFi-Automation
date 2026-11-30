"""
StationSettingsPage Object handling Step 4 (Station operational settings, Booking Level, Payment toggles).
"""
from pages.base_page import BasePage
from playwright.sync_api import Page


class StationSettingsPage(BasePage):
    TAB_SETTINGS = "a[href='#tab_7']"
    SETTINGS_FORM = "#SubmitStationSettingsForm"
    BOOKING_LEVEL_DROPDOWN = "#BookingLevel"
    ENABLE_QUICK_CHARGE_CHECKBOX = "#EnableQuickCharge"
    ENABLE_QR_CODE_CHECKBOX = "#EnableQRCode"
    SUBMIT_SETTINGS_BUTTON = "form#SubmitStationSettingsForm button[onclick*='SubmitStationSettings']"

    def __init__(self, page: Page):
        super().__init__(page)

    def switch_to_settings_tab(self):
        """Switches to Tab 7 (Station Settings)."""
        self.page.wait_for_selector(self.TAB_SETTINGS, state="attached", timeout=20000)
        self.page.evaluate("() => { const el = document.querySelector(\"a[href='#tab_7']\"); if (el) { el.scrollIntoView({block: 'center'}); el.click(); } }")
        self.page.wait_for_selector(self.SETTINGS_FORM, state="visible", timeout=25000)

    def configure_and_submit_station_settings(self, booking_level: str = "1"):
        """
        Step 4: Configures operational settings (Booking Level, Quick charge) and submits.
        """
        self.switch_to_settings_tab()
        self.select_dropdown_with_fallback(self.BOOKING_LEVEL_DROPDOWN, str(booking_level), by_label=False)
        self.take_screenshot("station_settings_configured.png")

        self.scroll_and_click(self.SUBMIT_SETTINGS_BUTTON)
        self.verify_and_dismiss_success_modal(step_name="Step 4: Station Settings", screenshot_name="step4_station_settings_record_saved_successfully.png")
        print("[PASS] Step 4: Station Settings configured and saved successfully!")
