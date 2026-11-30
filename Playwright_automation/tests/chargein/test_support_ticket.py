"""
Support Requests & Ticketing Management Suite for Mahindra (Charge_IN / M&M) (Playwright).
Covers 20 high-priority and high-severity test cases:
Dashboard navigation, metric cards filtering, global ticket search, date range picker,
grid pagination, +Create validation, 5-tab detail view, customer & vehicle telemetry,
telephony click-to-call, edit address, priority/category, attachments upload & grid,
SLA countdown timer, pause/resume, event timeline, assignment history, call logs,
and master end-to-end support lifecycle flow.
"""
import pytest
from tests.common.support_flows import (
    run_tc01_navigation_to_support_requests,
    run_tc02_metric_cards_total_and_open,
    run_tc03_metric_cards_multi_status_filtering,
    run_tc04_global_search_by_ticket_id,
    run_tc05_search_by_customer_mobile_or_email,
    run_tc06_date_range_picker_filter,
    run_tc07_table_grid_columns_and_headers,
    run_tc08_pagination_and_page_size_controls,
    run_tc09_create_ticket_dialog_validation,
    run_tc10_open_five_tabs_detail_view,
    run_tc11_tab1_customer_and_vehicle_telemetry,
    run_tc12_tab1_click_to_call_telephony,
    run_tc13_tab1_edit_customer_address,
    run_tc14_tab1_priority_and_category_metadata,
    run_tc15_tab2_document_upload_controls,
    run_tc16_tab2_attachments_grid_inspection,
    run_tc17_tab3_sla_countdown_timer_telemetry,
    run_tc18_tab3_sla_pause_and_resume_controls,
    run_tc19_tab4_and_tab5_assignment_history_and_call_log,
    run_tc20_master_end_to_end_support_lifecycle
)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc01_navigation_to_support_requests(authenticated_page, client_config):
    """TC01: Verify navigation to Support Requests via left menu hierarchy & breadcrumbs."""
    run_tc01_navigation_to_support_requests(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc02_metric_cards_total_and_open(authenticated_page, client_config):
    """TC02: Verify status metric cards counter accuracy and grid filtering."""
    run_tc02_metric_cards_total_and_open(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc03_metric_cards_multi_status_filtering(authenticated_page, client_config):
    """TC03: Verify multi-status metric cards (Open, In Progress, Paused, Beyond Target)."""
    run_tc03_metric_cards_multi_status_filtering(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc04_global_search_by_ticket_id(authenticated_page, client_config):
    """TC04: Verify Global Search by unique Ticket ID and exact grid record matching."""
    run_tc04_global_search_by_ticket_id(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc05_search_by_customer_mobile_or_email(authenticated_page, client_config):
    """TC05: Verify search filter by Customer Mobile Number and Email ID."""
    run_tc05_search_by_customer_mobile_or_email(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc06_date_range_picker_filter(authenticated_page, client_config):
    """TC06: Verify Date Range Picker filtering (Today, Last 7 Days, Month-to-Date)."""
    run_tc06_date_range_picker_filter(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc07_table_grid_columns_and_headers(authenticated_page, client_config):
    """TC07: Verify Table Grid Header Columns, Sorting, and Alignment."""
    run_tc07_table_grid_columns_and_headers(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc08_pagination_and_page_size_controls(authenticated_page, client_config):
    """TC08: Verify Pagination Controls, Page Navigation, and Record Counts."""
    run_tc08_pagination_and_page_size_controls(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc09_create_ticket_dialog_validation(authenticated_page, client_config):
    """TC09: Verify '+ Create Ticket' modal trigger, required fields, and dismissal."""
    run_tc09_create_ticket_dialog_validation(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc10_open_five_tabs_detail_view(authenticated_page, client_config):
    """TC10: Verify opening Ticket Details view renders all 5 primary navigation tabs."""
    run_tc10_open_five_tabs_detail_view(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc11_tab1_customer_and_vehicle_telemetry(authenticated_page, client_config):
    """TC11: Tab 1 - Verify Customer & EV Vehicle telemetry details (Name, Phone, Model, VIN)."""
    run_tc11_tab1_customer_and_vehicle_telemetry(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc12_tab1_click_to_call_telephony(authenticated_page, client_config):
    """TC12: Tab 1 - Verify Click-to-Call telephony integration and telephony popover trigger."""
    run_tc12_tab1_click_to_call_telephony(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc13_tab1_edit_customer_address(authenticated_page, client_config):
    """TC13: Tab 1 - Verify Edit Customer Address modal validation and update workflow."""
    run_tc13_tab1_edit_customer_address(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc14_tab1_priority_and_category_metadata(authenticated_page, client_config):
    """TC14: Tab 1 - Verify Ticket Priority (Urgent/High/Normal) and Category update controls."""
    run_tc14_tab1_priority_and_category_metadata(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc15_tab2_document_upload_controls(authenticated_page, client_config):
    """TC15: Tab 2 - Verify Document / Attachment upload controls and accepted MIME types."""
    run_tc15_tab2_document_upload_controls(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc16_tab2_attachments_grid_inspection(authenticated_page, client_config):
    """TC16: Tab 2 - Verify Attachment Grid inspection, file metadata, and download trigger."""
    run_tc16_tab2_attachments_grid_inspection(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc17_tab3_sla_countdown_timer_telemetry(authenticated_page, client_config):
    """TC17: Tab 3 - Verify SLA Engine Active Countdown timer, telemetry, and progress bar."""
    run_tc17_tab3_sla_countdown_timer_telemetry(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc18_tab3_sla_pause_and_resume_controls(authenticated_page, client_config):
    """TC18: Tab 3 - Verify SLA Pause Ticket and Resume Ticket workflow controls."""
    run_tc18_tab3_sla_pause_and_resume_controls(authenticated_page, client_config)


@pytest.mark.high
@pytest.mark.p1
@pytest.mark.support
def test_tc19_tab4_and_tab5_assignment_history_and_call_log(authenticated_page, client_config):
    """TC19: Tab 4 & 5 - Verify Event Timeline, Assignment History, and Call Log tables."""
    run_tc19_tab4_and_tab5_assignment_history_and_call_log(authenticated_page, client_config)


@pytest.mark.critical
@pytest.mark.p0
@pytest.mark.support
def test_tc20_master_end_to_end_support_lifecycle(authenticated_page, client_config):
    """TC20: Master End-to-End Support Ticket Lifecycle Flow across Dashboard and All 5 Tabs."""
    run_tc20_master_end_to_end_support_lifecycle(authenticated_page, client_config)
