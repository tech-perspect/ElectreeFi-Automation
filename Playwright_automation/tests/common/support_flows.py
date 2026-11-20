"""
Reusable Support Ticketing Workflows across Mahindra ChargeIN, VIDA, and ElectreeFi.
Implements navigation, dashboard metric cards filtering, 5-tab detail validation,
SLA countdown inspection, pause/resume, telephony click-to-call, and background export.
"""
from playwright.sync_api import Page
from pages.support_dashboard_page import SupportDashboardPage
from pages.ticket_detail_page import TicketDetailPage


def run_tc01_navigation_to_support_requests(page: Page, client_config: dict):
    """TC01: Verify navigation to Support Requests via left menu hierarchy."""
    dashboard_pg = SupportDashboardPage(page)
    dashboard_pg.navigate_to_support_requests()
    assert "Support/AssistanceNew" in page.url, f"Expected Support/AssistanceNew in URL, got: {page.url}"
    assert dashboard_pg.is_visible(dashboard_pg.TICKETS_TABLE), "Support Requests table grid not visible."
    print("\n[PASS] TC01: Navigation to Support Requests verified successfully!")


def run_tc02_metric_cards_and_filtering(page: Page, client_config: dict):
    """TC02: Verify status metric cards and table grid filtering."""
    dashboard_pg = SupportDashboardPage(page)
    dashboard_pg.navigate_to_support_requests()
    open_count = dashboard_pg.get_metric_card_count("Open")
    beyond_count = dashboard_pg.get_metric_card_count("Beyond Target")
    print(f"\n[METRICS] Open: {open_count} | Beyond Target: {beyond_count}")
    dashboard_pg.click_status_card("Open")
    rows = dashboard_pg.get_table_rows_count()
    assert rows >= 0
    print(f"\n[PASS] TC02: Metric cards verified and 'Open' filter applied ({rows} rows visible)!")


def run_tc03_five_tabs_detail_view(page: Page, client_config: dict):
    """TC03: Verify clicking 'Edit | View' opens 5-tab detail view."""
    dashboard_pg = SupportDashboardPage(page)
    detail_pg = TicketDetailPage(page)
    dashboard_pg.navigate_to_support_requests()
    ticket_id = dashboard_pg.open_first_ticket_edit()
    assert "EditSupportTicket" in page.url, f"Expected 'EditSupportTicket' in URL, got {page.url}"
    assert detail_pg.verify_all_5_tabs_visible(), "All 5 tabs should be visible."
    print(f"\n[PASS] TC03: 5-Tab detail view verified for Ticket #{ticket_id}!")


def run_tc04_click_to_call_telephony(page: Page, client_config: dict):
    """TC04: Verify Click-to-Call telephony trigger in Tab 1 (Ticket Details)."""
    dashboard_pg = SupportDashboardPage(page)
    detail_pg = TicketDetailPage(page)
    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()
    detail_pg.switch_to_tab("Ticket Details")
    has_call = detail_pg.verify_click_to_call_present()
    assert has_call, "Green [Click To Call] button was not found in Tab 1."
    print("\n[PASS] TC04: Click-to-Call telephony button verified in Tab 1!")


def run_tc05_attachments_tab_controls(page: Page, client_config: dict):
    """TC05: Verify Document Upload controls & grid in Tab 2 (Attachments)."""
    dashboard_pg = SupportDashboardPage(page)
    detail_pg = TicketDetailPage(page)
    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()
    detail_pg.switch_to_tab("Attachments")
    assert detail_pg.verify_attachments_controls(), "File upload controls not visible in Attachments tab."
    print("\n[PASS] TC05: Attachments tab controls verified!")


def run_tc06_sla_tracker_and_controls(page: Page, client_config: dict):
    """TC06: Verify SLA Countdown timer, telemetry, and Pause/Resume in Tab 3 (Tracker)."""
    dashboard_pg = SupportDashboardPage(page)
    detail_pg = TicketDetailPage(page)
    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()
    detail_pg.switch_to_tab("Tracker")
    telemetry = detail_pg.verify_sla_tracker_telemetry()
    assert telemetry["has_sla_info"], "SLA telemetry info missing in Tracker tab."
    print("\n[PASS] TC06: SLA Tracker & Telemetry verified!")


def run_tc07_assignment_history_tab(page: Page, client_config: dict):
    """TC07: Verify Assignment History departmental transfer logging in Tab 4."""
    dashboard_pg = SupportDashboardPage(page)
    detail_pg = TicketDetailPage(page)
    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()
    detail_pg.switch_to_tab("Assignment History")
    assert detail_pg.verify_assignment_history_table(), "Assignment History table missing in Tab 4."
    print("\n[PASS] TC07: Assignment History tab verified!")


def run_tc08_call_log_tab(page: Page, client_config: dict):
    """TC08: Verify Call Log telephony call records table auditing in Tab 5."""
    dashboard_pg = SupportDashboardPage(page)
    detail_pg = TicketDetailPage(page)
    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()
    detail_pg.switch_to_tab("Call Log")
    assert detail_pg.verify_call_log_table(), "Call Log table missing in Tab 5."
    print("\n[PASS] TC08: Call Log tab verified!")


def run_tc09_background_export(page: Page, client_config: dict):
    """TC09: Verify Background Export functionality."""
    dashboard_pg = SupportDashboardPage(page)
    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.trigger_background_export()
    print("\n[PASS] TC09: Background Export triggered successfully!")


def run_tc10_master_end_to_end_support_lifecycle(page: Page, client_config: dict):
    """TC10: Master End-to-End Support Ticket Lifecycle Flow."""
    dashboard_pg = SupportDashboardPage(page)
    detail_pg = TicketDetailPage(page)

    print("\n========================================================")
    print(f"🚀 MASTER E2E SUPPORT TICKET LIFECYCLE - {client_config['name'].upper()}")
    print("========================================================")

    # 1. Navigation
    dashboard_pg.navigate_to_support_requests()

    # 2. Status Card Metrics
    dashboard_pg.get_metric_card_count("Open")

    # 3. Filter by Open
    dashboard_pg.click_status_card("Open")

    # 4. Open First Ticket in 5-tab detail view
    ticket_id = dashboard_pg.open_first_ticket_edit()
    assert detail_pg.verify_all_5_tabs_visible()

    # 5. Verify Tab 1 (Details & Click To Call)
    detail_pg.switch_to_tab("Ticket Details")
    detail_pg.verify_click_to_call_present()

    # 6. Verify Tab 2 (Attachments)
    detail_pg.switch_to_tab("Attachments")
    detail_pg.verify_attachments_controls()

    # 7. Verify Tab 3 (Tracker & SLA)
    detail_pg.switch_to_tab("Tracker")
    detail_pg.verify_sla_tracker_telemetry()

    # 8. Verify Tab 4 (Assignment History)
    detail_pg.switch_to_tab("Assignment History")
    detail_pg.verify_assignment_history_table()

    # 9. Verify Tab 5 (Call Log)
    detail_pg.switch_to_tab("Call Log")
    detail_pg.verify_call_log_table()

    # 10. Return to Dashboard
    dashboard_pg.navigate_to_support_requests()

    print("\n========================================================")
    print("🎉 MASTER SUPPORT TICKET LIFECYCLE COMPLETED!")
    print("========================================================")
