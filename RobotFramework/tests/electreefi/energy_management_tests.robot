*** Settings ***
Documentation    Comprehensive automated test suite for Module 1: Energy Management.
...              Validates Charger Load and Energy Consumption reporting, filtering,
...              grid/chart views, date range validation, and sidebar accordion navigation.
Resource         ../../config/test_config.robot
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/energy_management_page.robot
Test Setup       Login To Portal
Test Teardown    Close Application Browser

*** Test Cases ***
TC01: Navigate To Charger Load Report and Verify Page Elements
    [Documentation]    Verify navigation to Charger Load report and ensure all key elements,
    [Tags]             Smoke    Critical    Regression
    ...                dropdown filters, date picker, sub-tabs, and chart containers are rendered.
    [Tags]             Smoke    Critical    Regression    energy_management    charger_load    p1    severity_high
    Navigate To Charger Load Page    via_sidebar=${False}
    Verify Charger Load Page Loaded
    Element Should Be Visible           ${EM_CPO_DROPDOWN}
    Element Should Be Visible           ${EM_DATERANGE_BUTTON}
    Element Should Be Visible           ${CHARGER_LOAD_IDLE_LOSS_TAB}
    Element Should Be Visible           ${CHARGER_LOAD_CONSUMPTION_TAB}
    Element Should Be Visible           ${CHARGER_LOAD_LOAD_TAB}
    Page Should Contain Element         ${EM_VIEW_DROPDOWN_BUTTON}
    Capture Page Screenshot             em_tc01_charger_load_elements.png
    Log To Console                      \n[PASS] TC01: Charger Load report page elements verified successfully.

TC02: Filter Charger Load Report With Valid Criteria
    [Documentation]    Verify filtering the Charger Load report using valid CPO and date range criteria.
    [Tags]             Smoke    Critical    Regression    energy_management    charger_load    filter    p1    severity_high
    Navigate To Charger Load Page    via_sidebar=${False}
    Filter Charger Load Report          cpo=ElectreeFi
    ${selected_cpo}=                    Get Selected List Label    ${EM_CPO_DROPDOWN}
    Should Contain                      ${selected_cpo}            ElectreeFi
    Filter Charger Load Report          date_range=Last 7 Days
    ${date_text}=                       Get Current Date Range Displayed
    Should Not Be Empty                 ${date_text}
    Wait Until Page Contains Element    ${EM_ENERGY_LOSS_CONTAINER}    timeout=${DEFAULT_TIMEOUT}
    Capture Page Screenshot             em_tc02_charger_load_filter_applied.png
    Log To Console                      \n[PASS] TC02: Charger Load report filtered with valid criteria and verified.

TC03: Navigate To Energy Consumption Report and Verify Grid
    [Documentation]    Verify navigation to Energy Consumption report, confirm sub-tabs,
    [Tags]             Smoke    Regression
    ...                toggle between Chart View and Grid View, and verify export option.
    [Tags]             Smoke    Regression    energy_management    energy_consumption    grid    p1    severity_high
    Navigate To Energy Consumption Page    via_sidebar=${False}
    Verify Energy Consumption Page Loaded
    Page Should Contain Element         ${METER_LOAD_ENERGY_LOSS_TAB}
    Page Should Contain Element         ${METER_LOAD_ENERGY_USAGE_TAB}
    Page Should Contain Element         ${METER_LOAD_METER_LOGS_TAB}
    Page Should Contain Element         ${METER_LOAD_HUB_LAYOUT_TAB}
    Switch View To Grid Mode
    Wait Until Page Contains Element    ${EM_ENERGY_LOSS_CONTAINER}    timeout=${DEFAULT_TIMEOUT}
    Switch View To Chart Mode
    Wait Until Page Contains Element    ${EM_ENERGY_LOSS_CONTAINER}    timeout=${DEFAULT_TIMEOUT}
    Export Report
    Capture Page Screenshot             em_tc03_energy_consumption_grid.png
    Log To Console                      \n[PASS] TC03: Energy Consumption report and Grid/Chart view switching verified.

TC04: Energy Consumption Date Range Validation
    [Documentation]    Verify Date Range Picker behavior by validating that cancelling a date selection
    [Tags]             Regression
    ...                preserves active dates, and custom range inputs are properly structured.
    [Tags]             Regression    energy_management    energy_consumption    negative    validation    p2    severity_medium
    Navigate To Energy Consumption Page    via_sidebar=${False}
    ${initial_date_range}=              Get Current Date Range Displayed
    Should Not Be Empty                 ${initial_date_range}
    Open Date Range Picker
    Close Date Range Picker Via Cancel
    ${after_cancel_range}=              Get Current Date Range Displayed
    Should Be Equal                     ${initial_date_range}          ${after_cancel_range}
    Open Date Range Picker
    Click Element                       ${EM_RANGE_CUSTOM_RANGE}
    Wait Until Page Contains Element    ${EM_DATERANGE_START_INPUT}    timeout=5s
    Wait Until Page Contains Element    ${EM_DATERANGE_END_INPUT}      timeout=5s
    Clear Element Text                  ${EM_DATERANGE_START_INPUT}
    Input Text                          ${EM_DATERANGE_START_INPUT}    2099-12-31
    Close Date Range Picker Via Cancel
    ${preserved_range}=                 Get Current Date Range Displayed
    Should Be Equal                     ${initial_date_range}          ${preserved_range}
    Capture Page Screenshot             em_tc04_daterange_validation.png
    Log To Console                      \n[PASS] TC04: Energy Consumption date range picker cancel & validation verified.

TC05: Verify Sidebar Accordion Expand and Submenu Navigation for Energy Management
    [Documentation]    Verify expanding the 'Energy Management' accordion in the sidebar menu
    [Tags]             Regression
    ...                and navigating successfully to both 'Charger Load' and 'Energy Consumption' submodules.
    [Tags]             Regression    energy_management    sidebar    navigation    accordion    p1    severity_high
    Wait Until Page Contains Element    ${SIDEBAR_ENERGY_MANAGEMENT_MENU}    timeout=${DEFAULT_TIMEOUT}
    Expand Energy Management Menu
    Navigate To Charger Load Page Via Sidebar
    Verify Charger Load Page Loaded
    Expand Energy Management Menu
    Navigate To Energy Consumption Page Via Sidebar
    Verify Energy Consumption Page Loaded
    Capture Page Screenshot             em_tc05_sidebar_navigation.png
    Log To Console                      \n[PASS] TC05: Sidebar accordion expansion and submenu navigation verified.
