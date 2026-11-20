"""
Support Requests & Ticketing Management Suite for Mahindra (Charge_IN / M&M) (Playwright).
Covers navigation, metric cards filtering, the 5 detail tabs, SLA countdown, and background export.
"""
import pytest
from tests.common.support_flows import (
    run_tc01_navigation_to_support_requests,
    run_tc02_metric_cards_and_filtering,
    run_tc03_five_tabs_detail_view,
    run_tc04_click_to_call_telephony,
    run_tc05_attachments_tab_controls,
    run_tc06_sla_tracker_and_controls,
    run_tc07_assignment_history_tab,
    run_tc08_call_log_tab,
    run_tc09_background_export,
    run_tc10_master_end_to_end_support_lifecycle
)


@pytest.mark.p0
@pytest.mark.support
def test_tc01_navigation_to_support_requests(authenticated_page, client_config):
    """TC01: Verify navigation to Support Requests via left menu hierarchy."""
    run_tc01_navigation_to_support_requests(authenticated_page, client_config)


@pytest.mark.p1
@pytest.mark.support
def test_tc02_metric_cards_and_filtering(authenticated_page, client_config):
    """TC02: Verify status metric cards and table grid filtering."""
    run_tc02_metric_cards_and_filtering(authenticated_page, client_config)


@pytest.mark.p0
@pytest.mark.support
def test_tc03_five_tabs_detail_view(authenticated_page, client_config):
    """TC03: Verify clicking 'Edit | View' opens 5-tab detail view."""
    run_tc03_five_tabs_detail_view(authenticated_page, client_config)


@pytest.mark.p1
@pytest.mark.support
def test_tc04_click_to_call_telephony(authenticated_page, client_config):
    """TC04: Verify Click-to-Call telephony trigger in Tab 1 (Ticket Details)."""
    run_tc04_click_to_call_telephony(authenticated_page, client_config)


@pytest.mark.p1
@pytest.mark.support
def test_tc05_attachments_tab_controls(authenticated_page, client_config):
    """TC05: Verify Document Upload controls & grid in Tab 2 (Attachments)."""
    run_tc05_attachments_tab_controls(authenticated_page, client_config)


@pytest.mark.p0
@pytest.mark.support
def test_tc06_sla_tracker_and_controls(authenticated_page, client_config):
    """TC06: Verify SLA Countdown timer, telemetry, and Pause/Resume in Tab 3 (Tracker)."""
    run_tc06_sla_tracker_and_controls(authenticated_page, client_config)


@pytest.mark.p2
@pytest.mark.support
def test_tc07_assignment_history_tab(authenticated_page, client_config):
    """TC07: Verify Assignment History departmental transfer logging in Tab 4."""
    run_tc07_assignment_history_tab(authenticated_page, client_config)


@pytest.mark.p2
@pytest.mark.support
def test_tc08_call_log_tab(authenticated_page, client_config):
    """TC08: Verify Call Log telephony call records table auditing in Tab 5."""
    run_tc08_call_log_tab(authenticated_page, client_config)


@pytest.mark.p2
@pytest.mark.support
def test_tc09_background_export(authenticated_page, client_config):
    """TC09: Verify Background Export functionality."""
    run_tc09_background_export(authenticated_page, client_config)


@pytest.mark.p0
@pytest.mark.master
@pytest.mark.support
def test_tc10_master_end_to_end_support_lifecycle(authenticated_page, client_config):
    """TC10: Master End-to-End Support Ticket Lifecycle Flow across dashboard & all 5 tabs."""
    run_tc10_master_end_to_end_support_lifecycle(authenticated_page, client_config)
