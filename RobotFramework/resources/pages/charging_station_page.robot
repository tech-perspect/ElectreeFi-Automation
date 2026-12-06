*** Settings ***
Documentation    Page Object keywords for Charging Station creation and management.
Library          SeleniumLibrary
Library          String
Library          Collections
Library          ../browser_options.py
Library          ../created_stations.py
Resource         ../../config/test_config.robot
Resource         ../locators/charging_station_locators.robot

*** Keywords ***
Record Created Station
    [Arguments]    ${station_name}=${EMPTY}
    [Documentation]    Call right after a NEW station was saved: reads chargingStationID from the redirect URL and
    ...                records it in the created-stations ledger (only these may be deleted by cleanup tests).
    ${on_edit}=    Run Keyword And Return Status    Wait Until Location Contains    chargingStationID    timeout=15s
    ${url}=        Get Location
    ${sid}=        Evaluate    (__import__('re').search(r'(?i)chargingstationid=(\\d+)', '''${url}''') or [None, ''])[1]
    Should Not Be Empty    ${sid}    msg=New station saved but no chargingStationID in the URL (${url}); cannot record it for cleanup
    Register Created Station    ${sid}    ${station_name}
    RETURN    ${sid}

Open Automation Created Station For Edit
    [Arguments]    ${station_id}=${EMPTY}
    [Documentation]    Opens the edit form of a station the automation created (created-stations ledger): the given
    ...                id, else the newest one. Never falls back to somebody else's station: Skips when the ledger is
    ...                empty, fails for an id the automation did not create, and checks the name shown on the form.
    IF    '''${station_id}''' == ''
        @{ours}=    Get Created Station Ids
        ${n}=    Get Length    ${ours}
        IF    ${n} == 0
            Skip    No automation-created station to edit (this test never edits a station somebody else created). The station creation test (TC01/TC02/TC04) must pass first.
        END
        ${station_id}=    Set Variable    ${ours}[-1]
    END
    ${expected}=    Get Created Station Name    ${station_id}
    Should Not Be Empty    ${expected}    msg=Station ${station_id} was not created by the automation; this test only edits stations it created
    Go To    ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${station_id}
    Wait Until Page Contains Element    ${STATION_NAME_INPUT}    timeout=${DEFAULT_TIMEOUT}
    ${shown}=    Get Value    ${STATION_NAME_INPUT}
    Should Be Equal As Strings    ${shown.strip()}    ${expected.strip()}
    ...    msg=Station ${station_id} shows '${shown}', recorded as '${expected}'; not editing it
    Log To Console    \n[OWN STATION] Working on automation-created station ${station_id} (${expected})
    RETURN    ${station_id}

