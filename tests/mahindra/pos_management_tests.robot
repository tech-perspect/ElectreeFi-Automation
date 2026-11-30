*** Settings ***
Documentation    Automated Test Suite for Module 3: POS Management (Device Inventory & Device Models).
...              Covers Critical (P1) and Medium (P2) functional and UI test scenarios.
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/pos_management_page.robot
Resource         ../../config/test_config.robot
Test Teardown    Close Application Browser

*** Test Cases ***
TC01: Navigate To POS Device Inventory and Verify Data Grid
    [Documentation]    Navigates to POS Device Inventory and validates the Kendo data grid headers, columns, and records.
    [Tags]             Smoke    Critical    Regression    pos_management    device_inventory    p1    severity_critical
    Login To Portal
    Navigate To POS Device Inventory Page Via URL
    Verify POS Device Inventory Page Loaded
    Verify POS Device Inventory Grid Has Records
    Page Should Contain Element         ${POS_INVENTORY_HEADER_SERIAL}
    Page Should Contain Element         ${POS_INVENTORY_HEADER_MODEL}
    Page Should Contain Element         ${POS_INVENTORY_HEADER_STATUS}
    Page Should Contain Element         ${POS_INVENTORY_HEADER_ACTION}
    Capture Page Screenshot             pos_tc01_inventory_grid_verified.png
    Log To Console                      \n[PASS] TC01: POS Device Inventory data grid and column headers verified.

TC02: Search Device in Inventory with Search Query
    [Documentation]    Performs column search in Device Inventory grid, verifies filtered data, and validates Add Device modal form.
    [Tags]             Smoke    Regression    pos_management    search_filter    p1    severity_high
    Login To Portal
    Navigate To POS Device Inventory Page Via URL
    Verify POS Device Inventory Page Loaded
    Search POS Device In Inventory      POS-202508-00004
    Wait Until Page Contains Element    ${POS_INVENTORY_FIRST_ROW}    timeout=10s
    Element Should Contain              ${POS_INVENTORY_FIRST_ROW}    POS-202508-00004
    Capture Page Screenshot             pos_tc02_inventory_search_result.png
    Clear POS Device Inventory Filter
    Open Add POS Device Modal
    Verify Add Device Form Or Modal Loaded
    Capture Page Screenshot             pos_tc02_add_device_modal_loaded.png
    Close Add POS Device Modal
    Log To Console                      \n[PASS] TC02: POS Device search and Add Device modal verified.

TC03: Navigate To POS Device Models Page and Verify Model Catalog
    [Documentation]    Navigates to POS Device Models page and verifies the model catalog table columns and records.
    [Tags]             Smoke    Regression    pos_management    device_models    p1    severity_high
    Login To Portal
    Navigate To POS Device Models Page Via URL
    Verify POS Device Models Page Loaded
    Verify POS Device Models Grid Has Records
    Page Should Contain Element         ${POS_MODELS_HEADER_ID}
    Page Should Contain Element         ${POS_MODELS_HEADER_NAME}
    Page Should Contain Element         ${POS_MODELS_HEADER_STATUS}
    Page Should Contain Element         ${POS_MODELS_HEADER_ACTION}
    Capture Page Screenshot             pos_tc03_device_models_catalog_verified.png
    Log To Console                      \n[PASS] TC03: POS Device Models catalog and table headers verified.

TC04: Verify POS Device Models Elements and Action Buttons
    [Documentation]    Verifies POS Device Models action buttons (Edit, View) and column filter functionality.
    [Tags]             Regression    pos_management    device_models_actions    p2    severity_medium
    Login To Portal
    Navigate To POS Device Models Page Via URL
    Verify POS Device Models Page Loaded
    Verify POS Device Models Action Buttons Visible
    Search Or Filter Device Models      Paytm
    Wait Until Page Contains Element    ${POS_MODELS_FIRST_ROW}    timeout=10s
    Element Should Contain              ${POS_MODELS_FIRST_ROW}    Paytm
    Capture Page Screenshot             pos_tc04_models_filtered_and_actions.png
    Clear Device Models Filter
    Log To Console                      \n[PASS] TC04: POS Device Models action buttons and filtering verified.

TC05: Verify Sidebar Submenu Navigation For POS Management
    [Documentation]    Verifies expanding the POS Management master menu from sidebar and navigating to Device Inventory and Device Models submodules.
    [Tags]             Regression    pos_management    sidebar_navigation    p2    severity_medium
    Login To Portal
    Navigate To POS Device Inventory Page Via Sidebar
    Verify POS Device Inventory Page Loaded
    Verify POS Sidebar Submenu Expanded
    Capture Page Screenshot             pos_tc05_sidebar_nav_inventory.png
    Navigate To POS Device Models Page Via Sidebar
    Verify POS Device Models Page Loaded
    Capture Page Screenshot             pos_tc05_sidebar_nav_models.png
    Log To Console                      \n[PASS] TC05: Sidebar submenu navigation for POS Management verified.
