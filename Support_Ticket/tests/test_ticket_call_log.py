"""
Test Suite: Assignment History & Call Log Tabs (Playwright)
Validates Tab 4 (Assignment History) and Tab 5 (Call Log) auditing.
"""
import pytest
from pages.support_dashboard_page import SupportDashboardPage
from pages.ticket_detail_page import TicketDetailPage


@pytest.mark.p2
@pytest.mark.assignment
def test_tc_cms_07_verify_assignment_history_tab(authenticated_page):
    """
    TC-CMS-07: Verify Assignment History departmental transfer logging in Tab 4.
    1. Open ticket details view.
    2. Switch to Tab 4: Assignment History.
    3. Verify assignment audit table is present.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    detail_pg = TicketDetailPage(authenticated_page)

    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()

    detail_pg.switch_to_tab("Assignment History")
    table_ok = detail_pg.verify_assignment_history_table()
    assert table_ok, "Assignment History table is not visible in Tab 4."
    print("\n[PASS] TC-CMS-07: Assignment History tab verified successfully!")


@pytest.mark.p2
@pytest.mark.calllog
def test_tc_cms_09_verify_call_log_tab(authenticated_page):
    """
    TC-CMS-09: Verify Call Log auditing in Tab 5.
    1. Open ticket details view.
    2. Switch to Tab 5: Call Log.
    3. Verify telephony call records table is present.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    detail_pg = TicketDetailPage(authenticated_page)

    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()

    detail_pg.switch_to_tab("Call Log")
    table_ok = detail_pg.verify_call_log_table()
    assert table_ok, "Call Log table is not visible in Tab 5."
    print("\n[PASS] TC-CMS-09: Call Log tab verified successfully!")
