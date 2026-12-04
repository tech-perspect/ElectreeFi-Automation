*** Settings ***
Documentation    End-to-End Chained Onboarding Suite for ElectreeFi Core CMS Charging Stations.
...              Executes the complete 11-step onboarding lifecycle:
...              Step 1: Station Creation (Mandatory fields, address & coordinates)
...              Step 2: Charger Creation (Modal popup, EXICOM Model, Booking config, OCPP 1.6)
...              Step 2B: Connector Configuration (Format, Type, Power Type, Amperage, Capacity)
...              Step 3: Price Configuration (Category, Pricing Type, Rate Draft)
...              Step 4: Station Settings (Booking Level, Quick Charge, Payment toggles)
...              Step 5: Load Management (Smart Load Management, Max Load Current kW)
...              Step 6: Upload Photos tab verification
...              Step 7: Staff Details tab verification
...              Step 8: Captive Permissions tab verification
...              Step 9: Site Layout tab verification
...              Step 10: Additional Details tab verification
...              Step 11: Audit History tab verification
Library          DateTime
Library          OperatingSystem
Library          SeleniumLibrary
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/charging_station_page.robot
Resource         ../../resources/pages/charger_page.robot
Resource         ../../config/test_config.robot
Test Teardown    Close Application Browser

*** Variables ***
${CHOSEN_MANUFACTURER}              EXICOM
${CHOSEN_MODEL}                     Type 7 12kW
${CHOSEN_COMM_CHANNEL}              LAN
${STATION_IDS}                      ${EMPTY}
${EXISTING_STATION_ID}              ${EMPTY}

*** Test Cases ***
TC01: Complete Chained Flow - Create Station And Add Charger (Positive)
    [Documentation]    Step 1 & Step 2: Creates a new station, extracts its dynamic ID from redirect, opens Chargers tab, and creates an operational charger.
    [Tags]             Smoke    Critical    Regression    onboarding    station    charger    chained    p1    severity_critical
    Set Selenium Speed                   0.2s

    ${timestamp}=                        Get Current Date    result_format=%H%M%S
    ${station_name}=                     Set Variable        Auto Chain Station ${timestamp}
    ${station_code}=                     Set Variable        CHN${timestamp}
    ${charger_code}=                     Set Variable        CHG${timestamp}
    ${serial_number}=                    Set Variable        SN${timestamp}

    # Step 1: Create Charging Station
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
    ...    site_code=888123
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
    ...    description=Chained Automated Onboarding Station for ElectreeFi

    Submit Charging Station Form
    Verify Charging Station Saved Successfully    Step 1 Station Creation    step1_station_record_saved_successfully.png
    ${station_id}=                       Record Created Station    ${station_name}
    Log To Console                       \n[STEP 1 COMPLETE] Created Station ID: ${station_id}

    # Step 2: Create Charger on this Station
    Navigate To Edit Station Chargers Tab
    Open Create Charger Popup Modal
    Capture Page Screenshot              tc01_charger_modal_opened.png

    Fill Charger Details Tab
    ...    charger_code=${charger_code}
    ...    manufacturer=${CHOSEN_MANUFACTURER}
    ...    model=${CHOSEN_MODEL}
    ...    comm_channel=${CHOSEN_COMM_CHANNEL}
    ...    serial_number=${serial_number}
    ...    booking_fee=0
    ...    convenience_fee=0
    ...    min_consumption=0
    ...    expiry_date=31/12/2028

    Fill Booking Configuration Tab
    ...    max_booking_time=60
    ...    reserved_time=15
    ...    free_time=5

    Fill OCPP Setting Tab                ocpp_version=OCPP 1.6
    Capture Page Screenshot              tc01_charger_form_filled.png

    Submit Charger Form
    Verify Charger Saved Successfully    Step 2 Charger Creation    step2_charger_record_saved_successfully.png
    Verify Charger Visible In Grid       ${charger_code}
    Log To Console                       \n[STEP 2 COMPLETE] Added Charger ${charger_code} to Station ${station_id}!

