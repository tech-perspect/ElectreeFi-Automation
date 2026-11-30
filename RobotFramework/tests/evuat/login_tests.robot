*** Settings ***
Documentation    Positive and Negative authentication test suite for EV_UAT Kubernetes Staging.
...              Validates LakshyaAdmin credentials, mandatory validations, and security responses.
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../config/test_config.robot
Test Setup       Navigate To Login Page
Test Teardown    Close Application Browser

*** Test Cases ***
TC01: Valid User Authentication (Positive)
    [Documentation]    Verify that user successfully logs into the staging portal.
    [Tags]             Smoke    Critical    Regression    p1    severity_critical    positive    evuat
    Enter Username                     ${LOGIN_USERNAME}
    Enter Password                     ${LOGIN_PASSWORD}
    Handle Captcha If Present
    Click Sign In Button
    Wait For OTP If Required
    Verify Login Successful
    Capture Page Screenshot            evuat_tc01_login_success.png
    Log To Console                     \n[PASS] TC01: User ${LOGIN_USERNAME} successfully authenticated into staging portal.

TC02: Login With Blank Username And Blank Password (Negative)
    [Documentation]    Verify that submitting empty fields triggers mandatory validation errors.
    [Tags]             Regression    p1    severity_high    negative    validation    evuat
    Click Sign In Button
    Verify Both Mandatory Errors Shown
    Verify User Remains On Login Page
    Capture Page Screenshot            evuat_tc02_empty_fields.png
    Log To Console                     \n[PASS] TC02: Mandatory validation triggered for blank fields.

TC03: Login With Valid Username And Blank Password (Negative)
    [Documentation]    Verify that submitting with missing password triggers password validation error.
    [Tags]             Regression    p1    severity_high    negative    validation    evuat
    Enter Username                     ${LOGIN_USERNAME}
    Click Sign In Button
    Verify Password Mandatory Error Shown
    Verify User Remains On Login Page
    Capture Page Screenshot            evuat_tc03_missing_password.png
    Log To Console                     \n[PASS] TC03: Password is Mandatory validation verified.

TC04: Login With Blank Username And Valid Password (Negative)
    [Documentation]    Verify that submitting with missing username triggers username validation error.
    [Tags]             Regression    p1    severity_high    negative    validation    evuat
    Enter Password                     ${LOGIN_PASSWORD}
    Click Sign In Button
    Verify Username Mandatory Error Shown
    Verify User Remains On Login Page
    Capture Page Screenshot            evuat_tc04_missing_username.png
    Log To Console                     \n[PASS] TC04: Login ID is Mandatory validation verified.

TC05: Login With Valid Username And Incorrect Password (Negative)
    [Documentation]    Verify that entering an incorrect password displays security alert popup.
    [Tags]             Regression    p1    severity_critical    negative    security    evuat
    Enter Username                     ${LOGIN_USERNAME}
    Enter Password                     WrongPassword@999
    Click Sign In Button
    Verify Incorrect Credentials Alert Shown
    Capture Page Screenshot            evuat_tc05_incorrect_password.png
    Dismiss Alert Modal
    Verify User Remains On Login Page
    Log To Console                     \n[PASS] TC05: Security alert displayed for incorrect password and dismissed.
