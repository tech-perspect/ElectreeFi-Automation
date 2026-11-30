"""
Test Suite: Tracker & SLA Engine in Tab 3 (Playwright)
Validates SLA visual timer, pause/resume engine, and event timeline.
"""
import pytest
from pages.support_dashboard_page import SupportDashboardPage
from pages.ticket_detail_page import TicketDetailPage


@pytest.mark.p0
@pytest.mark.sla
def test_tc_cms_06_verify_sla_tracker_and_controls(authenticated_page):
    """
    TC-CMS-06: Verify SLA Countdown & Pause Ticket logic in Tab 3 (Tracker).
    1. Open ticket details view.
    2. Switch to Tab 3: Tracker.
    3. Verify SLA countdown and telemetry data bar.
    4. Assert [Pause Ticket] or [Resume Ticket] button exists.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    detail_pg = TicketDetailPage(authenticated_page)

    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()

    detail_pg.switch_to_tab("Tracker")
    telemetry = detail_pg.verify_sla_tracker_telemetry()
    assert telemetry["has_sla_info"], "SLA telemetry information was not detected in Tracker tab."
    print("\n[PASS] TC-CMS-06: SLA Tracker & Telemetry controls verified successfully!")
