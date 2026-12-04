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

    Should Not Be Empty                  ${station_id}    msg=Context file has no station_id. Run the e2e onboarding test (Step 1) first.

    # 2. Login and open the context station directly by its id. Never fall back to another station:
    #    this test edits and saves the station, so it must only ever touch the one the onboarding test created.
    Login To Portal
    Go To                                ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${station_id}
    Wait Until Page Contains Element     ${STATION_NAME_INPUT}            timeout=${DEFAULT_TIMEOUT}
    ${shown_name}=                       Get Value                        ${STATION_NAME_INPUT}
    Should Be Equal As Strings           ${shown_name.strip()}            ${station_name.strip()}
    ...    msg=Station ${station_id} shows name '${shown_name}', expected '${station_name}'. Not editing a station this run did not create.
    Sleep                                1.5s
    Capture Page Screenshot              step3_station_edit_page_opened.png

    # 3. Toggle 'Show Station on Map' to ON and check it really is ON before saving
    Log To Console                       [STEP 3] Toggling 'Show Station on Map' to ON for station ${station_id}...
    Execute Javascript
    ...    var chk = document.getElementById('chkDisplayOnMap') || document.querySelector("input[name*='DisplayOnMap']");
    ...    if (!chk) { throw new Error("'Show Station on Map' switch not found on the edit form"); }
    ...    if (!chk.checked) {
    ...        var slider = chk.parentElement ? chk.parentElement.querySelector("span.slider") : null;
    ...        if (slider) slider.click();
    ...        if (!chk.checked) { chk.checked = true; $(chk).trigger('change'); }
    ...    }
    ${map_on}=                           Execute Javascript
    ...    var chk = document.getElementById('chkDisplayOnMap') || document.querySelector("input[name*='DisplayOnMap']");
    ...    return !!(chk && chk.checked);
    Should Be True                       ${map_on}    msg='Show Station on Map' did not switch ON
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
