*** Settings ***
Documentation    Comprehensive Positive & Negative test suite for the portal Login module.
...              Covers Critical (S1) and High Priority (P1) test scenarios.
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../config/test_config.robot
Test Setup       Navigate To Login Page
Test Teardown    Close Application Browser

*** Test Cases ***
TC01: Valid User Authentication (Positive)
    [Documentation]    Verify that a user with valid credentials successfully logs into the system.
    [Tags]             Smoke    Critical    Regression    p1    severity_critical    positive
    Enter Username                     ${LOGIN_USERNAME}
    Enter Password                     ${LOGIN_PASSWORD}
    Wait For Manual Captcha And Sign In
    Wait For OTP If Required
    Verify Login Successful
    Capture Page Screenshot            login_tc01_valid_success.png
    Log To Console                     \n[PASS] TC01: Valid user authenticated and dashboard verified.

TC02: Login With Blank Username And Blank Password (Negative)
    [Documentation]    Verify that submitting empty fields triggers mandatory validation errors.
    [Tags]             Critical    Regression    p1    severity_high    negative    validation
    Click Sign In Button
    Verify Both Mandatory Errors Shown
    Verify User Remains On Login Page
    Capture Page Screenshot            login_tc02_empty_fields.png
    Log To Console                     \n[PASS] TC02: Mandatory validation triggered for blank fields.

TC03: Login With Valid Username And Blank Password (Negative)
    [Documentation]    Verify that submitting with missing password triggers password validation error.
    [Tags]             Regression    p1    severity_high    negative    validation
    Enter Username                     ${LOGIN_USERNAME}
    Click Sign In Button
    Verify Password Mandatory Error Shown
    Verify User Remains On Login Page
    Capture Page Screenshot            login_tc03_missing_password.png
    Log To Console                     \n[PASS] TC03: 'Password is Mandatory' validation verified.

TC04: Login With Blank Username And Valid Password (Negative)
    [Documentation]    Verify that submitting with missing username triggers username validation error.
    [Tags]             Regression    p1    severity_high    negative    validation
    Enter Password                     ${LOGIN_PASSWORD}
    Click Sign In Button
    Verify Username Mandatory Error Shown
    Verify User Remains On Login Page
    Capture Page Screenshot            login_tc04_missing_username.png
    Log To Console                     \n[PASS] TC04: 'Login ID is Mandatory' validation verified.

TC05: Login With Valid Username And Incorrect Password (Negative)
    [Documentation]    Verify that entering an incorrect password displays security alert popup.
    [Tags]             Regression    p1    severity_critical    negative    security
    Enter Username                     ${LOGIN_USERNAME}
    Enter Password                     WrongPassword@999
    Click Sign In Button
    Verify Incorrect Credentials Alert Shown
    Capture Page Screenshot            login_tc05_incorrect_password_alert.png
    Dismiss Alert Modal
    Verify User Remains On Login Page
    Log To Console                     \n[PASS] TC05: Security alert displayed for incorrect password and dismissed.

TC06: Login With Unregistered Username (Negative)
    [Documentation]    Verify that entering an unregistered username displays security alert popup.
    [Tags]             Regression    p1    severity_critical    negative    security
    Enter Username                     UnregisteredUser999
    Enter Password                     ${LOGIN_PASSWORD}
    Click Sign In Button
    Verify Incorrect Credentials Alert Shown
    Capture Page Screenshot            login_tc06_unregistered_user_alert.png
    Dismiss Alert Modal
    Verify User Remains On Login Page
    Log To Console                     \n[PASS] TC06: Security alert displayed for unregistered username.

TC07: Login With Whitespace Only In Fields (Negative)
    [Documentation]    Verify that entering whitespace-only inputs is rejected by whitespace validation.
    [Tags]             Regression    p2    severity_medium    negative    validation
    Enter Username                     ${SPACE}${SPACE}${SPACE}
    Enter Password                     ${SPACE}${SPACE}${SPACE}
    Click Sign In Button
    Verify Both Mandatory Errors Shown
    Verify User Remains On Login Page
    Capture Page Screenshot            login_tc07_whitespace_rejected.png
    Log To Console                     \n[PASS] TC07: Whitespace inputs properly rejected.

TC08: Password Masking And Visibility Toggle (Functional)
    [Documentation]    Verify that the password visibility eye icon toggles masking.
    [Tags]             Smoke    Regression    p2    severity_low    functional    ui
    Enter Password                     ${LOGIN_PASSWORD}
    ${initial_type}=                   Get Element Attribute    ${LOGIN_PASSWORD_INPUT}    type
    Toggle Password Visibility
    ${toggled_type}=                   Get Element Attribute    ${LOGIN_PASSWORD_INPUT}    type
    Should Not Be Equal                ${initial_type}          ${toggled_type}
    Capture Page Screenshot            login_tc08_password_toggled.png
    Toggle Password Visibility
    ${restored_type}=                  Get Element Attribute    ${LOGIN_PASSWORD_INPUT}    type
    Should Be Equal                    ${restored_type}         ${initial_type}
    Log To Console                     \n[PASS] TC08: Password masking and toggle functionality verified.