Delete Chargers Of Automation Station
    [Arguments]    ${station_id}    ${comment}=Automated cleanup of automation-created station
    [Documentation]    Deletes every charger of a station the automation created (ledger), via the Chargers tab
    ...                action menu (Delete -> comment -> Yes -> Ok). Refuses stations not in the ledger or whose
    ...                name on the edit form does not match the recorded name.
    ${expected}=    Get Created Station Name    ${station_id}
    Should Not Be Empty    ${expected}    msg=Station ${station_id} was not created by the automation; not touching its chargers
    Go To    ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${station_id}
    Wait Until Page Contains Element    ${STATION_NAME_INPUT}    timeout=${DEFAULT_TIMEOUT}
    ${shown}=    Get Value    ${STATION_NAME_INPUT}
    Should Be Equal As Strings    ${shown.strip()}    ${expected.strip()}
    ...    msg=Station ${station_id} shows '${shown}', recorded as '${expected}'; not deleting its chargers
    FOR    ${n}    IN RANGE    20
        Execute Javascript    var a = document.querySelector('a[href="#tab_2"]'); if (a) { a.click(); }
        Sleep    4s
        ${call}=    Execute Javascript
        ...    var c = Array.from(document.querySelectorAll('.charger-action-dropdown a')).map(function (a) { return a.getAttribute('onclick') || ''; })
        ...        .filter(function (s) { return /ChangeChargerStatus\\([\\s\\S]*'deleted'/.test(s) && s.indexOf('${station_id}') > -1; });
        ...    return c.length ? c[0] : '';
        IF    '''${call}''' == ''    BREAK
        Execute Javascript    ${call}
        Wait Until Element Is Visible    ${STATION_CONFIRM_COMMENT_TEXTAREA}    timeout=${DEFAULT_TIMEOUT}
        Execute Javascript    $('.ConfirmComment').val('${comment}').trigger('input').trigger('change'); $('#okButton').trigger('click');
        Sleep    3s
        ${msg}=    Execute Javascript    var p = document.querySelector('p.messagePara'); return p ? p.innerText.trim() : '';
        Log To Console    \n[CHARGER] Station ${station_id}: ${msg}
        Execute Javascript    $('#okButton').trigger('click');
        Sleep    2s
        Should Contain    ${msg}    deleted successfully    msg=Charger on station ${station_id} not deleted: "${msg}"    ignore_case=True
        Reload Page
        Wait Until Page Contains Element    ${STATION_NAME_INPUT}    timeout=${DEFAULT_TIMEOUT}
    END

Delete Automation Created Stations
    [Arguments]    ${station_ids_string}=${EMPTY}    ${comment}=Automated cleanup of automation-created station
    [Documentation]    Deletes ONLY stations recorded in the created-stations ledger (made by these tests).
    ...                With ${station_ids_string} empty, every ledger station is deleted; ids that the automation
    ...                did not create are refused and never touched. Skips when there is nothing of ours to delete.
    IF    '''${station_ids_string}''' == '${EMPTY}'
        @{ours}=    Get Created Station Ids
        @{foreign}=    Create List
    ELSE
        ${ours}    ${foreign}=    Split Owned Station Ids    ${station_ids_string}
    END
    ${n_foreign}=    Get Length    ${foreign}
    IF    ${n_foreign} > 0
        Log To Console    \n[REFUSED] Not created by automation, will NOT delete: ${foreign}
    END
    ${n_ours}=    Get Length    ${ours}
    IF    ${n_ours} == 0
        Skip    No automation-created station to delete (refused ids: ${foreign}). Run a station creation test first.
    END
    ${joined}=    Evaluate    ", ".join($ours)
    Log To Console    \n[CLEANUP] Deleting ${n_ours} automation-created station(s): ${joined}
    @{failed}=    Create List
    FOR    ${id}    IN    @{ours}
        # The CMS refuses to delete a station that still has active chargers: remove our chargers first.
        ${c_status}    ${c_err}=    Run Keyword And Ignore Error    Delete Chargers Of Automation Station    ${id}    ${comment}
        IF    '${c_status}' != 'PASS'
            Append To List    ${failed}    Station ${id}: could not remove its chargers first: ${c_err}
            CONTINUE
        END
        ${status}    ${err}=    Run Keyword And Ignore Error    Delete Charging Station By ID    ${id}    ${comment}
        IF    '${status}' == 'PASS'
            Forget Created Station    ${id}
        ELSE
            Append To List    ${failed}    Station ${id}: ${err}
        END
    END
    ${n_failed}=    Get Length    ${failed}
    IF    ${n_failed} > 0
        ${msg}=    Evaluate    '\\n- ' + '\\n- '.join($failed)
        Fail    [DELETION FAILED] ${n_failed} of ${n_ours} automation-created station(s):${msg}
    END
    RETURN    ${joined}

Navigate To Charging Station List
    [Documentation]    Navigates to the Charging Station management list page.
    Go To                               ${CHARGING_STATION_URL}
    Wait Until Page Contains Element    ${CREATE_NEW_BUTTON}    timeout=${DEFAULT_TIMEOUT}

Click Create New Charging Station
    [Documentation]    Unhides if necessary and clicks the '| Create New' link, then waits for form page.
    Wait Until Page Contains Element    ${CREATE_NEW_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  var el = document.querySelector("a[href*='LoadChargingStationForm']"); if(el) { el.style.display='inline'; window.location.href = el.href; }
    Wait Until Location Is              ${CHARGING_STATION_FORM_URL}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}

Verify Charging Station Form Loaded
    [Documentation]    Verifies that the Charging Station creation form is visible.
    Location Should Be                  ${CHARGING_STATION_FORM_URL}
    Wait Until Page Contains Element    ${CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${CPO_DROPDOWN}
    Page Should Contain Element         ${STATION_NAME_INPUT}

Select CPO From Dropdown
    [Arguments]    ${cpo_name}=${DEFAULT_CPO_NAME}
    [Documentation]    Selects the specified CPO option from the dropdown and triggers GetRegisteredAs().
    Wait Until Page Contains Element    ${CPO_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    ${selected}=    Run Keyword And Return Status    Select From List By Label    ${CPO_DROPDOWN}    ${cpo_name}
    IF    not ${selected}
        Log To Console    \n[WARN] CPO '${cpo_name}' not found in dropdown. Selecting first available CPO...
        Execute Javascript    var s = document.getElementById('TenantID'); if(s && s.options.length > 1) { s.selectedIndex = 1; $(s).trigger('change'); }
    END
    Execute Javascript                  GetRegisteredAs();
    Sleep                               1s

Select Register As Option
    [Arguments]    ${register_as}=Public
    [Documentation]    Selects the Register As dropdown option.
    Wait Until Page Contains Element    ${REGISTER_AS_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    Select From List By Label           ${REGISTER_AS_DROPDOWN}    ${register_as}

Select Electricity Line
    [Arguments]    ${electricity_line}=LT
    [Documentation]    Selects Electricity Line (LT / HT).
    Wait Until Page Contains Element    ${ELECTRICITY_TYPE_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    Select From List By Label           ${ELECTRICITY_TYPE_DROPDOWN}    ${electricity_line}

Set Input Field Value
    [Arguments]    ${locator}    ${text}
    [Documentation]    Sets input or textarea value via DOM and triggers input and change events.
    Wait Until Page Contains Element    ${locator}    timeout=${DEFAULT_TIMEOUT}
    ${elem}=       Get WebElement       ${locator}
    Execute Javascript    arguments[0].scrollIntoView({block: 'center'}); arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles: true})); arguments[0].dispatchEvent(new Event('change', {bubbles: true}));    ARGUMENTS    ${elem}    ${text}

Fill Basic Station Details
    [Arguments]    ${station_name}=Amit Test Station
    ...            ${station_code}=00345
    ...            ${site_code}=44332
    ...            ${contact_person}=Amit Sheoran
    ...            ${designation}=QA Manager
    ...            ${contact_number}=9876543210
    ...            ${email}=amit.sheoran@electreefi.com
    [Documentation]    Fills general station text fields.
    Set Input Field Value    ${STATION_NAME_INPUT}       ${station_name}
    Set Input Field Value    ${STATION_CODE_INPUT}       ${station_code}
    Set Input Field Value    ${SITE_CODE_INPUT}          ${site_code}
    Set Input Field Value    ${CONTACT_PERSON_INPUT}     ${contact_person}
    Set Input Field Value    ${DESIGNATION_INPUT}        ${designation}
    Set Input Field Value    ${CONTACT_NUMBER_INPUT}     ${contact_number}
    Set Input Field Value    ${EMAIL_INPUT}              ${email}

Select Geographic Location
    [Arguments]    ${country}=India    ${state}=Rajasthan    ${city}=Jaipur
    [Documentation]    Selects Country, State, and City through cascaded AJAX triggers.
    Wait Until Page Contains Element    ${COUNTRY_DROPDOWN}    timeout=${DEFAULT_TIMEOUT}
    Select From List By Label           ${COUNTRY_DROPDOWN}    ${country}
    Execute Javascript                  GetState();
    Sleep                               2.5s
    Wait Until Page Contains Element    ${STATE_DROPDOWN}      timeout=${DEFAULT_TIMEOUT}
    Select From List By Label           ${STATE_DROPDOWN}      ${state}
    Execute Javascript                  GetCity();
    Sleep                               3s
    Wait Until Page Contains Element    ${CITY_DROPDOWN}       timeout=${DEFAULT_TIMEOUT}
    ${city_ok}=    Run Keyword And Return Status    Wait Until Keyword Succeeds    3x    1s    Select From List By Label    ${CITY_DROPDOWN}    ${city}
    IF    not ${city_ok}
        ${alt_city}=        Set Variable If    '${city}' == 'Gurgaon'    Gurugram    Gurgaon
        ${alt_ok}=          Run Keyword And Return Status    Select From List By Label    ${CITY_DROPDOWN}    ${alt_city}
        IF    not ${alt_ok}
            Log To Console  \n[WARN] City '${city}' not found in dropdown. Selecting first available city...
            Execute Javascript    var c = document.getElementById('ChargingStationCityId'); if(c && c.options.length > 1) { c.selectedIndex = 1; $(c).trigger('change'); }
        END
    END

Select Location Type
    [Arguments]    ${location_type}=BUSINESS_PARK
    [Documentation]    Selects Location Type option.
    Select From List By Label    ${LOCATION_TYPE_DROPDOWN}    ${location_type}

Fill Address And Zone
    [Arguments]    ${address}=132, Vaishali Nagar, Jaipur
    ...            ${zone}=East
    ...            ${postal_code}=302021
    [Documentation]    Fills address, zone, and postal code.
    Set Input Field Value        ${ADDRESS_TEXTAREA}    ${address}
    Select From List By Label    ${ZONE_DROPDOWN}       ${zone}
    Set Input Field Value        ${POSTAL_CODE_INPUT}   ${postal_code}

Fill Coordinates
    [Arguments]    ${latitude}=26.9124    ${longitude}=75.7873
    [Documentation]    Fills latitude and longitude coordinates.
    Set Input Field Value    ${LATITUDE_INPUT}     ${latitude}
    Set Input Field Value    ${LONGITUDE_INPUT}    ${longitude}

Fill Operating Timings
    [Arguments]    ${open_time}=09:00    ${close_time}=21:00
    [Documentation]    Fills station operational hours.
    Set Input Field Value    ${OPEN_TIME_INPUT}     ${open_time}
    Set Input Field Value    ${CLOSE_TIME_INPUT}    ${close_time}

Fill Description
    [Arguments]    ${description}=Automated EV Test Station created via Robot Framework
    [Documentation]    Fills station description text.
    Set Input Field Value    ${DESCRIPTION_INPUT}    ${description}

Fill Complete Charging Station Form With Valid Data
    [Arguments]    ${cpo}=ElectreeFi
    ...            ${register_as}=Community
    ...            ${electricity_line}=LT
    ...            ${station_name}=Amit Test
    ...            ${station_code}=SAT021
    ...            ${site_code}=324234
    ...            ${contact_person}=amit sheoran
    ...            ${designation}=sr software engineer
    ...            ${contact_number}=8824444866
    ...            ${email}=amit.sheoran@electreefi.com
    ...            ${country}=India
    ...            ${state}=Haryana
    ...            ${city}=Gurugram
    ...            ${location_type}=ON_STREET
    ...            ${address}=121 Sector 5 Gurgaon
    ...            ${zone}=East
    ...            ${postal_code}=333031
    ...            ${latitude}=28.63113278214399
    ...            ${longitude}=77.36426388
    ...            ${open_time}=00:01
    ...            ${close_time}=23:59
    ...            ${description}=Automated EV Test Station created via Robot Framework
    [Documentation]    Fills every field in the Charging Station form with valid data.
    Select CPO From Dropdown        ${cpo}
    Select Register As Option       ${register_as}
    Select Electricity Line         ${electricity_line}
    Select Geographic Location      ${country}         ${state}           ${city}
    Select Location Type            ${location_type}
    Fill Basic Station Details      ${station_name}    ${station_code}    ${site_code}    ${contact_person}    ${designation}    ${contact_number}    ${email}
    Fill Address And Zone           ${address}         ${zone}            ${postal_code}
    Fill Coordinates                ${latitude}        ${longitude}
    Fill Operating Timings          ${open_time}       ${close_time}
    Fill Description                ${description}

Verify All Form Fields Populated
    [Arguments]    ${expected_cpo}=ElectreeFi
    ...            ${expected_name}=Amit Test
    ...            ${expected_code}=SAT
    ...            ${expected_contact}=amit sheoran
    ...            ${expected_phone}=8824444866
    ...            ${expected_country}=India
    ...            ${expected_state}=Haryana
    ...            ${expected_city}=Gurugram
    ...            ${expected_addr}=121 Sector 5 Gurgaon
    ...            ${expected_lat}=28.63113278214399
    ...            ${expected_long}=77.36426388
    [Documentation]    Asserts that critical form fields contain the expected filled data.
    ${val_cpo}=         Get Selected List Label    ${CPO_DROPDOWN}
    Should Be Equal     ${val_cpo}                 ${expected_cpo}
    ${val_name}=        Get Value                  ${STATION_NAME_INPUT}
    Should Contain      ${val_name}                ${expected_name}
    ${val_code}=        Get Value                  ${STATION_CODE_INPUT}
    Should Contain      ${val_code}                ${expected_code}
    ${val_contact}=     Get Value                  ${CONTACT_PERSON_INPUT}
    Should Be Equal     ${val_contact}             ${expected_contact}
    ${val_phone}=       Get Value                  ${CONTACT_NUMBER_INPUT}
    Should Be Equal     ${val_phone}               ${expected_phone}
    ${val_country}=     Get Selected List Label    ${COUNTRY_DROPDOWN}
    Should Be Equal     ${val_country}             ${expected_country}
    ${val_state}=       Get Selected List Label    ${STATE_DROPDOWN}
    Should Be Equal     ${val_state}               ${expected_state}
    ${val_city}=        Get Selected List Label    ${CITY_DROPDOWN}
    Should Be Equal     ${val_city}                ${expected_city}
    ${val_addr}=        Get Value                  ${ADDRESS_TEXTAREA}
    Should Be Equal     ${val_addr}                ${expected_addr}
    ${val_lat}=         Get Value                  ${LATITUDE_INPUT}
    Should Be Equal     ${val_lat}                 ${expected_lat}
    ${val_long}=        Get Value                  ${LONGITUDE_INPUT}
    Should Be Equal     ${val_long}                ${expected_long}

Submit Charging Station Form
    [Documentation]    Scrolls to and clicks the Submit button to post station information.
    Wait Until Page Contains Element    ${SUBMIT_STATION_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  var el = document.querySelector("button[onclick*='PostChargingStationsInformation']"); if(el) { el.scrollIntoView({block: 'center'}); el.click(); }

Verify Charging Station Saved Successfully
    [Arguments]                         ${step_name}=Step 1: Charging Station Creation    ${screenshot_name}=step1_station_record_saved_successfully.png
    [Documentation]    Verifies that the alert popup appears with 'Record saved successfully.', captures screenshot, and clicks Ok.
    Wait Until Page Contains Element    ${STATION_ALERT_MESSAGE}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible       ${STATION_ALERT_MESSAGE}    timeout=${DEFAULT_TIMEOUT}
    ${actual_msg}=                      Get Text                    ${STATION_ALERT_MESSAGE}
    Should Contain                      ${actual_msg}               Record saved successfully    ignore_case=True
    Capture Page Screenshot             ${screenshot_name}
    Log To Console                      \n[SUCCESS MODAL CAPTURED] ${step_name}: "${actual_msg}"
    Wait Until Page Contains Element    ${STATION_ALERT_OK_BUTTON}  timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  $('#okButton').trigger('click');
    Sleep                               2s

Verify Redirected To Station Edit Or List
    [Documentation]    Verifies that after saving and clicking Ok, the user is navigated to station edit or list view.
    Wait Until Location Contains        LoadChargingStationEditForm    timeout=15s
    ${current_url}=                     Get Location
    Should Contain                      ${current_url}              LoadChargingStationEditForm
    Capture Page Screenshot             station_post_save_view.png

Cancel Charging Station Form
    [Documentation]    Clicks the Cancel button and verifies navigation back to the Charging Station index page.
    Wait Until Page Contains Element    ${CANCEL_STATION_BUTTON}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  var el = document.querySelector("button[onclick*='LoadCancel']"); if(!el) { throw new Error('Cancel button not found'); } el.click();
    # The form URL itself contains 'ChargingStation', so wait until we have actually left the form
    Wait Until Location Does Not Contain    LoadChargingStationForm    timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${CREATE_NEW_BUTTON}        timeout=${DEFAULT_TIMEOUT}

Verify Alert Modal Message And Dismiss
    [Arguments]                         ${expected_text}
    [Documentation]    Verifies that the alert modal contains the expected text, logs it, captures screenshot, and clicks Ok.
    Wait Until Page Contains Element    ${STATION_ALERT_MESSAGE}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible       ${STATION_ALERT_MESSAGE}    timeout=${DEFAULT_TIMEOUT}
    ${actual_msg}=                      Get Text                    ${STATION_ALERT_MESSAGE}
    Should Contain                      ${actual_msg}               ${expected_text}
    Capture Page Screenshot             alert_modal_verified.png
    Log To Console                      \n[VERIFIED ALERT]: ${actual_msg}
    Wait Until Page Contains Element    ${STATION_ALERT_OK_BUTTON}  timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  $('#okButton').trigger('click');
    Sleep                               1s

Verify Coordinates Decimal Validation Alert
    [Documentation]    Asserts that the decimal places validation modal appears and dismisses it.
    Verify Alert Modal Message And Dismiss    Must have at least 5 decimal places

Verify Identical Timings Validation Alert
    [Documentation]    Asserts that the identical open/close time validation modal appears and dismisses it.
    Verify Alert Modal Message And Dismiss    Open At - Close At should not be same

Verify Mandatory Fields Validation Alert
    [Documentation]    Asserts that the please enter all fields validation modal appears and dismisses it.
    Verify Alert Modal Message And Dismiss    Please enter all fields

Verify Duplicate Station Alert
    [Documentation]    Asserts that the duplicate station name or code modal appears and dismisses it.
    Verify Alert Modal Message And Dismiss    Duplicate

Set Operating Hours
    [Arguments]                         ${open_time}                ${close_time}
    [Documentation]    Fills the Open and Close timing fields.
    Set Input Field Value               ${OPEN_TIME_INPUT}          ${open_time}
    Set Input Field Value               ${CLOSE_TIME_INPUT}         ${close_time}

Toggle 24x7 Hours
    [Documentation]    Checks the 24*7 operational checkbox switch via DOM click.
    Wait Until Page Contains Element    ${IS_24_7_CHECKBOX}         timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  var el = document.getElementById('IsTwentyFourSeven'); if(!el) { throw new Error('24x7 checkbox not found'); } if(!el.checked) { el.click(); }
    ${is_checked}=    Execute Javascript    return document.getElementById('IsTwentyFourSeven').checked;
    Should Be True    ${is_checked}    msg=24x7 checkbox did not become checked

Delete Charging Station By ID
    [Arguments]    ${station_id}    ${comment}=Automated station deletion test
    [Documentation]    Deletes a charging station by ID from the Station Configurator grid via modal confirmation.
    Navigate To Charging Station List
    Sleep                               1s
    ${delete_link_xpath}=    Set Variable    xpath://a[contains(@onclick, "UpdateStatusById('${station_id}'") and (contains(@class, 'roleMenuCanDeleteAccess') or contains(., 'Delete'))]
    ${link_exists}=          Run Keyword And Return Status    Page Should Contain Element    ${delete_link_xpath}
    IF    ${link_exists}
        ${link_elem}=        Get WebElement    ${delete_link_xpath}
        Execute Javascript   arguments[0].style.display = 'inline'; arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();    ARGUMENTS    ${link_elem}
    ELSE
        Log To Console       \n[INFO] Delete link for Station ${station_id} not in current page DOM, triggering directly...
        Execute Javascript   UpdateStatusById('${station_id}', '28', 'Completed', '3', 'deleted');
    END

    Wait Until Page Contains Element    ${STATION_CONFIRM_COMMENT_TEXTAREA}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible       ${STATION_CONFIRM_COMMENT_TEXTAREA}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  $('.ConfirmComment').val('${comment}').trigger('input').trigger('change');
    Capture Page Screenshot             station_${station_id}_delete_modal_opened.png
    Log To Console                      \n[MODAL] Station ${station_id}: Entered comment "${comment}", clicking Yes...

    Wait Until Page Contains Element    ${STATION_ALERT_OK_BUTTON}             timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  $('#okButton').trigger('click');
    Sleep                               3s

    ${secondary_alert}=    Run Keyword And Return Status    Wait Until Page Contains Element    ${STATION_ALERT_OK_BUTTON}    timeout=8s
    IF    ${secondary_alert}
        ${msg_present}=    Run Keyword And Return Status    Page Should Contain Element    ${STATION_ALERT_MESSAGE}
        IF    ${msg_present}
            ${msg}=    Get Text    ${STATION_ALERT_MESSAGE}
        ELSE
            ${msg}=    Execute Javascript    return $('.modal-body').text().trim() || $('#alertModal').text().trim() || '';
        END
        Log To Console         \n[MODAL] Station ${station_id} Status Message: "${msg}"
        Capture Page Screenshot    station_${station_id}_delete_status_modal.png
        Execute Javascript     $('#okButton').trigger('click');
        Sleep                  2s

        # Error verification: if active chargers or any deletion error occurred, mark test failed
        ${valid_status}    ${err_reason}=    Run Keyword And Ignore Error    Validate Station Deletion Status    ${msg}
        IF    '${valid_status}' != 'PASS'
            Log To Console     \n[ERROR] Station ${station_id} Deletion Failed! Reason: "${msg}"
            Capture Page Screenshot    station_${station_id}_deletion_failed.png
            Fail               [DELETION FAILED] Charging Station ${station_id}: ${err_reason}
        END
    ELSE
        Capture Page Screenshot    station_${station_id}_no_status_modal.png
        Fail           [DELETION FAILED] Station ${station_id} deletion status modal did not appear after submitting comment.
    END

    Capture Page Screenshot    station_${station_id}_deletion_result.png
    Log To Console             \n[PASS] Deletion process completed successfully for Station ID: ${station_id}

Delete Multiple Charging Stations By IDs
    [Arguments]    ${station_ids_string}    ${comment}=Automated station deletion test
    [Documentation]    Older name kept for callers (station deletion suites of every client). It now goes through
    ...                the created-stations ledger: only stations the automation created are deleted (chargers
    ...                first); ids somebody else created are refused and never touched.
    ${deleted}=    Delete Automation Created Stations    ${station_ids_string}    ${comment}
    RETURN    ${deleted}

Click View Station On First Record
    [Documentation]    Clicks the View link on the first record in the station grid.
    Wait Until Page Contains Element    ${STATION_VIEW_LINK}        timeout=${DEFAULT_TIMEOUT}
    ${list_url}=                        Get Location
    Execute Javascript                  var el = document.querySelector("a.roleMenuCanViewAccess"); if(!el) { throw new Error('View link not found'); } el.scrollIntoView({block: 'center', inline: 'center'}); el.click();
    # The view opens either a new page or a modal; one of the two must happen
    Wait Until Keyword Succeeds         ${DEFAULT_TIMEOUT}    1s    Station Details Should Be Open    ${list_url}
    Capture Page Screenshot             station_view_modal_or_page.png

Station Details Should Be Open
    [Arguments]    ${list_url}
    [Documentation]    Passes when the browser left the list page or a modal dialog is visible.
    ${opened}=    Execute Javascript
    ...    return window.location.href !== arguments[0] || Array.from(document.querySelectorAll('.modal')).some(function (m) { return m.offsetParent !== null && getComputedStyle(m).display !== 'none'; });
    ...    ARGUMENTS    ${list_url}
    Should Be True    ${opened}    msg=Clicking View did not open the station details (no navigation and no modal)

Click Edit Station On First Record
    [Documentation]    Clicks the Edit link on the first record in the station grid and verifies edit form with tabs.
    Wait Until Page Contains Element    ${STATION_EDIT_LINK}        timeout=${DEFAULT_TIMEOUT}
    Execute Javascript                  var el = document.querySelector("a.roleMenuCanEditAccess"); if(el) { el.scrollIntoView({block: 'center', inline: 'center'}); el.click(); }
    Wait Until Location Contains        LoadChargingStationEditForm    timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${EDIT_STATION_TAB_CHARGERS}    timeout=${DEFAULT_TIMEOUT}
    Page Should Contain Element         ${EDIT_STATION_TAB_CHARGERS}
    Capture Page Screenshot             station_edit_form_tabs.png
