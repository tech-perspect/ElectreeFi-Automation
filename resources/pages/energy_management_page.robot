*** Settings ***
Documentation    Page Object keywords for Module 1: Energy Management (Charger Load & Energy Consumption).
Library          SeleniumLibrary
Resource         ../../config/test_config.robot
Resource         ../locators/energy_management_locators.robot
Resource         ../common_keywords.robot

*** Keywords ***
# Navigation Keywords
Navigate To Charger Load Page
    [Arguments]    ${via_sidebar}=${False}
    [Documentation]    Navigates to Charger Load page either via sidebar accordion or direct route URL.
    IF    ${via_sidebar}
        Navigate To Charger Load Page Via Sidebar
    ELSE
        Navigate To Charger Load Page Via Direct Route
    END
    Verify Charger Load Page Loaded

Navigate To Charger Load Page Via Sidebar
    [Documentation]    Navigates to Charger Load page by expanding Energy Management accordion in sidebar.
    Navigate Via Sidebar Menu    SuperParent_402    Parent_403
    Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}

Navigate To Charger Load Page Via Direct Route
    [Documentation]    Navigates to Charger Load page via direct route URL.
    Navigate To Direct Route    ${CHARGER_LOAD_ROUTE}
    Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}

Verify Charger Load Page Loaded
    [Documentation]    Validates that the Charger Load page and its primary controls are loaded.
    Location Should Contain             ChargerLoad/Report
    Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}             timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${EM_STATION_DROPDOWN}         timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${EM_DATERANGE_BUTTON}         timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${CHARGER_LOAD_IDLE_LOSS_TAB}  timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${EM_MAIN_CHART_CONTAINER}     timeout=${DEFAULT_TIMEOUT}
    Element Should Be Visible           ${EM_CPO_DROPDOWN}
    Element Should Be Visible           ${EM_DATERANGE_BUTTON}

Filter Charger Load Report
    [Arguments]    ${cpo}=${EMPTY}    ${date_range}=${EMPTY}    ${station}=${EMPTY}
    [Documentation]    Filters the Charger Load report by CPO, date range preset, or station.
    IF    '${cpo}' != ''
        Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
        Select From List By Label           ${EM_CPO_DROPDOWN}    ${cpo}
        Sleep    2s
    END
    IF    '${date_range}' != ''
        Select Date Range Preset            ${date_range}
        Sleep    2s
    END
    IF    '${station}' != ''
        Wait Until Page Contains Element    ${EM_STATION_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
        Select From List By Label           ${EM_STATION_DROPDOWN}    ${station}
        Sleep    2s
    END

Navigate To Energy Consumption Page
    [Arguments]    ${via_sidebar}=${False}
    [Documentation]    Navigates to Energy Consumption page either via sidebar accordion or direct route URL.
    IF    ${via_sidebar}
        Navigate To Energy Consumption Page Via Sidebar
    ELSE
        Navigate To Energy Consumption Page Via Direct Route
    END
    Verify Energy Consumption Page Loaded

Navigate To Energy Consumption Page Via Sidebar
    [Documentation]    Navigates to Energy Consumption page by expanding Energy Management accordion in sidebar.
    Navigate Via Sidebar Menu    SuperParent_402    Parent_404
    Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}

Navigate To Energy Consumption Page Via Direct Route
    [Documentation]    Navigates to Energy Consumption page via direct route URL.
    Navigate To Direct Route    ${ENERGY_CONSUMPTION_ROUTE}
    Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}

Verify Energy Consumption Page Loaded
    [Documentation]    Validates that the Energy Consumption page and its primary controls are loaded.
    Location Should Contain             MeterLoad/Report
    Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}             timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${EM_STATION_DROPDOWN}         timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${EM_DATERANGE_BUTTON}         timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${METER_LOAD_ENERGY_LOSS_TAB}  timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${EM_MAIN_CHART_CONTAINER}     timeout=${DEFAULT_TIMEOUT}
    Element Should Be Visible           ${EM_CPO_DROPDOWN}
    Element Should Be Visible           ${EM_DATERANGE_BUTTON}

