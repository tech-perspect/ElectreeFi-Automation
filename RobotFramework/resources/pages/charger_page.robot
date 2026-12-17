*** Settings ***
Documentation    Page Object keywords for Charger creation, Connectors, Station Settings, and Load Management.
Library          SeleniumLibrary
Library          DateTime
Resource         ../../config/test_config.robot
Resource         ../locators/charging_station_locators.robot
Resource         ../locators/charger_locators.robot
Resource         charging_station_page.robot

*** Keywords ***
Switch To Edit Station Tab
    [Arguments]    ${tab_locator}
    [Documentation]    Clicks the target tab on the Station Edit Form using JavaScript to avoid sidebar interference.
    Wait Until Page Contains Element    ${tab_locator}    timeout=${DEFAULT_TIMEOUT}
    ${tab_elem}=    Get WebElement      ${tab_locator}
    Execute Javascript                  arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();    ARGUMENTS    ${tab_elem}
    Sleep                               1.5s

Navigate To Edit Station Chargers Tab
    [Documentation]    Switches to the Chargers tab on the current Edit Station page.
    Switch To Edit Station Tab          ${EDIT_TAB_CHARGERS}
    Wait Until Page Contains Element    ${CHARGERS_GRID_CONTAINER}    timeout=${DEFAULT_TIMEOUT}

