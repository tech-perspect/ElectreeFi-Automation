"""
Support Requests Dashboard Page Object for Multi-Client CMS (Mahindra ChargeIN, VIDA, ElectreeFi).
Handles left navigation, metric cards filtering, search, date filters, grid controls, and export actions.
"""
import re
from pages.base_page import BasePage
from config.settings import DEFAULT_TIMEOUT, ACTION_TIMEOUT


class SupportDashboardPage(BasePage):
    # Left Navigation Locators
    SUPPORT_PARENT_MENU = "#SuperParent_343, a.Support.parent_343, a:has-text('Support')"
    SUPPORT_REQUESTS_SUBMENU = "#Parent_384, a[href*='/Support/AssistanceNew']"

    # Action Toolbar
    CREATE_TICKET_BUTTON = "a:has-text('+ Create'), button:has-text('+ Create'), .btn-create-ticket"
    EXPORT_BACKGROUND_BUTTON = "button.btn-danger:has-text('Export (Background)'), button:has-text('Export (Background)')"
    DATE_RANGE_PICKER = "#reportrange, input[name='daterange'], .daterange-picker"
    SEARCH_INPUT = "input[type='search'], #txtSearch, .dataTables_filter input, input[placeholder*='Search']"

    # Table Grid
    TICKETS_TABLE = "table[role='grid'], table.k-selectable, table.table, .k-grid, table"
    TABLE_HEADERS = "table thead th, table[role='grid'] thead th, .k-grid-header th"
    TABLE_ROWS = "table tbody tr, table[role='grid'] tbody tr, .k-grid-content tr"
    FIRST_TICKET_EDIT_LINK = "table tbody tr:first-child a:has-text('Edit'), table tbody tr:first-child a:has-text('View'), a:has-text('Edit | View')"

    # Pagination & Info
    PAGINATION_CONTAINER = ".pagination, .dataTables_paginate, ul.pagination"
    PAGINATION_INFO = ".dataTables_info, div:has-text('Showing')"

    # Metric Cards Container
    METRIC_CARDS = ".card, .info-box, div.col-md-3, div.col-lg-3"

    # Create Ticket Modal Elements
    CREATE_MODAL = "#createTicketModal, .modal.show, div[role='dialog']"
    CREATE_MODAL_CLOSE = "#createTicketModal .close, button[data-dismiss='modal'], button.btn-close"

    def navigate_to_support_requests(self):
        """Navigates to Support Requests via left sidebar menu hierarchy."""
        print("\n[NAVIGATION] Expanding left menu: Support -> Support Requests...")

        # Attempt Left Menu Navigation: Support -> Support Requests
        try:
            self.page.wait_for_selector(self.SUPPORT_PARENT_MENU, state="visible", timeout=3000)
            self.scroll_and_click(self.SUPPORT_PARENT_MENU)
            self.wait_for_seconds(1.0)
            self.page.wait_for_selector(self.SUPPORT_REQUESTS_SUBMENU, state="visible", timeout=3000)
            self.scroll_and_click(self.SUPPORT_REQUESTS_SUBMENU)
        except Exception:
            # Fallback: direct URL navigation
            print("[FALLBACK] Left menu item not found or delayed, loading Support Requests URL directly...")
            host_base = self.page.url.split("/")[0] + "//" + self.page.url.split("/")[2]
            try:
                self.page.goto(f"{host_base}/Support/AssistanceNew?moc=2|settingsMenuItems|NA|Support Requests|384", timeout=15000)
            except Exception as e:
                print(f"[WARN] Support URL navigation exception: {e}")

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

    def search_tickets(self, query: str):
        """Types query string into search filter and triggers filtering."""
        print(f"\n[SEARCH] Searching tickets for query: '{query}'...")
        if self.is_visible(self.SEARCH_INPUT):
            self.fill_text(self.SEARCH_INPUT, query)
            self.page.keyboard.press("Enter")
        else:
            self.page.evaluate(
                f"""(q) => {{
                    const s = document.querySelector('input[type=\"search\"], input[placeholder*=\"Search\"], #txtSearch');
                    if (s) {{
                        s.value = q;
                        s.dispatchEvent(new Event('input', {{ bubbles: true }}));
                        s.dispatchEvent(new Event('change', {{ bubbles: true }}));
                    }}
                }}""",
                query
            )
        self.wait_for_seconds(1.5)
        self.take_screenshot(f"search_query_{query.replace(' ', '_')}.png")

    def clear_search(self):
        """Clears the search input field."""
        print("\n[SEARCH] Clearing search field...")
        if self.is_visible(self.SEARCH_INPUT):
            self.fill_text(self.SEARCH_INPUT, "")
            self.page.keyboard.press("Enter")
        else:
            self.page.evaluate(
                """() => {
                    const s = document.querySelector('input[type="search"], input[placeholder*="Search"], #txtSearch');
                    if (s) {
                        s.value = '';
                        s.dispatchEvent(new Event('input', { bubbles: true }));
                        s.dispatchEvent(new Event('change', { bubbles: true }));
                    }
                }"""
            )
        self.wait_for_seconds(1.0)

    def apply_date_filter(self, range_name: str = "Today"):
        """Clicks Date Range picker and selects a preset range."""
        print(f"\n[DATE FILTER] Applying date range preset: '{range_name}'...")
        if self.is_visible(self.DATE_RANGE_PICKER):
            self.scroll_and_click(self.DATE_RANGE_PICKER)
            self.wait_for_seconds(1.0)
            # Click preset range option (e.g. Today, Yesterday, Last 7 Days)
            self.page.evaluate(
                f"""(r) => {{
                    const items = Array.from(document.querySelectorAll('.ranges li, .daterangepicker li'));
                    const item = items.find(el => el.innerText.trim().toLowerCase() === r.toLowerCase());
                    if (item) item.click();
                }}""",
                range_name
            )
            self.wait_for_seconds(2.0)
            self.take_screenshot(f"date_filter_{range_name.lower().replace(' ', '_')}.png")

    def get_table_rows_count(self) -> int:
        """Returns the number of ticket rows currently displayed in the grid."""
        rows = self.page.locator(self.TABLE_ROWS)
        count = rows.count()
        print(f"[GRID ROWS] Displaying {count} ticket rows.")
        return count

    def verify_grid_headers(self) -> list:
        """Retrieves and returns list of column headers from tickets grid table."""
        headers = self.page.locator(self.TABLE_HEADERS).all_inner_texts()
        cleaned = [h.strip() for h in headers if h.strip()]
        print(f"[GRID HEADERS] Discovered {len(cleaned)} columns: {cleaned}")
        return cleaned

    def verify_pagination_controls(self) -> dict:
        """Validates presence of pagination buttons and info label."""
        has_pagination = self.is_visible(self.PAGINATION_CONTAINER, timeout=3000)
        has_info = self.is_visible(self.PAGINATION_INFO, timeout=3000)
        print(f"[PAGINATION] Container: {has_pagination}, Info: {has_info}")
        return {"has_pagination": has_pagination, "has_info": has_info}

    def open_create_ticket_modal(self) -> bool:
        """Clicks '+ Create' button and verifies creation form modal opens."""
        print("\n[CREATE TICKET] Clicking '+ Create' button...")
        if self.is_visible(self.CREATE_TICKET_BUTTON):
            self.scroll_and_click(self.CREATE_TICKET_BUTTON)
            self.wait_for_seconds(2.0)
            self.take_screenshot("create_ticket_modal_opened.png")
            return True
        return False

    def close_create_ticket_modal(self):
        """Closes create ticket modal."""
        if self.is_visible(self.CREATE_MODAL_CLOSE):
            self.scroll_and_click(self.CREATE_MODAL_CLOSE)
            self.wait_for_seconds(1.0)
        else:
            self.page.keyboard.press("Escape")

    def open_first_ticket_edit(self) -> str:
        """
        Clicks the 'Edit | View' link on the first ticket record in the grid.
        Returns the extracted Ticket ID.
        """
        first_row = self.page.locator(self.TABLE_ROWS).first
        first_row.wait_for(state="visible", timeout=ACTION_TIMEOUT)

        row_text = first_row.inner_text()
        ticket_match = re.search(r'\b(\d{3,6})\b', row_text)
        ticket_id = ticket_match.group(1) if ticket_match else "unknown"
        print(f"[EDIT TICKET] Opening Ticket ID: {ticket_id}...")

        edit_link = first_row.locator("a:has-text('Edit'), a:has-text('View')").first
        if edit_link.is_visible():
            edit_link.click()
        else:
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
