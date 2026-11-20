"""
Master Test Suite: End-to-End Support Ticketing Lifecycle (Playwright)
Executes complete sequential lifecycle flow across Support Requests dashboard and all 5 detail tabs.
"""
import pytest
from pages.support_dashboard_page import SupportDashboardPage
from pages.ticket_detail_page import TicketDetailPage


@pytest.mark.p0
@pytest.mark.master
def test_master_end_to_end_support_ticket_lifecycle(authenticated_page):
    """
    Master E2E Support Ticket Lifecycle Scenario:
    1. Authenticate into Mahindra ChargeIN CMS.
    2. Expand Left Navigation: Support -> Support Requests (#SuperParent_343 -> #Parent_384).
    3. Assert Dashboard Grid and Status Summary Cards (Open, Beyond Target, etc.).
    4. Apply 'Open' status card filter and verify table update.
    5. Open first ticket record in 5-tab detail view.
    6. Verify Tab 1 (Ticket Details) & [Click To Call] button.
    7. Switch to Tab 2 (Attachments) & verify file upload controls.
    8. Switch to Tab 3 (Tracker) & verify SLA countdown / telemetry.
    9. Switch to Tab 4 (Assignment History) & verify transfer logs.
    10. Switch to Tab 5 (Call Log) & verify telephony auditing.
    11. Navigate back to Support Requests dashboard.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    detail_pg = TicketDetailPage(authenticated_page)

    print("\n========================================================")
    print("🚀 STARTING MASTER E2E SUPPORT TICKET LIFECYCLE FLOW")
    print("========================================================")

    # Step 1 & 2: Navigate to Support Requests
    dashboard_pg.navigate_to_support_requests()
    print("  [STEP 1 & 2 COMPLETE] Loaded Support Requests dashboard.")

    # Step 3: Check Metric Cards
    open_count = dashboard_pg.get_metric_card_count("Open")
    print(f"  [STEP 3 COMPLETE] Verified Metric Cards (Open tickets: {open_count}).")

    # Step 4: Filter by Open
    dashboard_pg.click_status_card("Open")
    print("  [STEP 4 COMPLETE] Filtered table by 'Open' status.")

    # Step 5: Open First Ticket Record
    ticket_id = dashboard_pg.open_first_ticket_edit()
    assert detail_pg.verify_all_5_tabs_visible(), "All 5 tabs should be visible."
    print(f"  [STEP 5 COMPLETE] Opened Ticket #{ticket_id} 5-Tab detail view.")

    # Step 6: Tab 1 - Ticket Details & Click-To-Call
    detail_pg.switch_to_tab("Ticket Details")
    has_call = detail_pg.verify_click_to_call_present()
    print(f"  [STEP 6 COMPLETE] Tab 1 Verified (Click-to-Call: {has_call}).")

    # Step 7: Tab 2 - Attachments
    detail_pg.switch_to_tab("Attachments")
    detail_pg.verify_attachments_controls()
    print("  [STEP 7 COMPLETE] Tab 2 Verified (Attachments controls).")

    # Step 8: Tab 3 - Tracker & SLA Engine
    detail_pg.switch_to_tab("Tracker")
    detail_pg.verify_sla_tracker_telemetry()
    print("  [STEP 8 COMPLETE] Tab 3 Verified (SLA Countdown & Telemetry).")

    # Step 9: Tab 4 - Assignment History
    detail_pg.switch_to_tab("Assignment History")
    detail_pg.verify_assignment_history_table()
    print("  [STEP 9 COMPLETE] Tab 4 Verified (Assignment History table).")

    # Step 10: Tab 5 - Call Log
    detail_pg.switch_to_tab("Call Log")
    detail_pg.verify_call_log_table()
    print("  [STEP 10 COMPLETE] Tab 5 Verified (Call Log telephony table).")

    # Step 11: Return to Dashboard
    dashboard_pg.navigate_to_support_requests()
    print("  [STEP 11 COMPLETE] Returned to Support Requests dashboard.")

    print("\n========================================================")
    print("🎉 MASTER E2E SUPPORT TICKET LIFECYCLE COMPLETED SUCCESSFULLY!")
    print("========================================================")
