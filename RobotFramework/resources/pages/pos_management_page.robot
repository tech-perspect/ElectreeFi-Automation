*** Settings ***
Documentation    Page Object keywords for ElectreeFi POS Management (Device Inventory and Device Models).
Library          SeleniumLibrary
Resource         ../../config/test_config.robot
Resource         ../locators/pos_management_locators.robot
Resource         ../common_keywords.robot

*** Keywords ***
Navigate To POS Device Inventory Page
    [Arguments]    ${via_sidebar}=${False}
    [Documentation]    Navigates to POS Device Inventory page via sidebar accordion or direct URL.
    IF    ${via_sidebar}
        Navigate Via POS Sidebar Submenu    Parent_421
    ELSE
        Navigate To Direct Route    ${POS_DEVICE_INVENTORY_ROUTE}
    END
    Verify POS Device Inventory Page Loaded

Navigate Via POS Sidebar Submenu
    [Arguments]    ${child_id}
    [Documentation]    Expands the POS Management sidebar accordion if collapsed and clicks the child sub-menu.
    Wait Until Page Contains Element    ${POS_SIDEBAR_SUPER_PARENT}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var p = document.getElementById('SuperParent_420'); var sm = document.getElementById('analyticsSubmenu_420'); if(p && sm && !sm.classList.contains('show')) { p.scrollIntoView({block: 'center'}); p.click(); }
    Sleep    0.5s
    Wait Until Page Contains Element    id:${child_id}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var c = document.getElementById('${child_id}'); if(c) { c.scrollIntoView({block: 'center'}); c.click(); }
    Sleep    1.5s

Navigate To POS Device Inventory Page Via Sidebar
    [Documentation]    Explicitly navigates to POS Device Inventory via the sidebar accordion.
    Navigate To POS Device Inventory Page    via_sidebar=${True}

Navigate To POS Device Inventory Page Via URL
    [Documentation]    Explicitly navigates to POS Device Inventory via direct URL.
    Navigate To POS Device Inventory Page    via_sidebar=${False}

Verify POS Device Inventory Page Loaded
    [Documentation]    Verifies that the POS Device Inventory page and its Kendo data grid are loaded.
    Wait Until Page Contains Element    ${POS_INVENTORY_GRID}      timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${POS_INVENTORY_TABLE}     timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${POS_INVENTORY_HEADER}    timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${POS_INVENTORY_HEADER_SERIAL}
    Page Should Contain Element         ${POS_INVENTORY_HEADER_MODEL}
    Page Should Contain Element         ${POS_INVENTORY_ADD_DEVICE_BUTTON}

Verify POS Device Inventory Grid Has Records
    [Documentation]    Verifies that POS Device Inventory data grid contains at least one row.
    Wait Until Page Contains Element    ${POS_INVENTORY_FIRST_ROW}    timeout=${DEFAULT_TIMEOUT}
    ${row_count}=    Get Element Count    ${POS_INVENTORY_ROWS}
    Should Be True    ${row_count} > 0    Device Inventory table should contain records