TC02: Complete Chained Flow - Configure Station Settings And Load Management (Positive)
    [Documentation]    Step 4 & Step 5: Opens station edit form, configures station settings, and sets load management limits.
    [Tags]             Regression    onboarding    station_settings    load_management    chained    p1    severity_high
    Set Selenium Speed                   0.2s

    ${timestamp}=                        Get Current Date    result_format=%H%M%S
    ${station_name}=                     Set Variable        Settings Station ${timestamp}
    ${station_code}=                     Set Variable        SET${timestamp}

    # Create Station first to obtain fresh station edit form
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
    ...    site_code=777234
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
    ...    latitude=28.65${timestamp}
    ...    longitude=77.34${timestamp}
    ...    open_time=00:01
    ...    close_time=23:59
    ...    description=Settings & Load Management Station for ElectreeFi

    Submit Charging Station Form
    Verify Charging Station Saved Successfully    Step 1 Station Creation    step1_station_record_saved_successfully.png
    ${station_id}=                       Record Created Station    ${station_name}

    # Step 4: Configure Station Settings
    Configure And Submit Station Settings    booking_level=1
    Log To Console                       \n[STEP 4 COMPLETE] Configured Station Settings for Station ${station_id}!

    # Step 5: Configure Load Management
    Configure And Submit Load Management     max_current=50
    Log To Console                       \n[STEP 5 COMPLETE] Configured Load Management (50 kW) for Station ${station_id}!

TC03: Create Charger On Existing Station (Positive - Standalone)
    [Documentation]    Step 2 Standalone: Direct charger creation on an existing station without creating a new station.
    ...                Accepts dynamic Station ID via ${EXISTING_STATION_ID} or automatically opens the first station in the grid.
    [Tags]             Regression    charger    standalone    p2    severity_medium
    Set Selenium Speed                   0.2s

    ${timestamp}=                        Get Current Date    result_format=%H%M%S
    ${charger_code}=                     Set Variable        CHM_${timestamp}
    ${serial_number}=                    Set Variable        SNM_${timestamp}

    Login To Portal
    IF    '''${EXISTING_STATION_ID}''' != '${EMPTY}'
        Go To                            ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${EXISTING_STATION_ID}
    ELSE
        Navigate To Charging Station List
        Click Edit Station On First Record
    END
    ${station_id}=                       Extract Station ID From Current URL
    Wait Until Page Contains Element     ${EDIT_TAB_CHARGERS}               timeout=${DEFAULT_TIMEOUT}

    Navigate To Edit Station Chargers Tab
    Open Create Charger Popup Modal
    Capture Page Screenshot              tc03_standalone_modal_opened.png

    Fill Charger Details Tab
    ...    charger_code=${charger_code}
    ...    manufacturer=${CHOSEN_MANUFACTURER}
    ...    model=${CHOSEN_MODEL}
    ...    comm_channel=${CHOSEN_COMM_CHANNEL}
    ...    serial_number=${serial_number}
    ...    booking_fee=0
    ...    convenience_fee=0
    ...    min_consumption=0
    ...    expiry_date=31/12/2028

    Fill Booking Configuration Tab
    ...    max_booking_time=60
    ...    reserved_time=15
    ...    free_time=5

    Fill OCPP Setting Tab                ocpp_version=OCPP 1.6

    Submit Charger Form
    Verify Charger Saved Successfully    Step 2 Charger Creation    step2_charger_record_saved_successfully.png
    Verify Charger Visible In Grid       ${charger_code}
    Log To Console                       \n[PASS] TC03: Charger ${charger_code} successfully added to Station ${station_id}!

