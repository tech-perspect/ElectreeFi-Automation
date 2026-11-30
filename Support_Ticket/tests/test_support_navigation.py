"""
Test Suite: Support Navigation & Menu Hierarchy (Playwright)
Validates left navigation expansion and page load for Support Requests.
"""
import pytest
from pages.support_dashboard_page import SupportDashboardPage


@pytest.mark.p0
@pytest.mark.navigation
def test_tc_cms_01_verify_navigation_to_support_requests(authenticated_page):
    """
    TC-CMS-01: Verify navigation to Support Requests page.
    1. Click 'Support' on left navigation (#SuperParent_343).
    2. Click 'Support Requests' (#Parent_384).
    3. Assert URL is /Support/AssistanceNew and page title / grid loads.
    """
    dashboard_pg = SupportDashboardPage(authenticated_page)
    dashboard_pg.navigate_to_support_requests()

    # Assert URL contains Support/AssistanceNew
    current_url = authenticated_page.url
    assert "Support/AssistanceNew" in current_url, f"Expected Support/AssistanceNew in URL, got {current_url}"

    # Assert Table grid is present
    has_grid = dashboard_pg.is_visible(dashboard_pg.TICKETS_TABLE)
    assert has_grid, "Support Requests ticket grid table is not visible after navigation."
    print("\n[PASS] TC-CMS-01: Support Requests navigation verified successfully!")
