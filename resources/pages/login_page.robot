*** Settings ***
Documentation    Page Object keywords for the portal Login page (same page for every client).
Library          SeleniumLibrary
Resource         ../../config/test_config.robot
Resource         ../locators/login_locators.robot
Resource         ../common_keywords.robot

*** Keywords ***
Navigate To Login Page
    [Documentation]    Navigates to the current client's login portal.
    Open Application Browser    url=${LOGIN_URL}
    Wait Until Page Contains Element    ${LOGIN_USERNAME_INPUT}    timeout=${DEFAULT_TIMEOUT}

Enter Username
    [Arguments]    ${username}
    [Documentation]    Clears and enters the username.
    Wait Until Page Contains Element    ${LOGIN_USERNAME_INPUT}    timeout=${DEFAULT_TIMEOUT}
    Clear Element Text                  ${LOGIN_USERNAME_INPUT}
    Input Text                          ${LOGIN_USERNAME_INPUT}    ${username}

Enter Password
    [Arguments]    ${password}
    [Documentation]    Clears and enters the password.
    Wait Until Page Contains Element    ${LOGIN_PASSWORD_INPUT}    timeout=${DEFAULT_TIMEOUT}
    Clear Element Text                  ${LOGIN_PASSWORD_INPUT}
    Input Text                          ${LOGIN_PASSWORD_INPUT}    ${password}

Click Sign In Button
    [Documentation]    Clicks the Sign In button if not already redirected away from login.
    ${cur_url}=    Get Location
    IF    'Account/Login' not in '''${cur_url}'''    RETURN
    Wait Until Page Contains Element    ${LOGIN_SIGN_IN_BUTTON}    timeout=10s
    Click Element                       ${LOGIN_SIGN_IN_BUTTON}
    Sleep    1s
    ${after_url}=    Get Location
    IF    'Account/Login' in '''${after_url}'''
        Execute Javascript    if (typeof UserLogin === 'function') { UserLogin(); } else { var btn = document.querySelector("input[value='Sign In']"); if (btn) btn.click(); }
    END

Handle Captcha If Present
    [Documentation]    Checks if reCAPTCHA is present on login form.
    ...                Waits up to 60 seconds for the user to tick reCAPTCHA and log in.
    ${captcha}=    Get Element Count    css:.g-recaptcha, iframe[src*='recaptcha'], div#recaptcha
    IF    ${captcha} > 0
        Log To Console    \n===================================================================
        Log To Console    ⏳ [MANUAL CAPTCHA WAIT] Google reCAPTCHA detected on login form!
        Log To Console    👉 PLEASE TICK reCAPTCHA & CLICK SIGN IN IN CHROME WINDOW NOW!
        Log To Console    ⏳ Waiting up to 60 seconds...
        Log To Console    ===================================================================
        FOR    ${i}    IN RANGE    60
            # 1. Check if user already submitted and navigated to dashboard
            ${cur_url}=    Get Location
            IF    'Account/Login' not in '''${cur_url}'''
                Log To Console    \n✅ [LOGGED IN] Redirected to: ${cur_url}
                BREAK
            END
            # 2. Check if reCAPTCHA response token is ready
            ${token}=    Execute Javascript    return (typeof grecaptcha !== 'undefined') ? grecaptcha.getResponse() : '';
            IF    '''${token}''' != ''
                Log To Console    \n✅ [CAPTCHA READY] reCAPTCHA verified! Submitting Sign In in 2 seconds...
                Sleep    2s
                ${cur_url_after}=    Get Location
                IF    'Account/Login' not in '''${cur_url_after}'''    BREAK
                Click Sign In Button
                Sleep    3s
                ${cur_url_final}=    Get Location
                IF    'Account/Login' not in '''${cur_url_final}'''    BREAK
            END
            Sleep    1s
        END
    END

Verify Login Successful
    [Documentation]    Verifies that the user dashboard has loaded successfully.
    Fail If Login Blocked By Captcha
    Wait Until Location Does Not Contain    Account/Login              timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element        xpath://*[contains(text(),'Charger Status') or contains(text(),'Charging') or contains(text(),'Dashboard') or contains(text(),'Live')]    timeout=${DEFAULT_TIMEOUT}

Fail If Login Blocked By Captcha
    [Documentation]    Checks if the server returned a Captcha error alert after clicking Sign In.
    ${alert_visible}=    Run Keyword And Return Status
    ...    Wait Until Page Contains Element    ${LOGIN_ALERT_MESSAGE}    timeout=3s
    IF    ${alert_visible}
        ${alert_txt}=    Get Text    ${LOGIN_ALERT_MESSAGE}
        IF    'Captcha' in '''${alert_txt}'''
            Fail    Mahindra (Charge_IN) login blocked: '${alert_txt}'. The reCAPTCHA was not verified before clicking Sign In.
        END
    END

