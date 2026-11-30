"""
Test Suite: Attachments Management in Tab 2 (Playwright)
Validates file browser input, upload button, and attachments data grid.
"""
import pytest
from pages.support_dashboard_page import SupportDashboardPage
from pages.ticket_detail_page import TicketDetailPage


@pytest.mark.p1
@pytest.mark.attachments
def test_tc_cms_05_verify_attachments_tab(authenticated_page):
    """
    TC-CMS-05: Verify Document Upload & Controls in Tab 2 (Attachments).
    1. Open ticket details view.
    2. Switch to Tab 2: Attachments.
    3. Assert file upload controls are present.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    detail_pg = TicketDetailPage(authenticated_page)

    dashboard_pg.navigate_to_support_requests()
    dashboard_pg.open_first_ticket_edit()

    detail_pg.switch_to_tab("Attachments")
    controls_ok = detail_pg.verify_attachments_controls()
    assert controls_ok, "File upload controls were not detected in Attachments tab."
    print("\n[PASS] TC-CMS-05: Attachments tab controls verified successfully!")