Search POS Device In Inventory
    [Arguments]    ${search_term}
    [Documentation]    Filters the Device Inventory data grid by Serial Number using the Kendo column filter.
    Wait Until Page Contains Element    ${POS_INVENTORY_SERIAL_FILTER_ICON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var icon = document.evaluate("//div[@id='PosDeviceGrid']//th[contains(., 'Device Serial Number')]//a[contains(@class, 'k-grid-filter')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; if(icon) { icon.scrollIntoView({block: 'center'}); icon.click(); }
    ${popup_shown}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${KENDO_FILTER_INPUT}    timeout=5s
    IF    ${popup_shown}
        Clear Element Text                  ${KENDO_FILTER_INPUT}
        Input Text                          ${KENDO_FILTER_INPUT}    ${search_term}
        Click Element                       ${KENDO_FILTER_SUBMIT_BUTTON}
    ELSE
        Execute Javascript    $("#PosDeviceGrid").data("kendoGrid").dataSource.filter({ field: "DeviceSerialNumber", operator: "contains", value: "${search_term}" });
    END
    Sleep                               2s
    Wait Until Page Contains Element    ${POS_INVENTORY_GRID}    timeout=${DEFAULT_TIMEOUT}

Clear POS Device Inventory Filter
    [Documentation]    Clears the active filter on the Device Serial Number column.
    Wait Until Page Contains Element    ${POS_INVENTORY_SERIAL_FILTER_ICON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var icon = document.evaluate("//div[@id='PosDeviceGrid']//th[contains(., 'Device Serial Number')]//a[contains(@class, 'k-grid-filter')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; if(icon) { icon.scrollIntoView({block: 'center'}); icon.click(); }
    ${popup_shown}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${KENDO_FILTER_CLEAR_BUTTON}    timeout=5s
    IF    ${popup_shown}
        Click Element    ${KENDO_FILTER_CLEAR_BUTTON}
    ELSE
        Execute Javascript    $("#PosDeviceGrid").data("kendoGrid").dataSource.filter({});
    END
    Sleep                               2s

Open Add POS Device Modal
    [Documentation]    Clicks the 'Add New Device' button to open the device registration modal dialog.
    Wait Until Page Contains Element    ${POS_INVENTORY_ADD_DEVICE_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    if(typeof addNewDevice === 'function') { addNewDevice(); } else { document.querySelector("a[onclick*='addNewDevice']").click(); }
    Wait Until Page Contains Element    ${ADD_DEVICE_MODAL}                   timeout=${DEFAULT_TIMEOUT}

Verify Add Device Form Or Modal Loaded
    [Documentation]    Verifies that the Add Device modal dialog and all required input fields are visible and interactable.
    Wait Until Page Contains Element    ${ADD_DEVICE_MODAL}                   timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible       ${ADD_DEVICE_MODAL}                   timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${ADD_DEVICE_MODEL_SELECT}
    Page Should Contain Element         ${ADD_DEVICE_SERIAL_INPUT}
    Page Should Contain Element         ${ADD_DEVICE_PURCHASE_DATE_INPUT}
    Page Should Contain Element         ${ADD_DEVICE_EXPIRY_DATE_INPUT}
    Page Should Contain Element         ${ADD_DEVICE_SUBMIT_BUTTON}

Close Add POS Device Modal
    [Documentation]    Dismisses the Add Device modal dialog.
    Wait Until Page Contains Element    ${ADD_DEVICE_CLOSE_BUTTON}            timeout=5s
    Execute Javascript    if(typeof $ !== 'undefined') { $('#addNewDeviceModalPopup').modal('hide'); } else { document.getElementById('modalclose').click(); }
    Sleep    0.5s

Navigate To POS Device Models Page
    [Arguments]    ${via_sidebar}=${False}
    [Documentation]    Navigates to POS Device Models page via sidebar accordion or direct URL.
    IF    ${via_sidebar}
        Navigate Via POS Sidebar Submenu    Parent_434
    ELSE
        Navigate To Direct Route    ${POS_DEVICE_MODELS_ROUTE}
    END
    Verify POS Device Models Page Loaded

Navigate To POS Device Models Page Via Sidebar
    [Documentation]    Explicitly navigates to POS Device Models via the sidebar accordion.
    Navigate To POS Device Models Page    via_sidebar=${True}

Navigate To POS Device Models Page Via URL
    [Documentation]    Explicitly navigates to POS Device Models via direct URL.
    Navigate To POS Device Models Page    via_sidebar=${False}

Verify POS Device Models Page Loaded
    [Documentation]    Verifies that the POS Device Models page and its data grid are loaded properly.
    Wait Until Page Contains Element    ${POS_MODELS_GRID}         timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${POS_MODELS_TABLE}        timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${POS_MODELS_HEADER}       timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${POS_MODELS_HEADER_ID}
    Page Should Contain Element         ${POS_MODELS_HEADER_NAME}
    Page Should Contain Element         ${POS_MODELS_HEADER_STATUS}
    Page Should Contain Element         ${POS_MODELS_HEADER_ACTION}

Verify POS Device Models Grid Has Records
    [Documentation]    Verifies that the Device Models catalog table has at least one model listed.
    Wait Until Page Contains Element    ${POS_MODELS_FIRST_ROW}    timeout=${DEFAULT_TIMEOUT}
    ${row_count}=    Get Element Count    ${POS_MODELS_ROWS}
    Should Be True    ${row_count} > 0    Device Models table should contain records

Search Or Filter Device Models
    [Arguments]    ${model_name}
    [Documentation]    Filters the Device Models data grid by Model Name using the Kendo column filter.
    Wait Until Page Contains Element    ${POS_MODELS_FILTER_NAME_ICON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var icon = document.evaluate("//div[@id='PosDeviceModelGrid']//th[contains(., 'Device Model Name')]//a[contains(@class, 'k-grid-filter')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; if(icon) { icon.scrollIntoView({block: 'center'}); icon.click(); }
    ${popup_shown}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${KENDO_FILTER_INPUT}    timeout=5s
    IF    ${popup_shown}
        Clear Element Text                  ${KENDO_FILTER_INPUT}
        Input Text                          ${KENDO_FILTER_INPUT}             ${model_name}
        Click Element                       ${KENDO_FILTER_SUBMIT_BUTTON}
    ELSE
        Execute Javascript    $("#PosDeviceModelGrid").data("kendoGrid").dataSource.filter({ field: "DeviceModelName", operator: "contains", value: "${model_name}" });
    END
    Sleep                               2s
    Wait Until Page Contains Element    ${POS_MODELS_GRID}                timeout=${DEFAULT_TIMEOUT}

Clear Device Models Filter
    [Documentation]    Clears the active filter on the Device Model Name column.
    Wait Until Page Contains Element    ${POS_MODELS_FILTER_NAME_ICON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var icon = document.evaluate("//div[@id='PosDeviceModelGrid']//th[contains(., 'Device Model Name')]//a[contains(@class, 'k-grid-filter')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue; if(icon) { icon.scrollIntoView({block: 'center'}); icon.click(); }
    ${popup_shown}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${KENDO_FILTER_CLEAR_BUTTON}    timeout=5s
    IF    ${popup_shown}
        Click Element    ${KENDO_FILTER_CLEAR_BUTTON}
    ELSE
        Execute Javascript    $("#PosDeviceModelGrid").data("kendoGrid").dataSource.filter({});
    END
    Sleep                               2s

Verify POS Device Models Action Buttons Visible
    [Documentation]    Verifies that Action column contains Edit and View action buttons/links for catalog models.
    Wait Until Page Contains Element    ${POS_MODELS_FIRST_ROW}     timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${POS_MODELS_EDIT_BUTTON}
    Page Should Contain Element         ${POS_MODELS_VIEW_BUTTON}

Verify POS Sidebar Submenu Expanded
    [Documentation]    Verifies that the POS Management submenu accordion (Parent 420) is expanded and shows both submodules.
    Wait Until Page Contains Element    ${POS_SIDEBAR_SUPER_PARENT}         timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var sm = document.getElementById('analyticsSubmenu_420'); var p = document.getElementById('SuperParent_420'); if(p && sm && !sm.classList.contains('show')) { p.scrollIntoView({block: 'center'}); p.click(); }
    Sleep    0.5s
    Wait Until Page Contains Element    ${POS_SIDEBAR_DEVICE_INVENTORY}     timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${POS_SIDEBAR_DEVICE_MODELS}        timeout=${DEFAULT_TIMEOUT}
    Element Should Be Visible           ${POS_SIDEBAR_DEVICE_INVENTORY}
    Element Should Be Visible           ${POS_SIDEBAR_DEVICE_MODELS}
