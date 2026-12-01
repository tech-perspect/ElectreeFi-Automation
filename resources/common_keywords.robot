*** Settings ***
Documentation    Shared reusable browser management and helper keywords.
Library          SeleniumLibrary
Library          browser_options.py
Resource         ../config/test_config.robot

*** Keywords ***
Open Application Browser
    [Arguments]    ${url}=${BASE_URL}    ${browser}=${BROWSER}    ${headless}=${HEADLESS}
    [Documentation]    Opens the browser with standard options and navigates to the given URL.
    Verify Suite Belongs To Client
    ${options}=    Get Browser Options    browser=${browser}    headless=${headless}
    Open Browser   ${url}                 ${browser}            options=${options}
    ${is_h}=       Evaluate    str($headless).lower() in ['true', '1', 'yes']
    IF    not ${is_h}
        Maximize Browser Window
    END
    Set Selenium Timeout         ${DEFAULT_TIMEOUT}
    Set Selenium Implicit Wait   ${IMPLICIT_WAIT}

Close Application Browser
    [Documentation]    Captures final state screenshot if browser is open, then closes all opened browser instances.
    Run Keyword And Ignore Error    Capture Test Evidence Screenshot    final_state
    Close All Browsers

Capture Test Evidence Screenshot
    [Arguments]    ${label}=step_evidence
    [Documentation]    Captures a timestamped screenshot for Pass or Fail evidence without failing if browser is closed.
    ${ts}=    Evaluate    __import__('datetime').datetime.now().strftime('%H%M%S_%f')[:10]
    ${safe}=  Evaluate    __import__('re').sub(r'[^A-Za-z0-9_-]+', '_', str($label))[:40]
    Run Keyword And Ignore Error    Capture Page Screenshot    evidence_${safe}_${ts}.png

Navigate Via Sidebar Menu
    [Arguments]    ${super_parent_id}    ${child_id}
    [Documentation]    Expands the sidebar parent accordion if collapsed and clicks the target sub-menu item.
    Wait Until Page Contains Element    id:${super_parent_id}    timeout=${DEFAULT_TIMEOUT}
    # Scroll super parent into view and click
    Execute Javascript    var p = document.getElementById('${super_parent_id}'); if(p) { p.scrollIntoView({block: 'center'}); p.click(); }
    Sleep    0.5s
    Wait Until Page Contains Element    id:${child_id}    timeout=${DEFAULT_TIMEOUT}
    Execute Javascript    var c = document.getElementById('${child_id}'); if(c) { c.scrollIntoView({block: 'center'}); c.click(); }
    Sleep    1s

Navigate To Direct Route
    [Arguments]    ${route_path}
    [Documentation]    Navigates directly to a module route URL on the current client's portal.
    ${target_url}=    Set Variable    ${BASE_HOST}${route_path}
    Go To    ${target_url}
    Sleep    1s

Verify Suite Belongs To Client
    [Documentation]    Stops a suite in tests/<client>/ from running against another client's portal
    ...                (e.g. tests/chargein run without --variable CLIENT:chargein).
    ${match}=    Evaluate    __import__('re').search(r'[\\\\/]tests[\\\\/]([^\\\\/]+)[\\\\/]', $SUITE_SOURCE or '')
    IF    $match
        ${folder}=    Evaluate    $match.group(1).lower()
        ${c_norm}=    Evaluate    'chargein' if str($CLIENT).lower() in ['chargein', 'mahindra', 'mm', 'm&m'] else ('evuat' if str($CLIENT).lower() in ['evuat', 'ev_uat', 'eks', 'eks_staging', 'emonitoring'] else str($CLIENT).lower())
        ${f_norm}=    Evaluate    'chargein' if str($folder).lower() in ['chargein', 'mahindra', 'mm', 'm&m'] else ('evuat' if str($folder).lower() in ['evuat', 'ev_uat', 'eks', 'eks_staging', 'emonitoring'] else str($folder).lower())
        Should Be Equal    ${f_norm}    ${c_norm}
        ...    msg=Suite is in tests/${folder} but CLIENT is '${CLIENT}'. Run it with --variable CLIENT:${folder}
        ...    values=False
    END
