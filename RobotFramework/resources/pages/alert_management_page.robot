*** Settings ***
Documentation    Page Object keywords for Module 2: Alert Management (Alert Configuration & My Alerts).
Library          SeleniumLibrary
Resource         ../../config/test_config.robot
Resource         ../locators/alert_management_locators.robot
Resource         ../common_keywords.robot

*** Keywords ***
# ========================================================
# Navigation Keywords
# ========================================================
Navigate To Alert Configuration Page
    [Arguments]    ${use_sidebar}=${False}
    [Documentation]    Navigates to Alert Configuration either via sidebar menu or direct URL.
    IF    ${use_sidebar}
        Navigate To Alert Configuration Page Via Sidebar
    ELSE
        Navigate To Alert Configuration Page Direct
    END

Navigate To Alert Configuration Page Direct
    [Documentation]    Directly navigates to the Alert Configuration URL.
    Go To    ${ALERT_CONFIG_URL}
    Wait Until Page Contains Element    ${ALERT_CONFIG_GRID}    timeout=${DEFAULT_TIMEOUT}

Navigate To Alert Configuration Page Via Sidebar
    [Documentation]    Expands sidebar SuperParent_408 and clicks child Parent_410.
    Wait Until Page Contains Element    ${ALERT_MGMT_SIDEBAR_MENU}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript
    ...    var p = document.getElementById('${ALERT_MGMT_SUPER_PARENT_ID}');
    ...    var sub = document.getElementById('${ALERT_MGMT_SUBMENU_ID}');
    ...    if (p && sub && !sub.classList.contains('show') && !sub.classList.contains('in')) {
    ...        p.scrollIntoView({block: 'center'});
    ...        p.click();
    ...    }
    Sleep    1s
    Wait Until Page Contains Element    ${ALERT_CONFIG_SIDEBAR_ITEM}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var c = document.getElementById('${ALERT_CONFIG_PARENT_ID}'); if(c) { c.click(); }
    Wait Until Page Contains Element    ${ALERT_CONFIG_GRID}            timeout=${DEFAULT_TIMEOUT}

Navigate To My Alerts Page
    [Arguments]    ${use_sidebar}=${False}
    [Documentation]    Navigates to My Alerts either via sidebar menu or direct URL.
    IF    ${use_sidebar}
        Navigate To My Alerts Page Via Sidebar
    ELSE
        Navigate To My Alerts Page Direct
    END

Navigate To My Alerts Page Direct
    [Documentation]    Directly navigates to My Alerts (SentAlert) URL.
    Go To    ${MY_ALERTS_URL}
    Wait Until Page Contains Element    ${MY_ALERTS_GRID}    timeout=${DEFAULT_TIMEOUT}

Navigate To My Alerts Page Via Sidebar
    [Documentation]    Expands sidebar SuperParent_408 and clicks child Parent_411.
    Wait Until Page Contains Element    ${ALERT_MGMT_SIDEBAR_MENU}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript
    ...    var p = document.getElementById('${ALERT_MGMT_SUPER_PARENT_ID}');
    ...    var sub = document.getElementById('${ALERT_MGMT_SUBMENU_ID}');
    ...    if (p && sub && !sub.classList.contains('show') && !sub.classList.contains('in')) {
    ...        p.scrollIntoView({block: 'center'});
    ...        p.click();
    ...    }
    Sleep    1s
    Wait Until Page Contains Element    ${MY_ALERTS_SIDEBAR_ITEM}       timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var c = document.getElementById('${MY_ALERTS_PARENT_ID}'); if(c) { c.click(); }
    Wait Until Page Contains Element    ${MY_ALERTS_GRID}               timeout=${DEFAULT_TIMEOUT}

Expand Alert Management Sidebar Submenu
    [Documentation]    Expands SuperParent_408 accordion and verifies child links are visible.
    Wait Until Page Contains Element    ${ALERT_MGMT_SIDEBAR_MENU}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript
    ...    var p = document.getElementById('${ALERT_MGMT_SUPER_PARENT_ID}');
    ...    var sub = document.getElementById('${ALERT_MGMT_SUBMENU_ID}');
    ...    if (p && sub && !sub.classList.contains('show') && !sub.classList.contains('in')) {
    ...        p.scrollIntoView({block: 'center'});
    ...        p.click();
    ...    }
    Sleep    1s
    Wait Until Page Contains Element    ${ALERT_CONFIG_SIDEBAR_ITEM}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${MY_ALERTS_SIDEBAR_ITEM}       timeout=${DEFAULT_TIMEOUT}
    Element Should Be Visible           ${ALERT_CONFIG_SIDEBAR_ITEM}
    Element Should Be Visible           ${MY_ALERTS_SIDEBAR_ITEM}

