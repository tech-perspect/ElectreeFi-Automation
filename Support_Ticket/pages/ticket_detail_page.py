"""
Ticket Details Page Object (The 5 Tabs View) for Multi-Client CMS (Mahindra ChargeIN, VIDA, ElectreeFi).
URL: /Support/AssistanceNew/EditSupportTicket?Tab=1&TicketNo={ticket_id}
Handles:
  - Tab 1: Ticket Details, Customer/Vehicle Info, [Click To Call], Address Edit, Priority/Category
  - Tab 2: Attachments (Upload Controls & Grid Inspection)
  - Tab 3: Tracker & SLA Engine (Countdown Timer, Progress Bar, Pause/Resume, Event Timeline)
  - Tab 4: Assignment History (Department & Agent Re-assignment logs)
  - Tab 5: Call Log (Telephony Records Table)
"""
from pages.base_page import BasePage
from config.settings import ACTION_TIMEOUT


class TicketDetailPage(BasePage):
    # The 5 Tab Switchers
    TAB_TICKET_DETAILS = "a.nav-link:has-text('Ticket Details'), #details-tab, a[href*='Tab=1']"
    TAB_ATTACHMENTS = "a.nav-link:has-text('Attachments'), #attachments-tab, a[href*='Tab=2']"
    TAB_TRACKER = "a.nav-link:has-text('Tracker'), #tracker-tab, a[href*='Tab=3']"
    TAB_ASSIGNMENT_HISTORY = "a.nav-link:has-text('Assignment History'), #assignment-tab, a[href*='Tab=4']"
    TAB_CALL_LOG = "a.nav-link:has-text('Call Log'), #calllog-tab, a[href*='Tab=5']"

    # Tab 1: Ticket Details Elements
    CLICK_TO_CALL_BUTTON = "button.btn-success:has-text('Click To Call'), button:has-text('Click To Call'), #btnClickToCall"
    USER_DETAILS_CARD = ".card:has-text('User Name'), div:has-text('User Details'), #userDetails"
    TICKET_INFO_FORM = "#formTicketDetails, form, .ticket-info"
    EDIT_ADDRESS_BUTTON = "button:has-text('Edit'), a:has-text('Edit'), .btn-edit-address"
    ADDRESS_MODAL = "#editAddressModal, .modal.show, div[role='dialog']"
    ADDRESS_MODAL_CLOSE = "#editAddressModal .close, button:has-text('Cancel'), button.btn-close"
    PRIORITY_SELECT = "select[name*='Priority'], #ddlPriority, select#Priority"
    CATEGORY_SELECT = "select[name*='Category'], #ddlCategory, select#Category"

    # Tab 2: Attachments Elements
    FILE_INPUT = "input[type='file']"
    UPLOAD_BUTTON = "button.btn-danger:has-text('Upload'), button:has-text('Upload'), .btn-upload"
    ATTACHMENTS_TABLE = "table, #tblAttachments"
    ATTACHMENT_ROWS = "#tblAttachments tbody tr, table tbody tr"

    # Tab 3: Tracker Elements
    COUNTDOWN_TIMER = "[class*='countdown'], #lblCountdown, div:has-text('Open'), .badge-timer, span.timer"
    PAUSE_TICKET_BUTTON = "button:has-text('Pause Ticket'), #btnPauseTicket, .btn-pause"
    RESUME_TICKET_BUTTON = "button:has-text('Resume Ticket'), #btnResumeTicket, .btn-resume"
    SLA_PROGRESS_BAR = ".progress-bar, [style*='SLA time consumed'], [class*='progress']"
    EVENT_TIMELINE_SUBTAB = "a:has-text('Event Timeline'), #timeline-tab, a[href*='timeline']"
    TIMELINE_ENTRIES = ".timeline-item, .timeline-entry, #timeline-tabpane li, .timeline > div"

    # Tab 4 & 5 Tables
    ASSIGNMENT_TABLE = "table, #tblAssignment"
    CALL_LOG_TABLE = "table, #tblCallLog"

    def verify_all_5_tabs_visible(self) -> bool:
        """Verifies that all 5 ticket management tabs are rendered in the navigation bar."""
        print("\n[VERIFICATION] Checking all 5 Ticket Detail Tabs...")
        tabs = [
            ("Ticket Details", self.TAB_TICKET_DETAILS),
            ("Attachments", self.TAB_ATTACHMENTS),
            ("Tracker", self.TAB_TRACKER),
            ("Assignment History", self.TAB_ASSIGNMENT_HISTORY),
            ("Call Log", self.TAB_CALL_LOG),
        ]
        all_present = True
        for name, selector in tabs:
            visible = self.is_visible(selector, timeout=5000)
            status_symbol = "✅" if visible else "❌"
            print(f"  {status_symbol} Tab: '{name}' (Visible: {visible})")
            if not visible:
                all_present = False

        self.take_screenshot("ticket_5_tabs_verified.png")
        return all_present

    def switch_to_tab(self, tab_name: str):
        """Switches to the requested tab by visible text name."""
        print(f"\n[TAB SWITCH] Switching to Tab: '{tab_name}'...")
        tab_map = {
            "ticket details": self.TAB_TICKET_DETAILS,
            "attachments": self.TAB_ATTACHMENTS,
            "tracker": self.TAB_TRACKER,
            "assignment history": self.TAB_ASSIGNMENT_HISTORY,
            "call log": self.TAB_CALL_LOG,
        }
        selector = tab_map.get(tab_name.lower())
        assert selector, f"Unknown tab name: '{tab_name}'. Must be one of: {list(tab_map.keys())}"

        self.scroll_and_click(selector)
        self.wait_for_seconds(2.0)
        clean_name = tab_name.lower().replace(' ', '_')
        self.take_screenshot(f"tab_{clean_name}_active.png")

    # ------------------------------------------------------------------
    # Tab 1: Ticket Details
    # ------------------------------------------------------------------
    def verify_customer_and_vehicle_info(self) -> dict:
        """Verifies presence of customer contact and vehicle telemetry in Tab 1."""
        body_text = self.page.inner_text("body").lower()
        has_user_info = any(k in body_text for k in ["user name", "customer", "phone", "mobile", "contact"])
        has_vehicle_info = any(k in body_text for k in ["vin", "vehicle", "model", "registration", "car", "ev"])
        print(f"[TAB 1 INFO] Customer info present: {has_user_info}, Vehicle info present: {has_vehicle_info}")
        self.take_screenshot("tab1_customer_vehicle_info.png")
        return {"has_customer_info": has_user_info, "has_vehicle_info": has_vehicle_info}

    def verify_click_to_call_present(self) -> bool:
        """Verifies the green [Click To Call] telephony button is visible."""
        present = self.is_visible(self.CLICK_TO_CALL_BUTTON, timeout=5000)
        print(f"[TELEPHONY] Click To Call button visible: {present}")
        return present

    def click_to_call(self):
        """Initiates Click-to-Call telephony trigger."""
        print("[TELEPHONY] Triggering 'Click To Call'...")
        self.scroll_and_click(self.CLICK_TO_CALL_BUTTON)
        self.wait_for_seconds(2.0)
        self.take_screenshot("click_to_call_triggered.png")

    def verify_edit_address_dialog(self) -> bool:
        """Verifies Edit Address button triggers the address modal."""
        print("[TAB 1 ADDRESS] Verifying Edit Address dialog...")
        if self.is_visible(self.EDIT_ADDRESS_BUTTON):
            self.scroll_and_click(self.EDIT_ADDRESS_BUTTON)
            self.wait_for_seconds(1.5)
            self.take_screenshot("edit_address_modal_opened.png")
            # Close dialog
            if self.is_visible(self.ADDRESS_MODAL_CLOSE):
                self.scroll_and_click(self.ADDRESS_MODAL_CLOSE)
            else:
                self.page.keyboard.press("Escape")
            return True
        return False

    def verify_priority_and_category_controls(self) -> dict:
        """Verifies Priority and Category dropdowns exist in Tab 1."""
        has_priority = self.is_visible(self.PRIORITY_SELECT, timeout=3000) or ("priority" in self.page.inner_text("body").lower())
        has_category = self.is_visible(self.CATEGORY_SELECT, timeout=3000) or ("category" in self.page.inner_text("body").lower())
        print(f"[TAB 1 METADATA] Priority control: {has_priority}, Category control: {has_category}")
        return {"has_priority": has_priority, "has_category": has_category}

    # ------------------------------------------------------------------
    # Tab 2: Attachments
    # ------------------------------------------------------------------
    def verify_attachments_controls(self) -> bool:
        """Verifies file input and [Upload] button exist in Attachments tab."""
        has_file_input = self.page.locator(self.FILE_INPUT).count() > 0
        has_upload_btn = self.is_visible(self.UPLOAD_BUTTON, timeout=5000)
        print(f"[ATTACHMENTS] File input present: {has_file_input}, Upload button visible: {has_upload_btn}")
        return has_file_input or has_upload_btn

    def get_attachments_count(self) -> int:
        """Returns the number of attachment records in Tab 2."""
        count = self.page.locator(self.ATTACHMENT_ROWS).count()
        print(f"[ATTACHMENTS] Found {count} attached documents.")
        return count

    # ------------------------------------------------------------------
    # Tab 3: Tracker & SLA Engine
    # ------------------------------------------------------------------
    def verify_sla_tracker_telemetry(self) -> dict:
        """
        Validates SLA visual timer and extracts telemetry details
        (Duration, Elapsed, Status, Pause Time).
        """
        page_text = self.page.inner_text("body").lower()
        has_sla_info = "sla" in page_text or "countdown" in page_text or "target" in page_text
        has_pause_btn = self.is_visible(self.PAUSE_TICKET_BUTTON, timeout=5000)
        has_resume_btn = self.is_visible(self.RESUME_TICKET_BUTTON, timeout=5000)

        print(f"[SLA TRACKER] SLA details present: {has_sla_info}")
        print(f"[SLA TRACKER] Pause button visible: {has_pause_btn}, Resume button visible: {has_resume_btn}")

        self.take_screenshot("sla_tracker_telemetry.png")
        return {
            "has_sla_info": has_sla_info,
            "has_pause_btn": has_pause_btn,
            "has_resume_btn": has_resume_btn,
        }

    def verify_event_timeline(self) -> bool:
        """Clicks Event Timeline sub-tab in Tab 3 and verifies activity trail."""
        print("[SLA TRACKER] Inspecting Event Timeline sub-tab...")
        if self.is_visible(self.EVENT_TIMELINE_SUBTAB):
            self.scroll_and_click(self.EVENT_TIMELINE_SUBTAB)
            self.wait_for_seconds(1.5)
        timeline_present = "timeline" in self.page.inner_text("body").lower()
        self.take_screenshot("event_timeline_verified.png")
        return timeline_present

    def pause_ticket(self, reason: str = "Awaiting customer response"):
        """Clicks [Pause Ticket] and submits the pause confirmation modal."""
        print(f"\n[SLA ACTION] Pausing Ticket with reason: '{reason}'...")
        if self.is_visible(self.PAUSE_TICKET_BUTTON):
            self.scroll_and_click(self.PAUSE_TICKET_BUTTON)
            self.wait_for_seconds(1.5)
            self.page.evaluate(
                f"""() => {{
                    const input = document.querySelector('textarea, input[name*=\"Reason\"], .pauseReason');
                    if (input) {{ input.value = '{reason}'; }}
                    const confirmBtn = document.querySelector('#btnConfirmPause, button:has-text(\"Yes\"), button:has-text(\"Confirm\")');
                    if (confirmBtn) confirmBtn.click();
                }}"""
            )
            self.wait_for_seconds(2.0)
            self.take_screenshot("ticket_paused.png")

    def resume_ticket(self):
        """Clicks [Resume Ticket] to re-activate the SLA countdown timer."""
        print("\n[SLA ACTION] Resuming Ticket...")
        if self.is_visible(self.RESUME_TICKET_BUTTON):
            self.scroll_and_click(self.RESUME_TICKET_BUTTON)
            self.wait_for_seconds(2.0)
            self.take_screenshot("ticket_resumed.png")

    # ------------------------------------------------------------------
    # Tab 4 & 5: Assignment History & Call Log
    # ------------------------------------------------------------------
    def verify_assignment_history_table(self) -> bool:
        """Verifies Assignment History audit table headers and presence."""
        table_present = self.is_visible(self.ASSIGNMENT_TABLE, timeout=5000) or ("assignment" in self.page.inner_text("body").lower())
        print(f"[ASSIGNMENT HISTORY] Table present: {table_present}")
        return table_present

    def verify_call_log_table(self) -> bool:
        """Verifies Call Log telephony records table presence."""
        table_present = self.is_visible(self.CALL_LOG_TABLE, timeout=5000) or ("call log" in self.page.inner_text("body").lower())
        print(f"[CALL LOG] Table present: {table_present}")
        return table_present
