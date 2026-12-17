*** Settings ***
Documentation    Comprehensive CRUD Positive & Negative Test Suite for Charging Station Management.
...              Covers High Priority (P1) and High Severity (Critical / High) test scenarios including
...              Form Creation, 24x7 Configuration, Boundary & Format Validations, Duplicate Handling, Cancel, View, and Edit.
Library          DateTime
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/charging_station_page.robot
Resource         ../../config/test_config.robot
Test Teardown    Close Application Browser

*** Test Cases ***
TC01: Create Charging Station - Fill All Valid Form Fields (Positive)
    [Documentation]    Verify creating a new charging station with all valid fields, assert success modal popup, and verify redirection to edit page.
    [Tags]             Smoke    Critical    Regression    charging_station    crud    positive    p1    severity_critical
    Set Selenium Speed                   0.2s

    ${timestamp}=                        Get Current Date    result_format=%H%M%S
    ${station_name}=                     Set Variable        Amit Live Station ${timestamp}
    ${station_code}=                     Set Variable        SAT${timestamp}

    Login To Portal
    Navigate To Charging Station List
    Capture Page Screenshot              tc01_station_list.png

    Click Create New Charging Station
    Verify Charging Station Form Loaded

    Fill Complete Charging Station Form With Valid Data
    ...    cpo=${DEFAULT_CPO_NAME}
    ...    register_as=Community
    ...    electricity_line=LT
    ...    station_name=${station_name}
    ...    station_code=${station_code}
    ...    site_code=324234
    ...    contact_person=amit sheoran
    ...    designation=sr software engineer
    ...    contact_number=8824444866
    ...    email=amit.sheoran@electreefi.com
    ...    country=India
    ...    state=Haryana
    ...    city=Gurgaon
    ...    location_type=ON_STREET
    ...    address=121 Sector 5 Gurgaon
    ...    zone=East
    ...    postal_code=333031
    ...    latitude=28.63${timestamp}
    ...    longitude=77.36${timestamp}
    ...    open_time=00:01
    ...    close_time=23:59
    ...    description=Automated EV Test Station created via Robot Framework

    Verify All Form Fields Populated
    ...    expected_cpo=${DEFAULT_CPO_NAME}
    ...    expected_name=${station_name}
    ...    expected_code=${station_code}
    ...    expected_contact=amit sheoran
    ...    expected_phone=8824444866
    ...    expected_country=India
    ...    expected_state=Haryana
    ...    expected_city=Gurgaon
    ...    expected_addr=121 Sector 5 Gurgaon
    ...    expected_lat=28.63${timestamp}
    ...    expected_long=77.36${timestamp}
    Capture Page Screenshot              tc01_station_form_all_valid_data.png

    Submit Charging Station Form
    Verify Charging Station Saved Successfully
    Verify Redirected To Station Edit Or List
    Record Created Station               ${station_name}

    # Assert station appears in the Manage Stations grid
    Navigate To Charging Station List
    Wait Until Page Contains            ${station_name}    timeout=${DEFAULT_TIMEOUT}
    Page Should Contain                 ${station_name}
    Capture Page Screenshot              tc01_verified_in_grid.png
    Log To Console                       \n[PASS] TC01: Charging Station created and confirmed visible in UI grid!