# ========================================================
# Alert Configuration Verification & Actions
# ========================================================
Verify Alert Configuration Page Loaded
    [Documentation]    Verifies that the Alert Configuration page, widgets, and grid are displayed.
    Wait Until Page Contains Element    ${ALERT_CONFIG_GRID}            timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${ALERT_CONFIG_HEADER_TITLE}
    Page Should Contain Element         ${ALERT_CONFIG_CREATE_BUTTON}
    Page Should Contain Element         ${ALERT_CONFIG_ACTIVE_CARD}
    Page Should Contain Element         ${ALERT_CONFIG_INACTIVE_CARD}
    Page Should Contain Element         ${ALERT_CONFIG_DELETED_CARD}
    Page Should Contain Element         ${ALERT_CONFIG_ACTIVE_COUNT}
    ${active_count}=    Get Text        ${ALERT_CONFIG_ACTIVE_COUNT}
    Log To Console    \n[INFO] Active Alert Configurations count: ${active_count}

Verify Alert Rules / Configurations Grid Loaded
    [Documentation]    Verifies that MasterAlert Kendo grid table is visible with headers and records.
    Wait Until Page Contains Element    ${ALERT_CONFIG_GRID}            timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${ALERT_CONFIG_GRID_TABLE}      timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${ALERT_CONFIG_GRID_HEADER}
    Page Should Contain Element         ${ALERT_CONFIG_CATEGORY_FILTER_BTN}
    Page Should Contain Element         ${ALERT_CONFIG_PRIORITY_FILTER_BTN}
    Page Should Contain Element         ${ALERT_CONFIG_PAGER}
    ${row_count}=    Get Element Count    ${ALERT_CONFIG_GRID_ROWS}
    Should Be True    ${row_count} > 0    msg=Expected at least 1 alert configuration rule row, found ${row_count}
    Log To Console    \n[INFO] Alert Configurations grid loaded with ${row_count} visible rows.

Search Or Filter Alert Configurations
    [Arguments]    ${filter_by}=Status    ${value}=Active
    [Documentation]    Filters Alert Configuration by Status widget card (Active, Inactive, Deleted) or column criteria.
    IF    '${filter_by}' == 'Status'
        IF    '${value}' == 'Active'
            Click Element    ${ALERT_CONFIG_ACTIVE_CARD}
        ELSE IF    '${value}' == 'Inactive'
            Click Element    ${ALERT_CONFIG_INACTIVE_CARD}
        ELSE IF    '${value}' == 'Deleted'
            Click Element    ${ALERT_CONFIG_DELETED_CARD}
        END
        Sleep    1s
        Wait Until Page Contains Element    ${ALERT_CONFIG_GRID_TABLE}    timeout=${DEFAULT_TIMEOUT}
    ELSE IF    '${filter_by}' == 'Category'
        Execute Javascript    window.jQuery(document.getElementById('MasterAlert')).data('kendoGrid').dataSource.filter({ field: 'Category', operator: 'contains', value: '${value}' });
        Sleep    1s
        Wait Until Page Contains Element    ${ALERT_CONFIG_GRID_TABLE}    timeout=${DEFAULT_TIMEOUT}
    END