Filter Energy Consumption Report
    [Arguments]    ${cpo}=${EMPTY}    ${date_range}=${EMPTY}    ${station}=${EMPTY}
    [Documentation]    Filters the Energy Consumption report by CPO, date range preset, or station.
    IF    '${cpo}' != ''
        Wait Until Page Contains Element    ${EM_CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
        Select From List By Label           ${EM_CPO_DROPDOWN}    ${cpo}
        Sleep    2s
    END
    IF    '${date_range}' != ''
        Select Date Range Preset            ${date_range}
        Sleep    2s
    END
    IF    '${station}' != ''
        Wait Until Page Contains Element    ${EM_STATION_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
        Select From List By Label           ${EM_STATION_DROPDOWN}    ${station}
        Sleep    2s
    END

# Date Picker Keywords
Open Date Range Picker
    [Documentation]    Clicks the Date Range button to open the dropdown calendar.
    Wait Until Page Contains Element    ${EM_DATERANGE_BUTTON}      timeout=${DEFAULT_TIMEOUT}
    Click Element                       ${EM_DATERANGE_BUTTON}
    Wait Until Page Contains Element    ${EM_DATERANGE_DROPDOWN}    timeout=5s

Close Date Range Picker Via Cancel
    [Documentation]    Clicks the Cancel button inside the open date range picker dropdown.
    Wait Until Page Contains Element    ${EM_DATERANGE_CANCEL_BUTTON}    timeout=5s
    Click Element                       ${EM_DATERANGE_CANCEL_BUTTON}
    Sleep    0.5s

Select Date Range Preset
    [Arguments]    ${range_label}
    [Documentation]    Opens the date picker and selects a predefined range (e.g. Today, Last 7 Days, Last 30 Days).
    Open Date Range Picker
    ${preset_locator}=    Set Variable    xpath://div[contains(@class,'daterangepicker')]//li[@data-range-key='${range_label}']
    Wait Until Page Contains Element    ${preset_locator}    timeout=5s
    Click Element                       ${preset_locator}
    Sleep    1s

Get Current Date Range Displayed
    [Documentation]    Returns the active text string displayed on the date range button.
    Wait Until Page Contains Element    ${EM_DATERANGE_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    ${text}=    Get Text                ${EM_DATERANGE_BUTTON_TEXT}
    RETURN    ${text}

# View Switching Keywords (Chart vs Grid)
Switch View To Grid Mode
    [Documentation]    Opens the view dropdown and selects Grid View.
    Wait Until Page Contains Element    ${EM_VIEW_DROPDOWN_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    Click Element                       ${EM_VIEW_DROPDOWN_BUTTON}
    Wait Until Page Contains Element    ${EM_VIEW_GRID_OPTION}        timeout=5s
    Click Element                       ${EM_VIEW_GRID_OPTION}
    Wait Until Page Contains Element    ${EM_ENERGY_LOSS_CONTAINER}   timeout=${DEFAULT_TIMEOUT}
    Sleep    2s

Switch View To Chart Mode
    [Documentation]    Opens the view dropdown and selects Chart View.
    Wait Until Page Contains Element    ${EM_VIEW_DROPDOWN_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    Click Element                       ${EM_VIEW_DROPDOWN_BUTTON}
    Wait Until Page Contains Element    ${EM_VIEW_CHART_OPTION}       timeout=5s
    Click Element                       ${EM_VIEW_CHART_OPTION}
    Wait Until Page Contains Element    ${EM_ENERGY_LOSS_CONTAINER}   timeout=${DEFAULT_TIMEOUT}
    Sleep    2s

# Export Keywords
Export Report
    [Documentation]    Verifies an export option exists: the chart export menu opens and lists options,
    ...                or (when the current view has no chart) the My Downloads link is present.
    ${has_export}=    Run Keyword And Return Status    Page Should Contain Element    ${EM_HIGHCHARTS_EXPORT_GROUP}
    IF    ${has_export}
        # The export icon is an SVG group that WebDriver can't click directly, so fire the click in the page
        Execute Javascript
        ...    var b = document.querySelector('.highcharts-exporting-group .highcharts-contextbutton, .highcharts-exporting-group .highcharts-button');
        ...    if (!b) { throw new Error('Highcharts export button not found'); }
        ...    b.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true, view: window}));
        # Menu items are div.highcharts-menu-item (Highcharts 10) or li.highcharts-menu-item (11+)
        Wait Until Element Is Visible    xpath://div[contains(@class,'highcharts-contextmenu')]//*[contains(@class,'highcharts-menu-item')]    timeout=5s
        ${options}=    Execute Javascript
        ...    return Array.from(document.querySelectorAll('.highcharts-contextmenu .highcharts-menu-item')).map(function (item) { return item.innerText.trim(); }).filter(Boolean).join(' | ');
        Log To Console    \n[INFO] Export menu options: ${options}
        Should Match Regexp    ${options}    (?i)download|png|jpeg|pdf|svg|csv|xls    msg=Export menu has no download option: ${options}
        # Close the menu without triggering print/download dialogs
        Execute Javascript    document.querySelectorAll('.highcharts-contextmenu').forEach(function (m) { m.style.display = 'none'; });
    ELSE
        Page Should Contain Element    ${EM_MY_DOWNLOADS_LINK}    message=No export option found: neither the chart export menu nor the My Downloads link is present
    END


# Sidebar Accordion Specific Keywords
Expand Energy Management Menu
    [Documentation]    Clicks the SuperParent_402 accordion if not already expanded.
    Wait Until Page Contains Element    ${SIDEBAR_ENERGY_MANAGEMENT_MENU}    timeout=${DEFAULT_TIMEOUT}
    ${is_expanded}=    Get Element Attribute    ${SIDEBAR_ENERGY_MANAGEMENT_MENU}    aria-expanded
    IF    '${is_expanded}' != 'true'
        Execute Javascript    var p = document.getElementById('SuperParent_402'); if(p) { p.scrollIntoView({block: 'center'}); p.click(); }
        Sleep    1s
    END
    Wait Until Page Contains Element    ${SIDEBAR_CHARGER_LOAD_ITEM}          timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${SIDEBAR_ENERGY_CONSUMPTION_ITEM}    timeout=${DEFAULT_TIMEOUT}

Collapse Energy Management Menu
    [Documentation]    Collapses the Energy Management sidebar accordion if expanded.
    Wait Until Page Contains Element    ${SIDEBAR_ENERGY_MANAGEMENT_MENU}    timeout=${DEFAULT_TIMEOUT}
    ${is_expanded}=    Get Element Attribute    ${SIDEBAR_ENERGY_MANAGEMENT_MENU}    aria-expanded
    IF    '${is_expanded}' == 'true'
        Execute Javascript    var p = document.getElementById('SuperParent_402'); if(p) { p.scrollIntoView({block: 'center'}); p.click(); }
        Sleep    1s
    END