TC02: Create Charging Station With 24x7 Hours Enabled (Positive)
    [Documentation]    Verify station creation with 24*7 operational toggle enabled.
    [Tags]             Smoke    Critical    Regression    charging_station    crud    positive    p1    severity_high
    Set Selenium Speed                   0.2s

    ${timestamp}=                        Get Current Date    result_format=%H%M%S
    ${station_name}=                     Set Variable        Amit 24x7 ${timestamp}
    ${station_code}=                     Set Variable        S24${timestamp}

    Login To Portal
    Navigate To Charging Station List
    Click Create New Charging Station
    Verify Charging Station Form Loaded

    Fill Complete Charging Station Form With Valid Data
    ...    cpo=${DEFAULT_CPO_NAME}
    ...    register_as=Community
    ...    electricity_line=LT
    ...    station_name=${station_name}
    ...    station_code=${station_code}
    ...    site_code=324234
    ...    contact_person=amit sheoran
    ...    designation=sr software engineer
    ...    contact_number=8824444866
    ...    email=amit.sheoran@electreefi.com
    ...    country=India
    ...    state=Haryana
    ...    city=Gurgaon
    ...    location_type=ON_STREET
    ...    address=121 Sector 5 Gurgaon
    ...    zone=East
    ...    postal_code=333031
    ...    latitude=28.64${timestamp}
    ...    longitude=77.35${timestamp}
    ...    open_time=00:01
    ...    close_time=23:59
    ...    description=24x7 Automated EV Test Station

    Toggle 24x7 Hours
    Capture Page Screenshot              tc02_24x7_form.png

    Submit Charging Station Form
    Verify Charging Station Saved Successfully
    Verify Redirected To Station Edit Or List
    Record Created Station               ${station_name}

    # Assert 24x7 station appears in the Manage Stations grid
    Navigate To Charging Station List
    Wait Until Page Contains            ${station_name}    timeout=${DEFAULT_TIMEOUT}
    Page Should Contain                 ${station_name}
    Capture Page Screenshot              tc02_verified_in_grid.png
    Log To Console                       \n[PASS] TC02: 24x7 Charging Station created and confirmed visible in UI grid!
    Log To Console                       \n[PASS] TC02: 24x7 Charging Station created and verified successfully.

TC03: Coordinates Insufficient Decimal Places Validation (Negative)
    [Documentation]    Verify that entering coordinates with fewer than 5 decimal places triggers validation alert.
    [Tags]             Regression    charging_station    validation    negative    p1    severity_critical
    Set Selenium Speed                   0.2s

    Login To Portal
    Navigate To Charging Station List
    Click Create New Charging Station
    Verify Charging Station Form Loaded

    # Enter coordinates with only 2 decimal places (< 5 decimals required)
    Set Input Field Value                ${LATITUDE_INPUT}     28.63
    Set Input Field Value                ${LONGITUDE_INPUT}    77.36
    Capture Page Screenshot              tc03_invalid_decimals_input.png

    Submit Charging Station Form
    Verify Coordinates Decimal Validation Alert
    Log To Console                       \n[PASS] TC03: Coordinates decimal validation verified.

TC04: Identical Open And Close Operating Timings Validation (Negative)
    [Documentation]    Verify that setting Open At and Close At to identical times triggers business validation alert.
    [Tags]             Regression    charging_station    validation    negative    p1    severity_high
    Set Selenium Speed                   0.2s

    Login To Portal
    Navigate To Charging Station List
    Click Create New Charging Station
    Verify Charging Station Form Loaded

    # Fill mandatory fields with valid coordinates
    Fill Complete Charging Station Form With Valid Data
    ...    cpo=${DEFAULT_CPO_NAME}
    ...    register_as=Community
    ...    electricity_line=LT
    ...    station_name=Timing Check Station
    ...    station_code=TIM099
    ...    site_code=324234
    ...    contact_person=amit sheoran
    ...    designation=sr software engineer
    ...    contact_number=8824444866
    ...    email=amit.sheoran@electreefi.com
    ...    country=India
    ...    state=Haryana
    ...    city=Gurgaon
    ...    location_type=ON_STREET
    ...    address=121 Sector 5 Gurgaon
    ...    zone=East
    ...    postal_code=333031
    ...    latitude=28.63113278214399
    ...    longitude=77.36426388
    ...    open_time=10:00
    ...    close_time=10:00
    ...    description=Timing validation station

    Capture Page Screenshot              tc04_identical_timings_form.png
    Submit Charging Station Form
    Verify Identical Timings Validation Alert
    Log To Console                       \n[PASS] TC04: Identical open and close timings validation verified.