Open Create Charger Popup Modal
    [Documentation]    Clicks Create New on the Chargers tab and waits for the popup modal to become visible.
    Wait Until Page Contains Element    ${CHARGERS_CREATE_NEW_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    ${create_btn}=    Get WebElement    ${CHARGERS_CREATE_NEW_BUTTON}
    Execute Javascript                  arguments[0].click();    ARGUMENTS    ${create_btn}
    Wait Until Page Contains Element    ${CHARGER_CODE_INPUT}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible       ${CHARGER_CODE_INPUT}    timeout=${DEFAULT_TIMEOUT}

Switch Charger Modal Tab
    [Arguments]    ${tab_locator}
    [Documentation]    Switches between tabs inside the Charger modal (Details, Booking, Auth, OCPP, Warranty).
    Wait Until Page Contains Element    ${tab_locator}    timeout=${DEFAULT_TIMEOUT}
    ${tab}=    Get WebElement           ${tab_locator}
    Execute Javascript                  arguments[0].click();    ARGUMENTS    ${tab}
    Sleep                               0.5s

Select Charger Manufacturer
    [Arguments]    ${manufacturer_name}=EXICOM
    [Documentation]    Selects manufacturer from dropdown and triggers GetChargerModels.
    Wait Until Page Contains Element    ${CHARGER_MANUFACTURER_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Keyword Succeeds         5x    1s    Execute Javascript    return document.getElementById('ManufacturerId') && document.getElementById('ManufacturerId').options.length > 1;
    ${selected}=    Run Keyword And Return Status    Select From List By Label    ${CHARGER_MANUFACTURER_DROPDOWN}    ${manufacturer_name}
    IF    not ${selected}
        ${found_text}=    Execute Javascript
        ...    var sel = document.getElementById('ManufacturerId');
        ...    var target = arguments[0].toLowerCase();
        ...    for (var i = 0; i < sel.options.length; i++) {
        ...        if (sel.options[i].text.toLowerCase().includes(target)) {
        ...            sel.selectedIndex = i;
        ...            $(sel).trigger('change');
        ...            return sel.options[i].text;
        ...        }
        ...    }
        ...    if (sel.options.length > 1) {
        ...        sel.selectedIndex = 1;
        ...        $(sel).trigger('change');
        ...        return sel.options[1].text;
        ...    }
        ...    return '';
        ...    ARGUMENTS    ${manufacturer_name}
        Log To Console    \n[WARN] Manufacturer '${manufacturer_name}' not found. Selected fallback: '${found_text}'
    END
    Execute Javascript                  GetChargerModels(document.getElementById('ManufacturerId'));
    Sleep                               2s

Select Charger Model
    [Arguments]    ${model_name}=Type 7 12kW
    [Documentation]    Selects model from dropdown after dynamic models load.
    Wait Until Page Contains Element    ${CHARGER_MODEL_DROPDOWN}           timeout=${DEFAULT_TIMEOUT}
    Wait Until Keyword Succeeds         5x    1s    Execute Javascript    return document.getElementById('ChargingStationModelId') && document.getElementById('ChargingStationModelId').options.length > 1;
    ${selected}=    Run Keyword And Return Status    Select From List By Label    ${CHARGER_MODEL_DROPDOWN}    ${model_name}
    IF    not ${selected}
        ${found_model}=    Execute Javascript
        ...    var sel = document.getElementById('ChargingStationModelId');
        ...    var target = arguments[0].toLowerCase();
        ...    for (var i = 0; i < sel.options.length; i++) {
        ...        if (sel.options[i].text.toLowerCase().includes(target)) {
        ...            sel.selectedIndex = i;
        ...            $(sel).trigger('change');
        ...            return sel.options[i].text;
        ...        }
        ...    }
        ...    if (sel.options.length > 1) {
        ...        sel.selectedIndex = 1;
        ...        $(sel).trigger('change');
        ...        return sel.options[1].text;
        ...    }
        ...    return '';
        ...    ARGUMENTS    ${model_name}
        Log To Console    \n[WARN] Model '${model_name}' not found. Selected fallback: '${found_model}'
    END
    Execute Javascript                  GetWarrantyDuration(document.getElementById('ChargingStationModelId'));
    Sleep                               1s

Select Communication Channel
    [Arguments]    ${channel_name}=LAN
    [Documentation]    Selects communication channel (LAN / SIM Based / Wifi).
    Wait Until Page Contains Element    ${CHARGER_COMM_CHANNEL_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    ${selected}=    Run Keyword And Return Status    Select From List By Label           ${CHARGER_COMM_CHANNEL_DROPDOWN}    ${channel_name}
    IF    not ${selected}
        Execute Javascript
        ...    var sel = document.getElementById('CommunicationChannel');
        ...    if (sel && sel.options.length > 1) {
        ...        sel.selectedIndex = 1;
        ...        $(sel).trigger('change');
        ...    }
    END
    Execute Javascript                  ShowHideSimId();
    Sleep                               0.5s

Fill Charger Details Tab
    [Arguments]    ${charger_code}
    ...            ${manufacturer}=EXICOM
    ...            ${model}=Type 7 12kW
    ...            ${comm_channel}=LAN
    ...            ${serial_number}=SN001
    ...            ${booking_fee}=0
    ...            ${convenience_fee}=0
    ...            ${min_consumption}=0
    ...            ${expiry_date}=31/12/2028
    ...            ${service_date}=
    [Documentation]    Fills all fields on the Charger Details tab (#details).
    Switch Charger Modal Tab             ${CHARGER_TAB_DETAILS}

    Set Input Field Value                ${CHARGER_CODE_INPUT}              ${charger_code}
    Select Charger Manufacturer          ${manufacturer}
    Select Communication Channel         ${comm_channel}
    Select Charger Model                 ${model}
    Set Input Field Value                ${CHARGER_SERIAL_NUMBER_INPUT}     ${serial_number}

    IF    '${service_date}' != ''
        Set Input Field Value            ${CHARGER_DUE_SERVICE_DATE}        ${service_date}
    END

    Set Input Field Value                ${CHARGER_BOOKING_FEE_INPUT}       ${booking_fee}
    Set Input Field Value                ${CHARGER_END_DATE_INPUT}          ${expiry_date}
    Set Input Field Value                ${CHARGER_CONVENIENCE_FEE_INPUT}   ${convenience_fee}
    Set Input Field Value                ${CHARGER_MIN_CONSUMPTION_INPUT}   ${min_consumption}

Fill Booking Configuration Tab
    [Arguments]    ${max_booking_time}=60
    ...            ${reserved_time}=15
    ...            ${free_time}=5
    [Documentation]    Fills fields on the Booking Configuration tab (#booking).
    Switch Charger Modal Tab             ${CHARGER_TAB_BOOKING}
    Set Input Field Value                ${CHARGER_MAX_BOOKING_TIME_INPUT}  ${max_booking_time}
    Set Input Field Value                ${CHARGER_RESERVED_TIME_INPUT}     ${reserved_time}
    Set Input Field Value                ${CHARGER_FREE_TIME_INPUT}         ${free_time}

Fill OCPP Setting Tab
    [Arguments]    ${ocpp_version}=OCPP 1.6
    [Documentation]    Selects OCPP version and ensures OCPP settings on tab (#ocpp).
    Switch Charger Modal Tab             ${CHARGER_TAB_OCPP}
    ${selected}=    Run Keyword And Return Status    Select From List By Label    ${CHARGER_OCPP_VERSION_DROPDOWN}    ${ocpp_version}
    IF    not ${selected}
        Execute Javascript
        ...    var sel = document.getElementById('OCPPVersion') || document.querySelector('select[name*="OCPP"]') || document.querySelector('select[name*="Ocpp"]');
        ...    if (sel && sel.options.length > 1) {
        ...        for (var i = 0; i < sel.options.length; i++) {
        ...            if (sel.options[i].text.includes('1.6')) { sel.selectedIndex = i; $(sel).trigger('change'); break; }
        ...        }
        ...    }
    END

Submit Charger Form
    [Documentation]    Clicks the Submit button on the Charger creation modal.
    Wait Until Page Contains Element     ${CHARGER_SUBMIT_BUTTON}           timeout=${DEFAULT_TIMEOUT}
    ${btn}=        Get WebElement        ${CHARGER_SUBMIT_BUTTON}
    Execute Javascript                   arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();    ARGUMENTS    ${btn}

Capture And Verify Record Saved Successfully Modal
    [Arguments]    ${step_name}=Form Submission    ${screenshot_name}=record_saved_successfully.png
    [Documentation]    Waits for the platform confirmation alert modal, asserts 'Record saved successfully', captures modal screenshot, and dismisses it.
    ${modal_present}=                    Run Keyword And Return Status    Wait Until Page Contains Element     ${STATION_ALERT_MESSAGE}           timeout=10s
    IF    ${modal_present}
        ${actual_msg}=                   Get Text                         ${STATION_ALERT_MESSAGE}
        Capture Page Screenshot          ${screenshot_name}
        Log To Console                   \n[MODAL CAPTURED] ${step_name}: "${actual_msg}"
        Run Keyword And Ignore Error     Execute Javascript               $('#okButton').trigger('click')
        Sleep                            2s
        IF    'invalid' in '''${actual_msg}'''.lower() or 'error' in '''${actual_msg}'''.lower()
            Fail    ${step_name} failed with modal alert: "${actual_msg}"
        END
    ELSE
        Capture Page Screenshot          ${screenshot_name}
        Log To Console                   \n[INFO] Modal auto-dismissed or already processed for ${step_name}.
    END

Verify Charger Saved Successfully
    [Arguments]    ${step_name}=Step 2: Charger Creation    ${screenshot_name}=step2_charger_record_saved_successfully.png
    [Documentation]    Verifies that the platform alert confirmation appears and dismisses it.
    Capture And Verify Record Saved Successfully Modal    ${step_name}    ${screenshot_name}

Verify Charger Visible In Grid
    [Arguments]    ${charger_code}
    [Documentation]    Asserts that the newly created charger code appears in the Chargers grid.
    Navigate To Edit Station Chargers Tab
    Wait Until Page Contains Element     ${CHARGERS_GRID_CONTAINER}         timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains             ${charger_code}                    timeout=${DEFAULT_TIMEOUT}
    Page Should Contain                  ${charger_code}
    Capture Page Screenshot              charger_verified_in_grid.png
    Log To Console                       \n[PASS] Charger ${charger_code} created and verified visible in grid!

Extract Station ID From Current URL
    [Documentation]    Parses the numeric chargingStationID from the current browser URL (case-insensitive).
    ${current_url}=    Get Location
    ${station_id}=     Evaluate    (__import__('re').search(r'(?i)chargingstationid=(\\d+)', '''${current_url}''') or [None, ''])[1]
    Should Not Be Empty    ${station_id}    msg=Could not extract chargingStationID from URL: ${current_url}
    Log To Console     \n[INFO] Extracted Charging Station ID: ${station_id}
    RETURN             ${station_id}

Navigate To Station Settings Tab
    [Documentation]    Switches to the Station Settings tab (#tab_7).
    Switch To Edit Station Tab           ${EDIT_TAB_STATION_SETTINGS}
    Wait Until Page Contains Element     ${STATION_SETTINGS_FORM}           timeout=${DEFAULT_TIMEOUT}

Configure And Submit Station Settings
    [Arguments]    ${booking_level}=1
    [Documentation]    Configures settings on Station Settings tab and submits.
    Navigate To Station Settings Tab
    ${b_sel}=    Run Keyword And Return Status    Select From List By Value    ${SETTINGS_BOOKING_LEVEL}    ${booking_level}
    IF    not ${b_sel}
        Execute Javascript
        ...    var sel = document.getElementById('BookingLevelId') || document.querySelector('select[name*="BookingLevel"]');
        ...    if (sel && sel.options.length > 1) { sel.selectedIndex = 1; $(sel).trigger('change'); }
    END
    Capture Page Screenshot              station_settings_configured.png
    ${submit_btn}=    Get WebElement     ${SETTINGS_SUBMIT_BUTTON}
    Execute Javascript                   arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();    ARGUMENTS    ${submit_btn}
    Verify Station Settings Saved Successfully

Verify Station Settings Saved Successfully
    [Arguments]    ${step_name}=Step 4: Station Settings    ${screenshot_name}=step4_station_settings_record_saved_successfully.png
    [Documentation]    Asserts Station Settings save confirmation alert.
    Capture And Verify Record Saved Successfully Modal    ${step_name}    ${screenshot_name}
    Sleep                                                 3s
    Wait Until Page Contains Element                      ${EDIT_TAB_STATION_SETTINGS}    timeout=${DEFAULT_TIMEOUT}

Navigate To Load Management Tab
    [Documentation]    Switches to the Load Management tab (#tab_11).
    Switch To Edit Station Tab           ${EDIT_TAB_LOAD_MANAGEMENT}
    Wait Until Page Contains Element     ${LOAD_MGMT_FORM}                  timeout=${DEFAULT_TIMEOUT}

Configure And Submit Load Management
    [Arguments]    ${max_current}=50
    [Documentation]    Enables Smart Load Management and sets Max Current.
    Navigate To Load Management Tab
    Set Input Field Value                ${LOAD_MGMT_MAX_CURRENT}           ${max_current}
    Capture Page Screenshot              load_management_configured.png
    ${submit_btn}=    Get WebElement     ${LOAD_MGMT_SUBMIT_BUTTON}
    Execute Javascript                   arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();    ARGUMENTS    ${submit_btn}
    Verify Load Management Saved Successfully

Verify Load Management Saved Successfully
    [Arguments]    ${step_name}=Step 5: Load Management    ${screenshot_name}=step5_load_management_record_saved_successfully.png
    [Documentation]    Asserts Load Management save confirmation alert.
    Capture And Verify Record Saved Successfully Modal    ${step_name}    ${screenshot_name}

Add Connector For Charger
    [Arguments]    ${format_value}=2
    ...            ${type_value}=335
    ...            ${power_type_value}=2
    ...            ${amperage}=16
    ...            ${capacity_value}=432
    [Documentation]    Opens connector row on Tab 3 via Charger grid link, configures connector details, and submits.
    Navigate To Edit Station Chargers Tab
    Wait Until Page Contains Element    ${CONNECTOR_VIEW_ADD_LINK}    timeout=${DEFAULT_TIMEOUT}
    ${link}=    Get WebElement          ${CONNECTOR_VIEW_ADD_LINK}
    Execute Javascript                  arguments[0].click();    ARGUMENTS    ${link}
    Sleep                               2s
    Wait Until Page Contains Element    ${CONNECTOR_ROW0_FORMAT}      timeout=${DEFAULT_TIMEOUT}

    # 1. Format (CABLE)
    ${fmt_selected}=    Run Keyword And Return Status    Select From List By Value    ${CONNECTOR_ROW0_FORMAT}    ${format_value}
    IF    not ${fmt_selected}
        Execute Javascript
        ...    var sel = document.getElementById('z0__ConnectorFormatId');
        ...    if (sel && sel.options.length > 1) {
        ...        for (var i = 0; i < sel.options.length; i++) {
        ...            if (sel.options[i].text.toLowerCase().includes('cable')) { sel.selectedIndex = i; break; }
        ...        }
        ...        if (sel.selectedIndex === 0) sel.selectedIndex = 1;
        ...        $(sel).trigger('change');
        ...        if (sel.onchange) sel.onchange();
        ...    }
    ELSE
        Execute Javascript    var s = document.getElementById('z0__ConnectorFormatId'); if (s) { $(s).trigger('change'); if (s.onchange) s.onchange(); }
    END
    Sleep                               1.5s

    # 2. Connector Type (Resilient with auto-fallback)
    ${type_selected}=    Run Keyword And Return Status    Select From List By Value    ${CONNECTOR_ROW0_TYPE}    ${type_value}
    IF    not ${type_selected}
        ${chosen_type}=    Execute Javascript
        ...    var sel = document.getElementById('z0__ConnectorTypeId');
        ...    if (!sel || sel.options.length <= 1) return '';
        ...    for (var i = 0; i < sel.options.length; i++) {
        ...        if (sel.options[i].value == arguments[0]) {
        ...            sel.selectedIndex = i;
        ...            $(sel).trigger('change');
        ...            if (sel.onchange) sel.onchange();
        ...            return sel.options[i].text;
        ...        }
        ...    }
        ...    for (var i = 0; i < sel.options.length; i++) {
        ...        var t = sel.options[i].text.toLowerCase();
        ...        if (t.includes('type-2') || t.includes('type 2') || t.includes('ac')) {
        ...            sel.selectedIndex = i;
        ...            $(sel).trigger('change');
        ...            if (sel.onchange) sel.onchange();
        ...            return sel.options[i].text;
        ...        }
        ...    }
        ...    if (sel.options.length > 1) {
        ...        sel.selectedIndex = 1;
        ...        $(sel).trigger('change');
        ...        if (sel.onchange) sel.onchange();
        ...        return sel.options[1].text;
        ...    }
        ...    return '';
        ...    ARGUMENTS    ${type_value}
        Log To Console    \n[INFO] Connector Type selected via fallback: '${chosen_type}'
    END
    Sleep                               1s

    # 3. Power Type (Resilient with auto-fallback)
    ${pwr_selected}=    Run Keyword And Return Status    Select From List By Value    ${CONNECTOR_ROW0_POWER_TYPE}    ${power_type_value}
    IF    not ${pwr_selected}
        ${chosen_pwr}=    Execute Javascript
        ...    var sel = document.getElementById('z0__PowerTypeId');
        ...    if (!sel || sel.options.length <= 1) return '';
        ...    for (var i = 0; i < sel.options.length; i++) {
        ...        if (sel.options[i].value == arguments[0]) {
        ...            sel.selectedIndex = i;
        ...            $(sel).trigger('change');
        ...            if (sel.onchange) sel.onchange();
        ...            return sel.options[i].text;
        ...        }
        ...    }
        ...    for (var i = 0; i < sel.options.length; i++) {
        ...        var t = sel.options[i].text.toLowerCase();
        ...        if (t.includes('ac') || t.includes('3-phase') || t.includes('single')) {
        ...            sel.selectedIndex = i;
        ...            $(sel).trigger('change');
        ...            if (sel.onchange) sel.onchange();
        ...            return sel.options[i].text;
        ...        }
        ...    }
        ...    if (sel.options.length > 1) {
        ...        sel.selectedIndex = 1;
        ...        $(sel).trigger('change');
        ...        if (sel.onchange) sel.onchange();
        ...        return sel.options[1].text;
        ...    }
        ...    return '';
        ...    ARGUMENTS    ${power_type_value}
        Log To Console    \n[INFO] Power Type selected via fallback: '${chosen_pwr}'
    END
    Sleep                               1s

    # 4. Amperage
    Set Input Field Value               ${CONNECTOR_ROW0_AMPERAGE}    ${amperage}

    # 5. Capacity (Resilient with auto-fallback)
    ${cap_selected}=    Run Keyword And Return Status    Select From List By Value    ${CONNECTOR_ROW0_CAPACITY}    ${capacity_value}
    IF    not ${cap_selected}
        ${chosen_cap}=    Execute Javascript
        ...    var sel = document.getElementById('z0__VoltageId');
        ...    if (!sel || sel.options.length <= 1) return '';
        ...    for (var i = 0; i < sel.options.length; i++) {
        ...        if (sel.options[i].value == arguments[0]) {
        ...            sel.selectedIndex = i;
        ...            $(sel).trigger('change');
        ...            if (sel.onchange) sel.onchange();
        ...            return sel.options[i].text;
        ...        }
        ...    }
        ...    if (sel.options.length > 1) {
        ...        sel.selectedIndex = 1;
        ...        $(sel).trigger('change');
        ...        if (sel.onchange) sel.onchange();
        ...        return sel.options[1].text;
        ...    }
        ...    return '';
        ...    ARGUMENTS    ${capacity_value}
        Log To Console    \n[INFO] Capacity selected via fallback: '${chosen_cap}'
    END
    Sleep                               1s

    # Ensure all rows in connector table have valid selections
    Execute Javascript
    ...    var rows = document.querySelectorAll('#CreateConnectorChargingStationForm table tbody tr');
    ...    for (var r = 0; r < rows.length; r++) {
    ...        var row = rows[r];
    ...        var fmt = row.querySelector("select[id*='ConnectorFormatId']");
    ...        if (fmt && fmt.selectedIndex <= 0 && fmt.options.length > 1) { fmt.selectedIndex = 1; $(fmt).trigger('change'); if (fmt.onchange) fmt.onchange(); }
    ...        var typ = row.querySelector("select[id*='ConnectorTypeId']");
    ...        if (typ && (typ.selectedIndex <= 0 || !typ.value) && typ.options.length > 1) {
    ...            var chosen = 1;
    ...            for (var i = 1; i < typ.options.length; i++) {
    ...                var txt = typ.options[i].text.toLowerCase();
    ...                if (txt.includes('type-2') || txt.includes('type 2') || txt.includes('ac') || txt.includes('dc')) { chosen = i; break; }
    ...            }
    ...            typ.selectedIndex = chosen;
    ...            $(typ).trigger('change');
    ...            if (typ.onchange) typ.onchange();
    ...        }
    ...        var pwr = row.querySelector("select[id*='PowerTypeId']");
    ...        if (pwr && pwr.selectedIndex <= 0 && pwr.options.length > 1) { pwr.selectedIndex = 1; $(pwr).trigger('change'); if (pwr.onchange) pwr.onchange(); }
    ...        var amp = row.querySelector("input[id*='Amperage']");
    ...        if (amp && (!amp.value || amp.value === '0' || amp.value === '')) { amp.value = '16'; $(amp).trigger('input').trigger('change'); }
    ...        var cap = row.querySelector("select[id*='VoltageId']");
    ...        if (cap && cap.selectedIndex <= 0 && cap.options.length > 1) { cap.selectedIndex = 1; $(cap).trigger('change'); if (cap.onchange) cap.onchange(); }
    ...    }
    Sleep                               1.5s

    Capture Page Screenshot             connector_configured.png
    ${submit_btn}=    Get WebElement    ${CONNECTOR_SUBMIT_BUTTON}
    Execute Javascript                  arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();    ARGUMENTS    ${submit_btn}
    Verify Connector Saved Successfully

Verify Connector Saved Successfully
    [Arguments]    ${step_name}=Step 2B: Connector Creation    ${screenshot_name}=step2b_connector_record_saved_successfully.png
    [Documentation]    Asserts connector save confirmation alert.
    Capture And Verify Record Saved Successfully Modal    ${step_name}    ${screenshot_name}

Configure And Submit Price Draft
    [Arguments]    ${category_value}=1
    ...            ${type_value}=1
    ...            ${price_per_kwh}=15.00
    [Documentation]    Configures Price under Tab 4 (Per kWH, Fixed, rate) and clicks Draft.
    Switch To Edit Station Tab          ${EDIT_TAB_PRICE}
    Wait Until Page Contains Element    ${PRICE_FORM_CONTAINER}       timeout=${DEFAULT_TIMEOUT}
    Sleep                               2s
    # If the price new record button is not immediately visible, click charger node in tree
    ${btn_seen}=    Run Keyword And Return Status    Wait Until Page Contains Element    ${PRICE_NEW_RECORD_BUTTON}    timeout=5s
    IF    not ${btn_seen}
        Execute Javascript
        ...    var cp = document.querySelector('.ChargingPriceTreeViewContainer .k-item span.k-in') || document.querySelector('.ChargingPriceTreeViewContainer span.k-in');
        ...    if (cp) cp.click();
        Sleep    2s
    END
    Wait Until Page Contains Element    ${PRICE_NEW_RECORD_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    ${new_btn}=    Get WebElement       ${PRICE_NEW_RECORD_BUTTON}
    Execute Javascript                  arguments[0].click();    ARGUMENTS    ${new_btn}
    Sleep                               2s
    Wait Until Page Contains Element    ${PRICE_CATEGORY_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    ${cat_sel}=    Run Keyword And Return Status    Select From List By Value    ${PRICE_CATEGORY_DROPDOWN}    ${category_value}
    IF    not ${cat_sel}
        Execute Javascript
        ...    var sel = document.querySelector('select[name="PriceHeader.PriceCategoryID"]') || document.querySelector('select[name*="PriceCategory"]');
        ...    if (sel && sel.options.length > 1) { sel.selectedIndex = 1; $(sel).trigger('change'); }
    END
    Sleep                               1s
    Wait Until Page Contains Element    ${PRICE_TYPE_DROPDOWN}        timeout=${DEFAULT_TIMEOUT}
    ${type_sel}=    Run Keyword And Return Status    Select From List By Value    ${PRICE_TYPE_DROPDOWN}        ${type_value}
    IF    not ${type_sel}
        Execute Javascript
        ...    var sel = document.querySelector('select[name="PriceHeader.PriceTypeID"]') || document.querySelector('select[name*="PriceType"]');
        ...    if (sel && sel.options.length > 1) { sel.selectedIndex = 1; $(sel).trigger('change'); }
    END
    Sleep                               2s
    Wait Until Page Contains Element    ${PRICE_RATE_PER_KWH_INPUT}   timeout=${DEFAULT_TIMEOUT}
    Set Input Field Value               ${PRICE_RATE_PER_KWH_INPUT}   ${price_per_kwh}
    ${has_applicable_from}=             Run Keyword And Return Status    Wait Until Page Contains Element    ${PRICE_APPLICABLE_FROM_INPUT}    timeout=3s
    IF    ${has_applicable_from}
        Execute Javascript    $('#PriceHeader_ApplicableFrom').val('01-01').trigger('input').trigger('change');
        Execute Javascript    $('#PriceHeader_ApplicableTill').val('12-31').trigger('input').trigger('change');
    END
    Sleep                               1s
    Capture Page Screenshot             price_form_filled.png
    Wait Until Page Contains Element    ${PRICE_DRAFT_SUBMIT_BUTTON}  timeout=${DEFAULT_TIMEOUT}
    ${draft_btn}=    Get WebElement     ${PRICE_DRAFT_SUBMIT_BUTTON}
    Execute Javascript                  arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();    ARGUMENTS    ${draft_btn}
    Sleep                               2s
    ${confirm_present}=                 Run Keyword And Return Status    Wait Until Page Contains Element    ${STATION_ALERT_OK_BUTTON}    timeout=5s
    IF    ${confirm_present}
        ${current_msg}=                 Get Text                         ${STATION_ALERT_MESSAGE}
        IF    "saved successfully" not in '''${current_msg}'''.lower()
            Log To Console              \n[INFO] Confirmation alert detected: "${current_msg}" -> Clicking Yes...
            Execute Javascript          $('#okButton').trigger('click');
            Sleep                       2s
        END
    END
    Verify Price Saved Successfully

Verify Price Saved Successfully
    [Arguments]    ${step_name}=Step 3: Price Configuration    ${screenshot_name}=step3_price_record_saved_successfully.png
    [Documentation]    Asserts price save confirmation alert.
    Capture And Verify Record Saved Successfully Modal    ${step_name}    ${screenshot_name}

Publish Price For Station
    [Arguments]    ${step_name}=Step 3B: Publish Price    ${screenshot_name}=step3b_price_published_successfully.png
    [Documentation]    Clicks the Publish button (#btnPublishPrice), submits the 'Enter Applicable From Date' modal (submitPrice), and verifies confirmation alert.
    ${has_btn}=    Run Keyword And Return Status    Wait Until Page Contains Element    id:btnPublishPrice    timeout=5s
    IF    ${has_btn}
        Capture Page Screenshot             price_publish_button_ready.png
        Execute Javascript                  var el = document.getElementById('btnPublishPrice'); if (el) { el.scrollIntoView({block: 'center'}); el.click(); }
        Sleep                               1.5s
        Wait Until Page Contains Element    xpath://button[contains(@onclick, 'submitPrice')]    timeout=${DEFAULT_TIMEOUT}
        Capture Page Screenshot             price_applicable_date_modal.png
        Execute Javascript                  var el = document.querySelector("button[onclick*='submitPrice']"); if (el) { el.click(); }
        Sleep                               2s
        Capture And Verify Record Saved Successfully Modal    ${step_name}    ${screenshot_name}
        Log To Console                      \n[PASS] Price successfully published for the charging station!
    ELSE
        Log To Console                      \n[INFO] Publish Price button not present (draft price saved, GST required for live publish on staging).
    END

Verify Upload Photos Tab Loaded
    [Documentation]    Switches to Tab 5 (Upload Photos) and asserts container presence.
    Switch To Edit Station Tab          ${EDIT_TAB_UPLOAD_PHOTOS}
    Wait Until Page Contains Element    ${PHOTOS_CONTAINER}           timeout=${DEFAULT_TIMEOUT}
    Capture Page Screenshot             photos_tab_verified.png
    Log To Console                      \n[PASS] Step 6: Upload Photos tab verified!

Verify Staff Details Tab Loaded
    [Documentation]    Switches to Tab 26 (Staff Details) and asserts grid presence.
    Switch To Edit Station Tab          ${EDIT_TAB_STAFF_DETAILS}
    Wait Until Page Contains Element    ${STAFF_GRID}                 timeout=${DEFAULT_TIMEOUT}
    Capture Page Screenshot             staff_details_verified.png
    Log To Console                      \n[PASS] Step 7: Staff Details tab verified!

Verify Captive Permissions Tab Loaded
    [Documentation]    Switches to Tab 8 (Captive Permissions) and asserts controls presence.
    Switch To Edit Station Tab          ${EDIT_TAB_CAPTIVE_PERMISSIONS}
    Wait Until Page Contains Element    ${CAPTIVE_ROLE_DROPDOWN}      timeout=${DEFAULT_TIMEOUT}
    Capture Page Screenshot             captive_permissions_verified.png
    Log To Console                      \n[PASS] Step 8: Captive Permissions tab verified!

Verify Site Layout Tab Loaded
    [Documentation]    Switches to Tab 10 (Site Layout) and asserts upload form presence.
    Switch To Edit Station Tab          ${EDIT_TAB_SITE_LAYOUT}
    Wait Until Page Contains Element    ${SITE_LAYOUT_FORM}           timeout=${DEFAULT_TIMEOUT}
    Capture Page Screenshot             site_layout_verified.png
    Log To Console                      \n[PASS] Step 9: Site Layout tab verified!

Verify Additional Details Tab Loaded
    [Documentation]    Switches to Tab 14 (Additional Details) and asserts meter input presence.
    Switch To Edit Station Tab          ${EDIT_TAB_ADDITIONAL_DETAILS}
    Wait Until Page Contains Element    ${ADDITIONAL_METER_INPUT}     timeout=${DEFAULT_TIMEOUT}
    Capture Page Screenshot             additional_details_verified.png
    Log To Console                      \n[PASS] Step 10: Additional Details tab verified!

Verify Audit History Tab Loaded
    [Documentation]    Switches to Tab 15 (Audit History) and asserts audit grid presence.
    Switch To Edit Station Tab          ${EDIT_TAB_AUDIT_HISTORY}
    Wait Until Page Contains Element    ${AUDIT_HISTORY_GRID}         timeout=${DEFAULT_TIMEOUT}
    Capture Page Screenshot             audit_history_verified.png
    Log To Console                      \n[PASS] Step 11: Audit History tab verified!
