*** Settings ***
Documentation    Basic smoke test suite to verify Robot Framework and EV_UAT Kubernetes Staging connectivity.
Library          OperatingSystem
Library          String
Library          SeleniumLibrary
Resource         ../../config/test_config.robot
Resource         ../../resources/common_keywords.robot

*** Test Cases ***
TC01: Verify Robot Framework Core Capabilities
    [Documentation]    Validates Robot Framework built-in string and math evaluations.
    [Tags]             Smoke    Critical    Regression    unit    evuat
    ${message}=        Set Variable    Robot Framework is ready for EV_UAT
    Should Be Equal    ${message}      Robot Framework is ready for EV_UAT
    ${sum}=            Evaluate        50 + 50
    Should Be Equal As Integers        ${sum}    100
    Log To Console     \n[PASS] Robot Framework Core execution verified for EV_UAT.

TC02: Verify EV_UAT Staging Client Configuration
    [Documentation]    Validates that client variables are correctly resolved from clients.py.
    [Tags]             Smoke    Critical    Regression    config    evuat
    Should Be Equal    ${CLIENT}              evuat
    ${valid_url}=      Evaluate               'electreefi.com' in '''${LOGIN_URL}'''
    Should Be True     ${valid_url}           Invalid login URL configured: ${LOGIN_URL}
    Should Not Be Empty                       ${LOGIN_USERNAME}
    Log To Console     \n[PASS] EV_UAT Configuration verified: ${CLIENT} at ${LOGIN_URL} (User: ${LOGIN_USERNAME}).