TC05: Duplicate Station Name Rejection (Negative)
    [Documentation]    Verify that attempting to create a station with an existing name triggers duplicate rejection alert.
    [Tags]             Regression    charging_station    validation    negative    p1    severity_critical
    Set Selenium Speed                   0.2s

    # Duplicate the name of a station this automation created (ledger), so the name is known to exist
    @{ours}=    Get Created Station Ids
    ${n}=    Get Length    ${ours}
    IF    ${n} == 0
        Skip    No automation-created station to duplicate. TC01/TC02 must create one first.
    END
    ${existing_name}=    Get Created Station Name    ${ours}[-1]
    ${uniq}=    Get Time    epoch
    ${uniq_code}=    Evaluate    'DUP' + str(${uniq})[-6:]

    Login To Portal
    Navigate To Charging Station List
    Click Create New Charging Station
    Verify Charging Station Form Loaded

    # Same name as an existing station, new unique station code: only the name is duplicated
    Fill Complete Charging Station Form With Valid Data
    ...    cpo=${DEFAULT_CPO_NAME}
    ...    register_as=Community
    ...    electricity_line=LT
    ...    station_name=${existing_name}
    ...    station_code=${uniq_code}
    ...    site_code=324234
    ...    contact_person=amit sheoran
    ...    designation=sr software engineer
    ...    contact_number=8824444866
    ...    email=amit.sheoran@electreefi.com
    ...    country=India
    ...    state=Haryana
    ...    city=Gurgaon
    ...    location_type=ON_STREET
    ...    address=121 Sector 5 Gurgaon
    ...    zone=East
    ...    postal_code=333031
    ...    latitude=28.63113278214399
    ...    longitude=77.36426388
    ...    open_time=00:01
    ...    close_time=23:59
    ...    description=Duplicate check station

    Capture Page Screenshot              tc05_duplicate_form.png
    Submit Charging Station Form
    ${rejected}=    Run Keyword And Return Status    Verify Duplicate Station Alert
    IF    not ${rejected}
        # The CMS saved the duplicate: record it so cleanup can delete it, then report the defect
        ${dup_saved}=    Run Keyword And Return Status    Record Created Station    ${existing_name}
        Capture Page Screenshot    tc05_duplicate_accepted.png
        Fail    DEFECT: the CMS accepted a second station named '${existing_name}' (duplicate name not rejected). Recorded for cleanup: ${dup_saved}
    END
    Log To Console                       \n[PASS] TC05: Duplicate station rejection verified for '${existing_name}'.

TC06: Cancel Charging Station Creation (Cancel / Navigation)
    [Documentation]    Verify that clicking Cancel returns user to the Station Management listing without saving.
    [Tags]             Regression    charging_station    crud    cancel    p2    severity_medium
    Set Selenium Speed                   0.2s

    Login To Portal
    Navigate To Charging Station List
    Click Create New Charging Station
    Verify Charging Station Form Loaded

    Set Input Field Value                ${STATION_NAME_INPUT}    Cancelled Station Draft
    Capture Page Screenshot              tc06_cancel_before_click.png

    Cancel Charging Station Form
    Capture Page Screenshot              tc06_returned_to_list.png
    Location Should Contain              ChargingStation
    Log To Console                       \n[PASS] TC06: Cancel station creation returned to listing successfully.

TC07: View Existing Charging Station From List (CRUD - Read)
    [Documentation]    Verify clicking View link on an existing station in the data grid opens station details.
    [Tags]             Smoke    Critical    Regression    charging_station    crud    read    p1    severity_high
    Set Selenium Speed                   0.2s

    Login To Portal
    Navigate To Charging Station List
    Capture Page Screenshot              tc07_station_grid.png

    Click View Station On First Record
    Log To Console                       \n[PASS] TC07: View station record verified from grid.

TC08: Load Charging Station Edit Form And Verify Configuration Tabs (CRUD - Update)
    [Documentation]    Verify opening edit form on an existing station loads all 12 configuration tabs (Chargers, Price, Settings, etc.).
    [Tags]             Critical    Regression    charging_station    crud    update    p1    severity_high
    Set Selenium Speed                   0.2s

    Login To Portal
    Navigate To Charging Station List
    Click Edit Station On First Record
    Log To Console                       \n[PASS] TC08: Charging Station edit form with configuration tabs verified.
