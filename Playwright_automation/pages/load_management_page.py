"""
LoadManagementPage Object handling Step 5 (Smart Load Management configuration).
"""
from pages.base_page import BasePage
from playwright.sync_api import Page


class LoadManagementPage(BasePage):
    TAB_LOAD_MANAGEMENT = "a[href='#tab_11']"
    LOAD_FORM = "#SubmitStationLoadSettingsForm"
    LOAD_IS_ENABLE = "#IsEnable"
    LOAD_MAX_CURRENT = "#MaxCurrent"
    LOAD_SUBMIT_BUTTON = "form#SubmitStationLoadSettingsForm button[onclick*='SubmitStationSettings']"

    def __init__(self, page: Page):
        super().__init__(page)

    def switch_to_load_management_tab(self):
        """Switches to Tab 11 (Load Management)."""
        self.page.wait_for_selector(self.TAB_LOAD_MANAGEMENT, state="attached", timeout=20000)
        self.page.evaluate("() => { const el = document.querySelector(\"a[href='#tab_11']\"); if (el) { el.scrollIntoView({block: 'center'}); el.click(); } }")
        self.page.wait_for_selector(self.LOAD_FORM, state="visible", timeout=25000)

    def configure_and_submit_load_management(self, max_current_kw: str = "50"):
        """
        Step 5: Sets smart load limit (50 kW) and submits form.
        """
        self.switch_to_load_management_tab()
        self.fill(self.LOAD_MAX_CURRENT, str(max_current_kw))
        self.take_screenshot("load_management_configured.png")

        self.scroll_and_click(self.LOAD_SUBMIT_BUTTON)
        self.verify_and_dismiss_success_modal(step_name="Step 5: Load Management", screenshot_name="step5_load_management_record_saved_successfully.png")
        print(f"[PASS] Step 5: Load Management configured ({max_current_kw} kW) and saved successfully!")
