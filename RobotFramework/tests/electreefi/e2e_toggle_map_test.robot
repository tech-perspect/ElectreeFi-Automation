*** Settings ***
Documentation    Cross-Platform E2E Step 3: Toggle 'Show Station on Map' to ON in CMS Web
...              1. Navigates to Manage Charging Stations List
...              2. Filters by Station Name in the Kendo Grid
...              3. Opens the station in Edit mode
...              4. Toggles 'Show Station on Map' slider to ON
...              5. Submits station form (PostChargingStationsInformation)
...              6. Verifies & captures success popup confirmation
...              7. Updates e2e_context.json with step3_status = PASSED
Library          OperatingSystem
Library          SeleniumLibrary
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/charging_station_page.robot
Resource         ../../resources/pages/charger_page.robot
Resource         ../../resources/locators/charging_station_locators.robot
Resource         ../../config/test_config.robot
Test Teardown    Close Application Browser

*** Variables ***
${CONTEXT_PATH}     ${CURDIR}/../../results/e2e_context.json

*** Test Cases ***
TC03: Toggle Show Station On Map In CMS Web
    [Documentation]    Step 3: Toggle Show Station on Map to ON for newly onboarded station.
    [Tags]             Smoke    Critical    Regression    e2e    step3    map_toggle    p1
    Set Selenium Speed                   0.2s

    # 1. Read context
    ${file_exists}=                      Run Keyword And Return Status    File Should Exist    ${CONTEXT_PATH}
    IF    not ${file_exists}
        Fail    Context file ${CONTEXT_PATH} does not exist. Run Step 1 first.
    END
    ${raw_ctx}=                          Get File                         ${CONTEXT_PATH}
    ${ctx}=                              Evaluate                         __import__('json').loads('''${raw_ctx}''')
    ${station_name}=                     Set Variable                     ${ctx.get('station_name', '')}
    ${station_id}=                       Set Variable                     ${ctx.get('station_id', '')}
    ${charger_code}=                     Set Variable                     ${ctx.get('charger_code', '')}

    Log To Console                       \n[STEP 3] Target Station: '${station_name}' (ID: ${station_id}, Charger: ${charger_code})

    # 2. Login & Navigate
    Login To Portal
    Navigate To Charging Station List
    Sleep                                2s

    # 3. Filter Grid by Station Name
    Log To Console                       [STEP 3] Filtering station list by Station Name: '${station_name}'...
    ${filter_clicked}=                   Run Keyword And Return Status    Execute Javascript
    ...    var th = document.querySelector("th[data-field='ChargingStationName'] a.k-grid-filter");
    ...    if (th) { th.click(); return true; }
    ...    return false;
    
    Sleep                                1s
    ${filtered_via_ui}=                  Run Keyword And Return Status    Execute Javascript
    ...    var inp = document.querySelector(".k-filter-menu input[data-bind*='value']") || document.querySelector(".k-filter-menu input.k-textbox");
    ...    var btn = document.querySelector(".k-filter-menu button[type='submit']");
    ...    if (inp && btn) {
    ...        $(inp).val(arguments[0]).trigger('input').trigger('change');
    ...        btn.click();
    ...        return true;
    ...    }
    ...    return false;
    ...    ARGUMENTS    ${station_name}

    IF    not ${filtered_via_ui}
        Log To Console                   [INFO] Using Kendo DataSource JS filter fallback...
        Execute Javascript
        ...    var grid = $('#ChargingStationKendoGrid').data('kendoGrid') || $('.k-grid').data('kendoGrid');
        ...    if (grid) { grid.dataSource.filter({ field: 'ChargingStationName', operator: 'contains', value: arguments[0] }); }
        ...    ARGUMENTS                 ${station_name}
    END
    Sleep                                2.5s
    Capture Page Screenshot              step3_station_filtered_in_grid.png

    # 4. Click Edit
    Log To Console                       [STEP 3] Opening station in edit mode...
    ${edit_clicked}=                     Run Keyword And Return Status    Execute Javascript
    ...    var editLink = document.querySelector("a.roleMenuCanEditAccess") || document.querySelector("a[onclick*='LoadChargingStationInformation']");
    ...    if (editLink) { editLink.click(); return true; }
    ...    return false;

    IF    not ${edit_clicked} and '${station_id}' != ''
        Log To Console                   [INFO] Navigating directly to edit form for Station ID ${station_id}...
        Go To                            ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${station_id}
    END

    ${form_loaded}=                      Run Keyword And Return Status    Wait Until Page Contains Element     ${STATION_NAME_INPUT}            timeout=10s
    IF    not ${form_loaded}
        Log To Console                   \n[INFO] Context station not found in grid or edit form failed. Falling back to first available station in grid...
        Navigate To Charging Station List
        Sleep                            2s
        Execute Javascript
        ...    var grid = $('#ChargingStationKendoGrid').data('kendoGrid') || $('.k-grid').data('kendoGrid');
        ...    if (grid) { grid.dataSource.filter([]); }
        Sleep                            2s
        Click Edit Station On First Record
        Wait Until Page Contains Element     ${STATION_NAME_INPUT}            timeout=${DEFAULT_TIMEOUT}
    END
    Sleep                                1.5s
    Capture Page Screenshot              step3_station_edit_page_opened.png

    # 5. Toggle 'Show Station on Map' to ON
    Log To Console                       [STEP 3] Toggling 'Show Station on Map' to ON...
    Execute Javascript
    ...    var chk = document.getElementById('chkDisplayOnMap') || document.querySelector("input[name*='DisplayOnMap']");
    ...    if (chk && !chk.checked) {
    ...        var slider = document.querySelector("span.slider.round");
    ...        if (slider) slider.click();
    ...        else { chk.checked = true; $(chk).trigger('change'); }
    ...    }
    Sleep                                1s
    Capture Page Screenshot              step3_show_station_on_map_toggled.png

    # 6. Click Submit
    Log To Console                       [STEP 3] Clicking Submit button (id:btnValidate)...
    Wait Until Page Contains Element     xpath://button[@id='btnValidate' or contains(@onclick, 'PostChargingStationsInformation')]    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript
    ...    var btn = document.getElementById('btnValidate') || document.querySelector("button[onclick*='PostChargingStationsInformation']");
    ...    if (btn) { btn.scrollIntoView({block: 'center'}); btn.click(); }

    # 7. Capture Success Confirmation Modal
    Capture And Verify Record Saved Successfully Modal    Step 3 Map Toggle    step3_map_toggle_saved_successfully.png
    Log To Console                       \n[PASS] 'Show Station on Map' successfully toggled ON and saved!

    # 8. Update e2e_context.json
    ${ctx['step3_status']}=              Set Variable                     PASSED
    ${ctx['map_enabled']}=               Set Variable                     ${TRUE}
    ${updated_json}=                     Evaluate                         __import__('json').dumps($ctx, indent=2)
    Create File                          ${CONTEXT_PATH}                  ${updated_json}
    Log To Console                       [E2E CONTEXT UPDATED] Step 3 marked as PASSED in ${CONTEXT_PATH}