Verify Username Mandatory Error Shown
    [Documentation]    Asserts that the 'Login ID is Mandatory.' validation error appears.
    Wait Until Element Is Visible       ${LOGIN_USERNAME_ERROR}    timeout=5s

Verify Password Mandatory Error Shown
    [Documentation]    Asserts that the 'Password is Mandatory.' validation error appears.
    Wait Until Element Is Visible       ${LOGIN_PASSWORD_ERROR}    timeout=5s

Verify Both Mandatory Errors Shown
    [Documentation]    Asserts that both username and password mandatory errors appear.
    Verify Username Mandatory Error Shown
    Verify Password Mandatory Error Shown

Verify Incorrect Credentials Alert Shown
    [Documentation]    Asserts that the modal alert for incorrect credentials appears.
    Fail If Login Blocked By Captcha
    Wait Until Page Contains Element    ${LOGIN_ALERT_MESSAGE}     timeout=10s
    Element Should Contain              ${LOGIN_ALERT_MESSAGE}     Incorrect loginId/Password

Dismiss Alert Modal
    [Documentation]    Clicks the 'Ok' button on the alert dialog.
    Wait Until Page Contains Element    ${LOGIN_ALERT_OK_BUTTON}   timeout=5s
    Click Element                       ${LOGIN_ALERT_OK_BUTTON}
    Wait Until Element Is Not Visible   ${LOGIN_ALERT_OK_BUTTON}   timeout=5s

Verify User Remains On Login Page
    [Documentation]    Verifies that the user was not authenticated and remains on the login page.
    Location Should Contain             Account/Login
    Page Should Contain Element         ${LOGIN_SIGN_IN_BUTTON}

Toggle Password Visibility
    [Documentation]    Clicks the password visibility eye icon.
    Wait Until Page Contains Element    ${PASSWORD_TOGGLE_BUTTON}  timeout=5s
    Click Element                       ${PASSWORD_TOGGLE_BUTTON}

Verify Password Field Type
    [Arguments]    ${expected_type}
    [Documentation]    Asserts the type attribute ('text' or 'password') of the password input.
    ${actual_type}=    Get Element Attribute    ${LOGIN_PASSWORD_INPUT}    type
    Should Be Equal    ${actual_type}           ${expected_type}

Wait For OTP If Required
    [Documentation]    Checks if 2FA / OTP verification is required on login.
    ...                Waits up to 30 seconds for the user to enter the OTP into the browser.
    ${is_2fa}=    Evaluate    str($TWO_FA).lower() in ['yes', 'true', '1']
    ${has_otp_field}=    Get Element Count    xpath://input[@id='OneTimePassword' or @id='txtOtp' or @name='OTP' or contains(@placeholder, 'OTP')] | //div[contains(@class, 'LoginOtpForm')]
    IF    ${is_2fa} or ${has_otp_field} > 0
        Log To Console    \n===================================================================
        Log To Console    🔐 [MANUAL 2FA WAIT] Two-Factor Authentication (OTP) required!
        Log To Console    👉 PLEASE ENTER YOUR RECEIVED OTP IN THE CHROME WINDOW NOW!
        Log To Console    ⏳ Waiting up to 30 seconds for OTP submission...
        Log To Console    ===================================================================
        FOR    ${i}    IN RANGE    30
            ${cur_url}=    Get Location
            IF    'Account/Login' not in '''${cur_url}'''
                Log To Console    \n✅ [OTP VERIFIED] Navigated to: ${cur_url}
                BREAK
            END
            Sleep    1s
        END
    END

Login To Portal
    [Arguments]    ${username}=${LOGIN_USERNAME}    ${password}=${LOGIN_PASSWORD}
    [Documentation]    Performs complete login sequence with provided credentials and verifies dashboard.
    Navigate To Login Page
    Enter Username    ${username}
    Enter Password    ${password}
    Handle Captcha If Present
    Click Sign In Button
    Wait For OTP If Required
    Verify Login Successful

# Older names kept so existing callers keep working
Navigate To ElectreeFi Login Page
    Navigate To Login Page

Login To ElectreeFi
    [Arguments]    ${username}=${LOGIN_USERNAME}    ${password}=${LOGIN_PASSWORD}
    Login To Portal    ${username}    ${password}