TC04: Master End-to-End Onboarding - Complete 11 Steps Sequential Flow (Positive Chained)
    [Documentation]    Executes the entire 11-step onboarding lifecycle for a newly created station:
    ...                1. Station Creation (LT, Community, Valid address & coordinates)
    ...                2. Chargers (EXICOM Model, Booking config, OCPP 1.6)
    ...                2B. Connectors (CABLE, Type-2 AC, AC 3-Phase, 16A, 11kW)
    ...                3. Price Configuration (Per kWH, Fixed, Rate 15.00 Draft)
    ...                4. Station Settings (Booking Level, Quick Charge, Payment toggles)
    ...                5. Load Management (Smart Load Management, Max Current 50kW)
    ...                6. Upload Photos tab verification
    ...                7. Staff Details tab verification
    ...                8. Captive Permissions tab verification
    ...                9. Site Layout tab verification
    ...                10. Additional Details tab verification
    ...                11. Audit History tab verification
    [Tags]             Smoke    Critical    Regression    master    onboarding    complete    chained    p1    severity_critical
    Set Selenium Speed                   0.2s

    ${timestamp}=                        Get Current Date    result_format=%H%M%S
    ${station_name}=                     Set Variable        ElectreeFi Gurgaon Hub ${timestamp}
    ${station_code}=                     Set Variable        CIN${timestamp}
    ${charger_code}=                     Set Variable        PCS${timestamp}
    ${serial_number}=                    Set Variable        SNM${timestamp}

    # Step 1: Create Charging Station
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
    ...    site_code=999123
    ...    contact_person=amit sheoran
    ...    designation=sr software engineer
    ...    contact_number=8824444866
    ...    email=amit.sheoran@electreefi.com
    ...    country=India
    ...    state=Haryana
    ...    city=Gurgaon
    ...    location_type=ON_STREET
    ...    address=DLF Cyber City, Building 10, DLF Phase 2, Sector 24, Gurgaon
    ...    zone=East
    ...    postal_code=122002
    ...    latitude=28.49062385
    ...    longitude=77.08883492
    ...    open_time=00:01
    ...    close_time=23:59
    ...    description=Master 11-Step End-to-End Onboarding Station for Charge_IN Gurgaon

    Submit Charging Station Form
    Verify Charging Station Saved Successfully    Step 1 Station Creation    step1_station_record_saved_successfully.png
    ${station_id}=                       Record Created Station    ${station_name}
    Log To Console                       \n======================================================
    Log To Console                       [STEP 1 COMPLETE] Created Station ID: ${station_id}

    # Step 2: Create Charger
    Navigate To Edit Station Chargers Tab
    Open Create Charger Popup Modal

    Fill Charger Details Tab
    ...    charger_code=${charger_code}
    ...    manufacturer=${CHOSEN_MANUFACTURER}
    ...    model=${CHOSEN_MODEL}
    ...    comm_channel=${CHOSEN_COMM_CHANNEL}
    ...    serial_number=${serial_number}
    ...    booking_fee=0
    ...    convenience_fee=0
    ...    min_consumption=0
    ...    expiry_date=31/12/2028

    Fill Booking Configuration Tab
    ...    max_booking_time=60
    ...    reserved_time=15
    ...    free_time=5

    Fill OCPP Setting Tab                ocpp_version=OCPP 1.6

    Submit Charger Form
    Verify Charger Saved Successfully    Step 2 Charger Creation    step2_charger_record_saved_successfully.png
    Verify Charger Visible In Grid       ${charger_code}
    Log To Console                       [STEP 2 COMPLETE] Added Charger ${charger_code} to Station ${station_id}

    # Step 2B: Add Connector
    Add Connector For Charger
    ...    format_value=2
    ...    type_value=335
    ...    power_type_value=2
    ...    amperage=16
    ...    capacity_value=432
    Log To Console                       [STEP 2B COMPLETE] Added Type-2 AC Connector to Charger ${charger_code}

    # Step 3: Configure Price
    Configure And Submit Price Draft
    ...    category_value=1
    ...    type_value=1
    ...    price_per_kwh=15.00
    Log To Console                       [STEP 3 COMPLETE] Configured Price (Fixed 15.00/kWh) for Station ${station_id}

    # Step 4: Configure Station Settings
    Configure And Submit Station Settings    booking_level=1
    Log To Console                       [STEP 4 COMPLETE] Configured Station Settings for Station ${station_id}

    # Step 5: Configure Load Management
    Configure And Submit Load Management     max_current=50
    Log To Console                       [STEP 5 COMPLETE] Configured Load Management (50 kW) for Station ${station_id}

    # Step 6: Verify Upload Photos
    Verify Upload Photos Tab Loaded
    Log To Console                       [STEP 6 COMPLETE] Upload Photos Tab Verified

    # Step 7: Verify Staff Details
    Verify Staff Details Tab Loaded
    Log To Console                       [STEP 7 COMPLETE] Staff Details Tab Verified

    # Step 8: Verify Captive Permissions
    Verify Captive Permissions Tab Loaded
    Log To Console                       [STEP 8 COMPLETE] Captive Permissions Tab Verified

    # Step 9: Verify Site Layout
    Verify Site Layout Tab Loaded
    Log To Console                       [STEP 9 COMPLETE] Site Layout Tab Verified

    # Step 10: Verify Additional Details
    Verify Additional Details Tab Loaded
    Log To Console                       [STEP 10 COMPLETE] Additional Details Tab Verified

    # Step 11: Verify Audit History
    Verify Audit History Tab Loaded
    Log To Console                       [STEP 11 COMPLETE] Audit History Tab Verified
    Log To Console                       ======================================================
    Log To Console                       [SUCCESS] ALL 11 STEPS COMPLETED FOR STATION ${station_id}!

    # Save dynamic context for E2E downstream pipeline (OCPP Simulator & Mobile Appium)
    ${e2e_json}=                         Catenate    SEPARATOR=\n
    ...    {
    ...      "station_id": "${station_id}",
    ...      "station_name": "${station_name}",
    ...      "station_code": "${station_code}",
    ...      "charger_code": "${charger_code}",
    ...      "serial_number": "${serial_number}",
    ...      "city": "Gurgaon",
    ...      "address": "DLF Cyber City, Building 10, DLF Phase 2, Sector 24, Gurgaon",
    ...      "postal_code": "122002",
    ...      "latitude": "28.49062385",
    ...      "longitude": "77.08883492",
    ...      "created_at": "${timestamp}",
    ...      "step1_status": "PASSED"
    ...    }
    Create File                          ${CURDIR}/../../results/e2e_context.json    ${e2e_json}
    Log To Console                       [E2E CONTEXT SAVED] Saved Charger '${charger_code}' and Station '${station_name}' to ${CURDIR}/../../results/e2e_context.json

