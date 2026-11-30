*** Settings ***
Documentation    Basic smoke test suite to verify Robot Framework and libraries are operating properly.
Library          OperatingSystem
Library          String
Library          SeleniumLibrary

*** Test Cases ***
TC01: Verify Robot Framework Core Capabilities
    [Documentation]    Validates Robot Framework built-in string and math evaluations.
    [Tags]             Smoke    Critical    Regression    unit
    ${message}=        Set Variable    Robot Framework is ready
    Should Be Equal    ${message}      Robot Framework is ready
    ${sum}=            Evaluate        10 + 20
    Should Be Equal As Integers        ${sum}    30
    Log To Console     \n[PASS] Robot Framework Core execution verified successfully.

TC02: Verify SeleniumLibrary Loaded Successfully
    [Documentation]    Ensures SeleniumLibrary keywords are importable and reachable.
    [Tags]             Smoke    Critical    Regression    library
    ${timeout}=        Get Selenium Timeout
    Should Not Be Empty    ${timeout}
    Log To Console     \n[PASS] SeleniumLibrary is correctly registered with default timeout: ${timeout}.
