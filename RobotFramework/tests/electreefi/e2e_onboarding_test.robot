*** Settings ***
Documentation    Cross-Platform E2E Step 1: Master 11-Step Sequential Onboarding of a New Charging Station & Charger for ElectreeFi.
...              Executes the complete 11-step onboarding lifecycle with valid Gurgaon geographic & configuration data:
...              Step 1: Station Creation (Community, LT, Gurgaon, DLF Cyber City, 28.4906, 77.0888)
...              Step 2: Charger Creation (Modal popup, EXICOM Model, Booking config, OCPP 1.6)
...              Step 2B: Connector Configuration (Format: CABLE, Type: Type-2 AC, Power: AC 3-Phase, 16A, 11kW)
...              Step 3: Price Configuration (Category, Pricing Type: Fixed 15.00/kWh Draft)
...              Step 4: Station Settings (Booking Level, Quick Charge, Payment toggles)
...              Step 5: Load Management (Smart Load Management, Max Load Current 50kW)
...              Step 6: Upload Photos tab verification
...              Step 7: Staff Details tab verification
...              Step 8: Captive Permissions tab verification
...              Step 9: Site Layout tab verification
...              Step 10: Additional Details tab verification
...              Step 11: Audit History tab verification
...              Post-Action: Persists generated station_id, station_name, and charger_code to D:/ElectreeFi/e2e_context.json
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
${TARGET_CITY}                      ${EMPTY}

*** Test Cases ***
TC01: Master End-to-End Onboarding - Complete 11 Steps Sequential Flow (Positive Chained)
    [Documentation]    Step 1 of the Cross-Platform E2E Pipeline:
    [Tags]             Smoke    Critical    Regression
    ...                Executes the entire 11-step onboarding lifecycle for a newly created station in Gurgaon/India:
    ...                1. Station Creation (LT, Community, Valid dynamic address & coordinates)
    ...                2. Chargers (EXICOM Model, Booking config, OCPP 1.6)
    ...                2B. Connectors (CABLE, Type-2 AC, AC 3-Phase, 16A, 11kW)
    ...                3. Price Configuration (Per kWH, Fixed, Rate 15.00 Draft & Publish)
    ...                4. Station Settings (Booking Level, Quick Charge, Payment toggles)
    ...                5. Load Management (Smart Load Management, Max Current 50kW)
    ...                6. Upload Photos tab verification
    ...                7. Staff Details tab verification
    ...                8. Captive Permissions tab verification
    ...                9. Site Layout tab verification
    ...                10. Additional Details tab verification
    ...                11. Audit History tab verification
    [Tags]             Smoke    Critical    Regression    e2e    master    onboarding    complete    chained    p1    severity_critical
    Set Selenium Speed                   0.2s

    ${profile}=                          Evaluate    __import__('sys').path.append(r'D:/ElectreeFi/automation/resources') or __import__('indian_cities_data').get_random_station_profile('''${TARGET_CITY}''')
    ${station_name}=                     Set Variable        ${profile['station_name']}
    ${station_code}=                     Set Variable        ${profile['station_code']}
    ${charger_code}=                     Set Variable        ${profile['charger_code']}
    ${serial_number}=                    Set Variable        ${profile['serial_number']}
    ${city}=                             Set Variable        ${profile['city']}
    ${state}=                            Set Variable        ${profile['state']}
    ${country}=                          Set Variable        ${profile['country']}
    ${zone}=                             Set Variable        ${profile['zone']}
    ${address}=                          Set Variable        ${profile['address']}
    ${postal_code}=                      Set Variable        ${profile['postal_code']}
    ${latitude}=                         Set Variable        ${profile['latitude_str']}
    ${longitude}=                        Set Variable        ${profile['longitude_str']}
    ${timestamp}=                        Set Variable        ${profile['timestamp']}

    Log To Console                       \n[INFO] Generated Dynamic Profile: Station='${station_name}', Charger='${charger_code}', City='${city}', Coordinates=(${latitude}, ${longitude})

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
    ...    country=${country}
    ...    state=${state}
    ...    city=${city}
    ...    location_type=ON_STREET
    ...    address=${address}
    ...    zone=${zone}
    ...    postal_code=${postal_code}
    ...    latitude=${latitude}
    ...    longitude=${longitude}
    ...    open_time=00:01
    ...    close_time=23:59
    ...    description=Master 11-Step End-to-End Onboarding Station for ElectreeFi ${city}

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

    # Step 3: Configure Price & Publish
    Configure And Submit Price Draft
    ...    category_value=1
    ...    type_value=1
    ...    price_per_kwh=15.00
    Publish Price For Station
    Log To Console                       [STEP 3 COMPLETE] Configured & Published Price (Fixed 15.00/kWh) for Station ${station_id}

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

    # Save dynamic context for downstream steps (OCPP Simulator & Mobile Appium)
    ${e2e_json}=                         Catenate    SEPARATOR=\n
    ...    {
    ...      "station_id": "${station_id}",
    ...      "station_name": "${station_name}",
    ...      "station_code": "${station_code}",
    ...      "charger_code": "${charger_code}",
    ...      "serial_number": "${serial_number}",
    ...      "city": "${city}",
    ...      "address": "${address}",
    ...      "postal_code": "${postal_code}",
    ...      "latitude": "${latitude}",
    ...      "longitude": "${longitude}",
    ...      "created_at": "${timestamp}",
    ...      "step1_status": "PASSED"
    ...    }
    Create File                          D:/ElectreeFi/e2e_context.json    ${e2e_json}
    Log To Console                       [E2E CONTEXT SAVED] Saved Charger '${charger_code}' and Station '${station_name}' to D:/ElectreeFi/e2e_context.json