TC05: Standalone Step 2B - Add Connector To Charger On Existing Station
    [Documentation]    Step 2B Standalone: Adds a Type-2 AC connector to an existing charger on an existing station without creating a new station.
    [Tags]             Smoke    Critical    Regression    connector    standalone    p2    severity_medium
    Set Selenium Speed                   0.2s
    Login To Portal
    IF    '''${EXISTING_STATION_ID}''' != '${EMPTY}'
        Go To                            ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${EXISTING_STATION_ID}
    ELSE
        Navigate To Charging Station List
        Click Edit Station On First Record
    END
    ${station_id}=                       Extract Station ID From Current URL
    Navigate To Edit Station Chargers Tab
    Add Connector For Charger
    ...    format_value=2
    ...    type_value=335
    ...    power_type_value=2
    ...    amperage=16
    ...    capacity_value=432
    Log To Console                       \n[PASS] TC05: Added Connector to Charger on Station ${station_id}!

TC06: Standalone Step 3 - Configure Price On Existing Station
    [Documentation]    Step 3 Standalone: Configures pricing (Fixed 15.00/kWh) on an existing station without creating a new station.
    [Tags]             Smoke    Critical    Regression    price    standalone    p2    severity_medium
    Set Selenium Speed                   0.2s
    Login To Portal
    IF    '''${EXISTING_STATION_ID}''' != '${EMPTY}'
        Go To                            ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${EXISTING_STATION_ID}
    ELSE
        Navigate To Charging Station List
        Click Edit Station On First Record
    END
    ${station_id}=                       Extract Station ID From Current URL
    Switch To Edit Station Tab           ${EDIT_TAB_PRICE}
    Sleep                                2s
    ${needs_connectors}=                 Run Keyword And Return Status    Page Should Contain    Price can not be set for this
    IF    ${needs_connectors}
        Log To Console                   \n[INFO] Selected station ${station_id} lacks active charging point for price. Adding charger and connector...
        Navigate To Edit Station Chargers Tab
        Open Create Charger Popup Modal
        ${ts}=                           Get Current Date    result_format=%H%M%S
        Fill Charger Details Tab         charger_code=PCS${ts}    serial_number=SN${ts}
        Fill Booking Configuration Tab
        Fill OCPP Setting Tab            ocpp_version=OCPP 1.6
        Submit Charger Form
        Verify Charger Saved Successfully
        Add Connector For Charger
    END
    Configure And Submit Price Draft
    ...    category_value=1
    ...    type_value=1
    ...    price_per_kwh=15.00
    Log To Console                       \n[PASS] TC06: Configured Price on Station ${station_id}!

