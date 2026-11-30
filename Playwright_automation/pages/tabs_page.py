"""
TabsPage Object verifying Steps 6 through 11 on the Station Edit Form:
- Step 6: Upload Photos (Tab 5)
- Step 7: Staff Details (Tab 26)
- Step 8: Captive Permissions (Tab 8)
- Step 9: Site Layout (Tab 10)
- Step 10: Additional Details (Tab 14)
- Step 11: Audit History (Tab 15)
"""
from pages.base_page import BasePage
from playwright.sync_api import Page


class TabsPage(BasePage):
    TAB_UPLOAD_PHOTOS = "a[href='#tab_5']"
    PHOTOS_CONTAINER = "#tab_5 div.ChargingStationImagesContainer, #tab_5"

    TAB_STAFF_DETAILS = "a[href='#tab_26']"
    STAFF_GRID = "#StaffDetail, #tab_26"

    TAB_CAPTIVE_PERMISSIONS = "a[href='#tab_8']"
    CAPTIVE_CONTAINER = "#userList, #tab_8"

    TAB_SITE_LAYOUT = "a[href='#tab_10']"
    SITE_LAYOUT_FORM = "#InsertUpdateCSImageFrom, #tab_10"

    TAB_ADDITIONAL_DETAILS = "a[href='#tab_14']"
    ADDITIONAL_METER_INPUT = "#txtMeterSerialNumber, #tab_14"

    TAB_AUDIT_HISTORY = "a[href='#tab_15']"
    AUDIT_HISTORY_GRID = "#AuditLogMasterKendoGrid, #tab_15"

    def __init__(self, page: Page):
        super().__init__(page)

    def switch_tab(self, selector: str):
        """Switches to any tab via JS click."""
        self.page.wait_for_selector(selector, state="attached", timeout=20000)
        self.page.evaluate(
            """(sel) => {
                const el = document.querySelector(sel);
                if (el) { el.scrollIntoView({block: 'center'}); el.click(); }
            }""",
            selector
        )
        self.wait_for_seconds(1.5)

    def verify_upload_photos_tab(self):
        """Step 6: Verifies Upload Photos tab."""
        self.switch_tab(self.TAB_UPLOAD_PHOTOS)
        self.page.wait_for_selector(self.PHOTOS_CONTAINER, state="visible", timeout=20000)
        self.take_screenshot("photos_tab_verified.png")
        print("[PASS] Step 6: Upload Photos tab verified!")

    def verify_staff_details_tab(self):
        """Step 7: Verifies Staff Details tab."""
        self.switch_tab(self.TAB_STAFF_DETAILS)
        self.page.wait_for_selector(self.STAFF_GRID, state="visible", timeout=20000)
        self.take_screenshot("staff_details_verified.png")
        print("[PASS] Step 7: Staff Details tab verified!")

    def verify_captive_permissions_tab(self):
        """Step 8: Verifies Captive Permissions tab."""
        self.switch_tab(self.TAB_CAPTIVE_PERMISSIONS)
        self.page.wait_for_selector(self.CAPTIVE_CONTAINER, state="visible", timeout=20000)
        self.take_screenshot("captive_permissions_verified.png")
        print("[PASS] Step 8: Captive Permissions tab verified!")

    def verify_site_layout_tab(self):
        """Step 9: Verifies Site Layout tab."""
        self.switch_tab(self.TAB_SITE_LAYOUT)
        self.page.wait_for_selector(self.SITE_LAYOUT_FORM, state="visible", timeout=20000)
        self.take_screenshot("site_layout_verified.png")
        print("[PASS] Step 9: Site Layout tab verified!")

    def verify_additional_details_tab(self):
        """Step 10: Verifies Additional Details tab."""
        self.switch_tab(self.TAB_ADDITIONAL_DETAILS)
        self.page.wait_for_selector(self.ADDITIONAL_METER_INPUT, state="visible", timeout=20000)
        self.take_screenshot("additional_details_verified.png")
        print("[PASS] Step 10: Additional Details tab verified!")

    def verify_audit_history_tab(self):
        """Step 11: Verifies Audit History tab."""
        self.switch_tab(self.TAB_AUDIT_HISTORY)
        self.page.wait_for_selector(self.AUDIT_HISTORY_GRID, state="visible", timeout=20000)
        self.take_screenshot("audit_history_verified.png")
        print("[PASS] Step 11: Audit History tab verified!")
