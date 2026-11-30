*** Settings ***
Documentation    Automated test suite for Module 2: Alert Management (Alert Configuration & My Alerts).
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/alert_management_page.robot
Resource         ../../config/test_config.robot
Test Teardown    Close Application Browser

*** Test Cases ***
TC01: Navigate To Alert Configuration Page and Verify UI Elements
    [Documentation]    Logs into the portal, navigates to Alert Configuration, and verifies header, status cards, and Create Alert form.
    [Tags]             Smoke    Critical    Regression    alert_management    alert_configuration    ui_verification    p1    severity_high
    Set Selenium Speed                   0.2s

    # Step 1: Login
    Login To Portal

    # Step 2: Navigate to Alert Configuration page directly
    Navigate To Alert Configuration Page Direct
    Verify Alert Configuration Page Loaded
    Capture Page Screenshot              alert_config_page_loaded.png

    # Step 3: Open Create Alert form and verify elements
    Navigate To Create Alert Configuration Form
    Verify Create Alert Configuration Form Elements
    Capture Page Screenshot              alert_create_form_verified.png

    Log To Console                       \n[PASS] TC01: Alert Configuration Page and Create Form UI Elements verified.

TC02: Verify Alert Rules / Configurations Grid Loaded
    [Documentation]    Logs into the portal, loads Alert Configuration grid, verifies rules data, and tests status card filtering.
    [Tags]             Smoke    Critical    Regression    alert_management    alert_configuration    grid_verification    p1    severity_critical
    Set Selenium Speed                   0.2s

    # Step 1: Login
    Login To Portal

    # Step 2: Navigate to Alert Configuration
    Navigate To Alert Configuration Page Direct
    Verify Alert Rules / Configurations Grid Loaded
    Capture Page Screenshot              alert_config_grid_loaded.png

    # Step 3: Test status filter toggle (Inactive)
    Search Or Filter Alert Configurations    filter_by=Status    value=Inactive
    Capture Page Screenshot              alert_config_filtered_inactive.png

    # Step 4: Reset status filter to Active and verify populated records
    Search Or Filter Alert Configurations    filter_by=Status    value=Active
    Verify Alerts List Grid              grid_id=MasterAlert    min_rows=1
    Capture Page Screenshot              alert_config_filtered_active.png

    Log To Console                       \n[PASS] TC02: Alert Rules / Configurations Grid loaded and verified with status filters.

TC03: Navigate To My Alerts Page and Verify Alerts Feed
    [Documentation]    Logs into the portal, navigates to My Alerts (SentAlert), and verifies active alerts feed, counters, and table rows.
    [Tags]             Smoke    Regression    alert_management    my_alerts    alerts_feed    p1    severity_high
    Set Selenium Speed                   0.2s

    # Step 1: Login
    Login To Portal

    # Step 2: Navigate to My Alerts
    Navigate To My Alerts Page Direct
    Verify My Alerts Page Loaded
    Verify Alerts List Grid              grid_id=SentAlert    min_rows=1
    Capture Page Screenshot              my_alerts_feed_loaded.png

    Log To Console                       \n[PASS] TC03: My Alerts monitoring feed loaded and verified successfully.

TC04: Filter My Alerts By Date / Search Criteria
    [Documentation]    Logs into the portal, navigates to My Alerts, applies severity column filter and status card filters.
    [Tags]             Regression    alert_management    my_alerts    filter_alerts    p1    severity_high
    Set Selenium Speed                   0.2s

    # Step 1: Login
    Login To Portal

    # Step 2: Navigate to My Alerts
    Navigate To My Alerts Page Direct
    Verify My Alerts Page Loaded

    # Step 3: Filter by Severity / Priority
    Filter My Alerts By Date Or Severity    filter_type=Severity    filter_value=High
    Verify Alerts List Grid                 grid_id=SentAlert    min_rows=1
    Verify My Alerts Filtered By Priority   High
    Capture Page Screenshot                 my_alerts_filtered_by_severity.png

    # Step 4: Clear Column Filter
    Clear My Alerts Column Filter           column_name=Priority

    # Step 5: Filter by Status toggle card
    Filter My Alerts By Date Or Severity    filter_type=Status    filter_value=Active
    Verify Alerts List Grid                 grid_id=SentAlert    min_rows=1
    Capture Page Screenshot                 my_alerts_filtered_by_status.png

    Log To Console                       \n[PASS] TC04: My Alerts filtered by severity and status successfully.

TC05: Verify Sidebar Submenu Navigation For Alert Management
    [Documentation]    Logs into the portal, verifies SuperParent_408 accordion expansion, and navigates to both sub-modules via sidebar.
    [Tags]             Regression    alert_management    sidebar_navigation    menu_verification    p2    severity_medium
    Set Selenium Speed                   0.2s

    # Step 1: Login
    Login To Portal

    # Step 2: Expand sidebar submenu and verify child elements
    Expand Alert Management Sidebar Submenu
    Capture Page Screenshot              alert_sidebar_submenu_expanded.png

    # Step 3: Navigate to Alert Configuration via sidebar Parent_410
    Navigate To Alert Configuration Page Via Sidebar
    Verify Alert Configuration Page Loaded
    Capture Page Screenshot              alert_config_via_sidebar.png

    # Step 4: Navigate to My Alerts via sidebar Parent_411
    Navigate To My Alerts Page Via Sidebar
    Verify My Alerts Page Loaded
    Capture Page Screenshot              my_alerts_via_sidebar.png

    Log To Console                       \n[PASS] TC05: Alert Management sidebar menu and submenu navigation verified.