Navigate To Create Alert Configuration Form
    [Documentation]    Clicks the Create button to navigate to CreateAlert page.
    Wait Until Page Contains Element    ${ALERT_CONFIG_CREATE_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    Go To                               ${CREATE_ALERT_URL}
    Wait Until Page Contains Element    ${ALERT_CATEGORY_DROPDOWN}       timeout=${DEFAULT_TIMEOUT}

Verify Create Alert Configuration Form Elements
    [Documentation]    Verifies all elements on the Create Alert configuration form.
    Wait Until Page Contains Element    ${ALERT_CATEGORY_DROPDOWN}       timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${ALERT_SCOPE_CPO_RADIO}
    Page Should Contain Element         ${ALERT_SCOPE_STATION_RADIO}
    Page Should Contain Element         ${ALERT_SCOPE_MODEL_RADIO}
    Page Should Contain Element         ${ALERT_SCOPE_CHARGER_RADIO}
    Page Should Contain Element         ${ALERT_CPO_DROPDOWN}
    Page Should Contain Element         ${ALERT_INTERNAL_USER_CHECK}
    Page Should Contain Element         ${ALERT_EXTERNAL_USER_CHECK}
    Page Should Contain Element         ${ALERT_MANUAL_USER_CHECK}
    Page Should Contain Element         ${ALERT_REPETITION_NO_EXPIRY}
    Page Should Contain Element         ${ALERT_REPETITION_EXPIRY}
    Page Should Contain Element         ${ALERT_TYPE_INFORMATIVE}
    Page Should Contain Element         ${ALERT_TYPE_ACTIONABLE}
    Page Should Contain Element         ${ALERT_PRIORITY_DROPDOWN}
    Page Should Contain Element         ${ALERT_SUBMIT_BUTTON}
    Page Should Contain Element         ${ALERT_CANCEL_BUTTON}
    Log To Console    \n[INFO] All Create Alert Form elements verified successfully.

# ========================================================
# My Alerts (Sent Alerts) Verification & Actions
# ========================================================
Verify My Alerts Page Loaded
    [Documentation]    Verifies that the My Alerts monitoring feed, cards, and grid are displayed.
    Wait Until Page Contains Element    ${MY_ALERTS_GRID}               timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${MY_ALERTS_HEADER_TITLE}
    Page Should Contain Element         ${MY_ALERTS_ACTIVE_CARD}
    Page Should Contain Element         ${MY_ALERTS_RESOLVED_CARD}
    Page Should Contain Element         ${MY_ALERTS_CLOSED_CARD}
    Page Should Contain Element         ${MY_ALERTS_ACTIVE_COUNT}
    ${active_alerts}=    Get Text       ${MY_ALERTS_ACTIVE_COUNT}
    Log To Console    \n[INFO] Active My Alerts feed count: ${active_alerts}

Verify Alerts List Grid
    [Arguments]    ${grid_id}=SentAlert    ${min_rows}=1
    [Documentation]    Verifies that specified Kendo grid is populated with at least min_rows.
    Wait Until Page Contains Element    id:${grid_id}                   timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    xpath://div[@id='${grid_id}']//table[@class='k-selectable']    timeout=${DEFAULT_TIMEOUT}
    ${row_count}=    Get Element Count  xpath://div[@id='${grid_id}']//table[@class='k-selectable']//tbody/tr
    Should Be True    ${row_count} >= ${min_rows}    msg=Expected at least ${min_rows} rows in grid ${grid_id}, found ${row_count}
    Log To Console    \n[INFO] Grid '${grid_id}' contains ${row_count} rows.

Filter My Alerts By Date Or Severity
    [Arguments]    ${filter_type}=Severity    ${filter_value}=High
    [Documentation]    Applies Kendo column filter on Severity/Priority or Date/CreatedOn, or by status card.
    IF    '${filter_type}' == 'Severity' or '${filter_type}' == 'Priority'
        # The grid column is bound to 'PriorityType' (a 'Priority' filter is silently ignored)
        Execute Javascript    window.jQuery(document.getElementById('SentAlert')).data('kendoGrid').dataSource.filter({ field: 'PriorityType', operator: 'contains', value: '${filter_value}' });
        Sleep    1.5s
        Wait Until Page Contains Element    ${MY_ALERTS_GRID_TABLE}             timeout=${DEFAULT_TIMEOUT}
    ELSE IF    '${filter_type}' == 'Date' or '${filter_type}' == 'CreatedOn'
        Execute Javascript    window.jQuery(document.getElementById('SentAlert')).data('kendoGrid').dataSource.filter({ field: 'CreatedOn', operator: 'contains', value: '${filter_value}' });
        Sleep    1.5s
        Wait Until Page Contains Element    ${MY_ALERTS_GRID_TABLE}             timeout=${DEFAULT_TIMEOUT}
    ELSE IF    '${filter_type}' == 'Status'
        IF    '${filter_value}' == 'Active'
            Execute Javascript    window.LoadGridByFilter(1);
        ELSE IF    '${filter_value}' == 'Resolved'
            Execute Javascript    window.LoadGridByFilter(6);
        ELSE IF    '${filter_value}' == 'Closed'
            Execute Javascript    window.LoadGridByFilter(8);
        END
        Sleep    1.5s
        Wait Until Page Contains Element    ${MY_ALERTS_GRID_TABLE}             timeout=${DEFAULT_TIMEOUT}
    END

Verify My Alerts Filtered By Priority
    [Arguments]    ${expected_value}
    [Documentation]    Asserts the SentAlert grid data (not just the row count) only contains rows whose Priority matches.
    ${result}=    Execute Javascript
    ...    var v = window.jQuery(document.getElementById('SentAlert')).data('kendoGrid').dataSource.view();
    ...    var bad = 0; for (var i = 0; i < v.length; i++) { if (String(v[i].PriorityType).indexOf(arguments[0]) < 0) { bad++; } }
    ...    return [v.length, bad];
    ...    ARGUMENTS    ${expected_value}
    Should Be True    ${result}[0] > 0    msg=Priority filter '${expected_value}' returned no alerts
    Should Be True    ${result}[1] == 0    msg=${result}[1] of ${result}[0] alerts do not have Priority '${expected_value}'

Clear My Alerts Column Filter
    [Arguments]    ${column_name}=Priority
    [Documentation]    Clears Kendo column filters on SentAlert grid.
    Execute Javascript    window.jQuery(document.getElementById('SentAlert')).data('kendoGrid').dataSource.filter({});
    Sleep    1.5s
    Wait Until Page Contains Element    ${MY_ALERTS_GRID_TABLE}       timeout=${DEFAULT_TIMEOUT}
