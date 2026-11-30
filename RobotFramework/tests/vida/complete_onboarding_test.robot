*** Settings ***
Documentation    End-to-End Chained Onboarding Suite for VIDA Charging Stations.
...              Executes the complete flow:
...              Step 1: Station Creation (Mandatory fields & validation)
...              Step 2: Charger Creation (Modal popup, EXICOM Model, Booking config, OCPP)
...              Step 4: Station Settings (Quick charge, QR scan, Payment toggles, Booking level)
...              Step 5: Load Management (Smart Load Management toggle, Max Load kW)
Library          DateTime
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
    ...    description=Chained Automated Onboarding Station

    Submit Charging Station Form
    Verify Charging Station Saved Successfully
    ${station_id}=                       Extract Station ID From Current URL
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
    Verify Charger Saved Successfully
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
    ...    description=Settings & Load Management Station

    Submit Charging Station Form
    Verify Charging Station Saved Successfully
    ${station_id}=                       Extract Station ID From Current URL

    # Step 4: Configure Station Settings
    Configure And Submit Station Settings    booking_level=1
    Log To Console                       \n[STEP 4 COMPLETE] Configured Station Settings for Station ${station_id}!

    # Step 5: Configure Load Management
    Configure And Submit Load Management     max_current=50
    Log To Console                       \n[STEP 5 COMPLETE] Configured Load Management (50 kW) for Station ${station_id}!

TC03: Create Charger On Existing Station 552 (Positive - Standalone)
    [Documentation]    Step 2 Standalone: Direct charger creation on existing Station 552 without recreating station.
    [Tags]             Regression    charger    standalone    p2    severity_medium
    Set Selenium Speed                   0.2s

    ${timestamp}=                        Get Current Date    result_format=%H%M%S
    ${charger_code}=                     Set Variable        CH552_${timestamp}
    ${serial_number}=                    Set Variable        SN552_${timestamp}

    Login To Portal
    Go To                                ${BASE_HOST}/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm?chargingStationID=552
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
    Verify Charger Saved Successfully
    Verify Charger Visible In Grid       ${charger_code}
    Log To Console                       \n[PASS] TC03: Charger ${charger_code} successfully added to Station 552!

TC04: Master End-to-End Onboarding - Complete 11 Steps Sequential Flow (Positive Chained)
    [Documentation]    Executes the entire 11-step onboarding lifecycle for a newly created station:
    [Tags]             Smoke    Critical    Regression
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
    ${station_name}=                     Set Variable        Master Station ${timestamp}
    ${station_code}=                     Set Variable        MST${timestamp}
    ${charger_code}=                     Set Variable        CHM${timestamp}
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
    ...    address=Master Onboarding Hub 101 Sector 5
    ...    zone=East
    ...    postal_code=333031
    ...    latitude=28.45${timestamp}
    ...    longitude=77.02${timestamp}
    ...    open_time=00:01
    ...    close_time=23:59
    ...    description=Master 11-Step End-to-End Onboarding Station

    Submit Charging Station Form
    Verify Charging Station Saved Successfully    Step 1 Station Creation    step1_station_record_saved_successfully.png
    ${station_id}=                       Extract Station ID From Current URL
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

TC05: Delete Charging Station(s) By Station ID(s) (Dynamic Data Deletion)
    [Documentation]    Deletes specified station(s) by ID from the Station Configurator grid with mandatory confirmation comments.
    [Tags]             Smoke    Critical    Regression
    ...                Accepts single ID or comma-separated multiple IDs via variable ${STATION_IDS} (e.g. 300, 304, 399).
    [Tags]             Smoke    Critical    Regression    delete    cleanup    station_deletion    p1    severity_high
    Set Selenium Speed                   0.2s
    ${ids_to_delete}=                    Get Variable Value    ${STATION_IDS}    ${EMPTY}
    IF    '''${ids_to_delete}''' == '${EMPTY}'
        Log To Console                   \n[SKIP] No station IDs provided. Pass via --variable STATION_IDS:300,304,399
        Pass Execution                   No station IDs provided for deletion. Pass --variable STATION_IDS:<ids> to execute.
    END
    Login To Portal
    Delete Multiple Charging Stations By IDs    ${ids_to_delete}
    Log To Console                       \n[SUCCESS] TC05: Deletion of Station ID(s) ${ids_to_delete} completed!
