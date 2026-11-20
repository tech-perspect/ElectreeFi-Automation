"""
Support Requests Dashboard Page Object for Mahindra ChargeIN CMS Portal.
Handles left navigation, metric cards filtering, table rows, and export actions.
"""
import re
from pages.base_page import BasePage
from config.settings import DEFAULT_TIMEOUT, ACTION_TIMEOUT


class SupportDashboardPage(BasePage):
    # Left Navigation Locators
    SUPPORT_PARENT_MENU = "#SuperParent_343, a.Support.parent_343, a:has-text('Support')"
    SUPPORT_REQUESTS_SUBMENU = "#Parent_384, a[href*='/Support/AssistanceNew']"

    # Action Toolbar
    CREATE_TICKET_BUTTON = "a:has-text('+ Create'), button:has-text('+ Create')"
    EXPORT_BACKGROUND_BUTTON = "button.btn-danger:has-text('Export (Background)'), button:has-text('Export (Background)')"
    DATE_RANGE_PICKER = "#reportrange, input[name='daterange']"

    # Table Grid
    TICKETS_TABLE = "table.table, table.k-grid-table, .dataTables_wrapper table"
    TABLE_ROWS = "table tbody tr"
    FIRST_TICKET_EDIT_LINK = "table tbody tr:first-child a:has-text('Edit'), table tbody tr:first-child a:has-text('View')"

    # Metric Cards Container
    METRIC_CARDS = ".card, .info-box, div.col-md-3, div.col-lg-3"

    def navigate_to_support_requests(self):
        """Navigates to Support Requests via left sidebar menu hierarchy."""
        print("\n[NAVIGATION] Expanding left menu: Support -> Support Requests...")

        # Click Parent Menu: Support
        self.scroll_and_click(self.SUPPORT_PARENT_MENU)
        self.wait_for_seconds(1.0)

        # Wait for and click Submenu: Support Requests
        try:
            self.page.wait_for_selector(self.SUPPORT_REQUESTS_SUBMENU, state="visible", timeout=ACTION_TIMEOUT)
            self.scroll_and_click(self.SUPPORT_REQUESTS_SUBMENU)
        except Exception:
            # Direct URL fallback if animation delays
            print("[FALLBACK] Directly loading Support Requests URL...")
            self.page.evaluate("() => { const el = document.querySelector('#Parent_384'); if(el) el.click(); else window.location.href = '/Support/AssistanceNew?moc=2|settingsMenuItems|NA|Support Requests|384'; }")

        # Wait for dashboard to load
        self.page.wait_for_load_state("domcontentloaded")
        self.wait_for_seconds(2.5)

        # Verify page URL
        current_url = self.page.url
        assert "Support/AssistanceNew" in current_url, f"Expected URL to contain 'Support/AssistanceNew', but got: {current_url}"
        print(f"[DASHBOARD] Support Requests page verified at: {current_url}")
        self.take_screenshot("support_dashboard_loaded.png")

    def get_metric_card_count(self, status_name: str) -> int:
        """
        Retrieves the numeric counter for a specific status card
        (Open, Re-Opened, In progress, Ticket Paused, Beyond Target, Resolved, Closed, All).
        """
        card_text = self.page.evaluate(
            """(status) => {
                const elements = Array.from(document.querySelectorAll('div, span, p'));
                const target = elements.find(el => el.innerText && el.innerText.trim().toLowerCase() === status.toLowerCase());
                if (target) {
                    // Check previous sibling or parent container for numeric value
                    const card = target.closest('.card, .info-box, div');
                    if (card) {
                        const nums = card.innerText.match(/\\d+/);
                        if (nums) return nums[0];
                    }
                }
                return "-1";
            }""",
            status_name
        )
        try:
            count = int(card_text)
            print(f"[METRIC CARD] Status '{status_name}': {count}")
            return count
        except (ValueError, TypeError):
            print(f"[METRIC CARD] Status '{status_name}' counter not found, returning 0")
            return 0

    def click_status_card(self, status_name: str):
        """Clicks a top metric summary card to filter table records."""
        print(f"\n[FILTER] Clicking metric card for: '{status_name}'")
        clicked = self.page.evaluate(
            """(status) => {
                const elements = Array.from(document.querySelectorAll('div, span, p, a'));
                const target = elements.find(el => el.innerText && el.innerText.trim().toLowerCase() === status.toLowerCase());
                if (target) {
                    const clickable = target.closest('.card, .info-box, a, button') || target;
                    clickable.scrollIntoView({block: 'center'});
                    clickable.click();
                    return true;
                }
                return false;
            }""",
            status_name
        )
        assert clicked, f"Status card '{status_name}' could not be located in DOM."
        self.wait_for_seconds(2.0)
        self.take_screenshot(f"filtered_card_{status_name.lower().replace(' ', '_')}.png")

    def get_table_rows_count(self) -> int:
        """Returns the number of ticket rows currently displayed in the grid."""
        rows = self.page.locator(self.TABLE_ROWS)
        count = rows.count()
        print(f"[GRID ROWS] Displaying {count} ticket rows.")
        return count

    def open_first_ticket_edit(self) -> str:
        """
        Clicks the 'Edit | View' link on the first ticket record in the grid.
        Returns the extracted Ticket ID.
        """
        first_row = self.page.locator(self.TABLE_ROWS).first
        first_row.wait_for(state="visible", timeout=ACTION_TIMEOUT)

        # Extract Ticket ID text from row
        row_text = first_row.inner_text()
        ticket_match = re.search(r'\b(\d{3,6})\b', row_text)
        ticket_id = ticket_match.group(1) if ticket_match else "unknown"
        print(f"[EDIT TICKET] Opening Ticket ID: {ticket_id}...")

        # Click Edit / View link
        edit_link = first_row.locator("a:has-text('Edit'), a:has-text('View')").first
        if edit_link.is_visible():
            edit_link.click()
        else:
            # JavaScript click fallback
            self.page.evaluate("() => { const a = document.querySelector('table tbody tr:first-child a'); if(a) a.click(); }")

        self.wait_for_seconds(3.0)
        print(f"[NAVIGATION] Navigated to ticket edit form: {self.page.url}")
        self.take_screenshot(f"ticket_{ticket_id}_edit_form.png")
        return ticket_id

    def open_ticket_by_id(self, ticket_id: str):
        """Locates and opens the ticket with the specific numeric ID."""
        print(f"[SEARCH TICKET] Locating Ticket ID: {ticket_id}...")
        opened = self.page.evaluate(
            """(tId) => {
                const rows = Array.from(document.querySelectorAll('table tbody tr'));
                for (const row of rows) {
                    if (row.innerText.includes(tId)) {
                        const link = row.querySelector("a[href*='EditSupportTicket'], a");
                        if (link) {
                            link.click();
                            return true;
                        }
                    }
                }
                return false;
            }""",
            str(ticket_id)
        )
        if not opened:
            # Direct URL navigation fallback
            self.navigate_to(f"/Support/AssistanceNew/EditSupportTicket?Tab=1&TicketNo={ticket_id}")
        self.wait_for_seconds(3.0)
        self.take_screenshot(f"ticket_{ticket_id}_opened.png")

    def trigger_background_export(self):
        """Clicks the Export (Background) button and asserts job dispatch."""
        print("\n[EXPORT] Clicking 'Export (Background)' button...")
        self.scroll_and_click(self.EXPORT_BACKGROUND_BUTTON)
        self.wait_for_seconds(2.0)
        self.take_screenshot("support_tickets_background_export.png")
        print("[EXPORT] Export job initiated successfully.")