TC07: Standalone Step 4 - Configure Station Settings On Existing Station
    [Documentation]    Step 4 Standalone: Configures operational station settings (Booking Level, Quick Charge, Payment toggles) on an existing station without creating a new station.
    [Tags]             Regression    station_settings    standalone    p2    severity_medium
    Set Selenium Speed                   0.2s
    Login To Portal
    IF    '''${EXISTING_STATION_ID}''' != '${EMPTY}'
        Go To                            ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${EXISTING_STATION_ID}
    ELSE
        Navigate To Charging Station List
        Click Edit Station On First Record
    END
    ${station_id}=                       Extract Station ID From Current URL
    Configure And Submit Station Settings    booking_level=1
    Log To Console                       \n[PASS] TC07: Configured Station Settings on Station ${station_id}!

TC08: Standalone Step 5 - Configure Load Management On Existing Station
    [Documentation]    Step 5 Standalone: Configures smart load management limits (50 kW) on an existing station without creating a new station.
    [Tags]             Regression    load_management    standalone    p2    severity_medium
    Set Selenium Speed                   0.2s
    Login To Portal
    IF    '''${EXISTING_STATION_ID}''' != '${EMPTY}'
        Go To                            ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${EXISTING_STATION_ID}
    ELSE
        Navigate To Charging Station List
        Click Edit Station On First Record
    END
    Wait Until Page Contains Element     ${STATION_NAME_INPUT}    timeout=${DEFAULT_TIMEOUT}
    ${station_id}=                       Extract Station ID From Current URL
    Configure And Submit Load Management     max_current=50
    Log To Console                       \n[PASS] TC08: Configured Load Management on Station ${station_id}!

TC09: Standalone Steps 6 to 11 - Verify Information Tabs On Existing Station
    [Documentation]    Steps 6 through 11 Standalone: Verifies Upload Photos, Staff Details, Captive Permissions, Site Layout, Additional Details, and Audit History tabs on an existing station.
    [Tags]             Regression    tabs    verification    standalone    p2    severity_medium
    Set Selenium Speed                   0.2s
    Login To Portal
    IF    '''${EXISTING_STATION_ID}''' != '${EMPTY}'
        Go To                            ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=${EXISTING_STATION_ID}
    ELSE
        Navigate To Charging Station List
        Click Edit Station On First Record
    END
    ${station_id}=                       Extract Station ID From Current URL
    Verify Upload Photos Tab Loaded
    Verify Staff Details Tab Loaded
    Verify Captive Permissions Tab Loaded
    Verify Site Layout Tab Loaded
    Verify Additional Details Tab Loaded
    Verify Audit History Tab Loaded
    Log To Console                       \n[PASS] TC09: Verified Steps 6 to 11 on Station ${station_id}!

TC10: Delete Charging Station(s) By Station ID(s) (Dynamic Data Deletion)
    [Documentation]    Deletes specified station(s) by ID from the Station Configurator grid with mandatory confirmation comments.
    ...                Accepts single ID or comma-separated multiple IDs via variable ${STATION_IDS} (e.g. 300, 304, 399).
    [Tags]             Regression    delete    cleanup    station_deletion    p1    severity_high
    Set Selenium Speed                   0.2s
    # Only stations created by these tests (created-stations ledger) are ever deleted. ${STATION_IDS} narrows
    # the set; ids the automation did not create are refused. Empty = clean up every automation-created station.
    ${ids_to_delete}=                    Get Variable Value    ${STATION_IDS}    ${EMPTY}
    @{ours}=                             Get Created Station Ids
    ${n}=                                Get Length    ${ours}
    IF    ${n} == 0
        Skip                             No automation-created station to delete. Run a station creation test first.
    END
    Login To Portal
    ${deleted}=                          Delete Automation Created Stations    ${ids_to_delete}
    Log To Console                       \n[SUCCESS] TC10: Deleted automation-created station(s): ${deleted}
