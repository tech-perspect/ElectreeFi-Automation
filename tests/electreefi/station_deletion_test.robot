*** Settings ***
Documentation    Station Deletion & Test Data Cleanup Suite.
...              Enables deleting single or multiple charging stations by Station ID from the Station Configurator.
Library          DateTime
Library          SeleniumLibrary
Library          String
Library          Collections
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/charging_station_page.robot
Resource         ../../config/test_config.robot
Test Teardown    Close Application Browser

*** Variables ***
${STATION_IDS}    ${EMPTY}

*** Test Cases ***
TC01: Delete Charging Station(s) By Station ID(s) (Dynamic Data Deletion)
    [Documentation]    Deletes specified station(s) by ID from the Station Configurator grid with mandatory confirmation comments.
    ...                Accepts single ID or comma-separated multiple IDs via variable ${STATION_IDS} (e.g. 300, 304, 399).
    [Tags]             Smoke    Critical    Regression    delete    cleanup    station_deletion    p1    severity_high
    Set Selenium Speed                   0.2s
    # Only stations created by the automation (created-stations ledger) are deleted; other ids are refused.
    ${ids_to_delete}=                    Get Variable Value    ${STATION_IDS}    ${EMPTY}
    @{ours}=                             Get Created Station Ids
    ${n}=                                Get Length    ${ours}
    IF    ${n} == 0
        Skip                             No automation-created station to delete. Run a station creation test first.
    END
    Login To Portal
    ${deleted}=                          Delete Automation Created Stations    ${ids_to_delete}
    Log To Console                       \n[SUCCESS] Deleted automation-created station(s): ${deleted}
