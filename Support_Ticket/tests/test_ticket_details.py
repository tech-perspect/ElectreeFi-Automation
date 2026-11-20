"""
Test Suite: Ticket Details & 5-Tab Navigation View (Playwright)
Validates Edit | View navigation, the 5 tabs existence, and Click-to-Call telephony button.
"""
import pytest
from pages.support_dashboard_page import SupportDashboardPage
from pages.ticket_detail_page import TicketDetailPage


@pytest.mark.p0
@pytest.mark.tabs
def test_tc_cms_03_verify_5_tabs_detail_view(authenticated_page):
    """
    TC-CMS-03: Verify clicking 'Edit | View' opens 5-tab detail view.
    1. Navigate to Support Requests dashboard.
    2. Click 'Edit | View' on the first ticket record.
    3. Assert URL is /Support/AssistanceNew/EditSupportTicket?Tab=1&TicketNo={id}.
    4. Assert all 5 tabs exist: Ticket Details, Attachments, Tracker, Assignment History, Call Log.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    detail_pg = TicketDetailPage(authenticated_page)

    dashboard_pg.navigate_to_support_requests()
    ticket_id = dashboard_pg.open_first_ticket_edit()

    # Verify EditSupportTicket in URL
    current_url = authenticated_page.url
    assert "EditSupportTicket" in current_url, f"Expected 'EditSupportTicket' in URL, got {current_url}"

    # Verify all 5 tabs
    tabs_ok = detail_pg.verify_all_5_tabs_visible()
    assert tabs_ok, "Not all 5 detail tabs were detected on the Edit Support Ticket view."
    print(f"\n[PASS] TC-CMS-03: Successfully loaded 5-tab detail view for Ticket #{ticket_id}!")


@pytest.mark.p1
@pytest.mark.telephony
def test_tc_cms_04_verify_click_to_call_telephony(authenticated_page):
    """
    TC-CMS-04: Verify Click-to-Call telephony trigger in Tab 1 (Ticket Details).
    1. Open ticket details view.
    2. Ensure Tab 1 (Ticket Details) is active.
    3. Assert green [Click To Call] button is visible.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    detail_pg = TicketDetailPage(authenticated_page)

    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()

    detail_pg.switch_to_tab("Ticket Details")
    has_call_btn = detail_pg.verify_click_to_call_present()
    assert has_call_btn, "Green [Click To Call] button was not found in Tab 1."
    print("\n[PASS] TC-CMS-04: Click-to-Call telephony button verified in Ticket Details tab!")
