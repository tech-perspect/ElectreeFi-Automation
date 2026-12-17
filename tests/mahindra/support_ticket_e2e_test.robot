*** Settings ***
Documentation    E2E Support Ticket: Charge_IN CMS web <-> Charge_IN Android app, on ONE customer account.
...              The account is the one logged in on the connected phone (its mobile is read from the app's
...              More screen); the CMS creates / updates tickets for that mobile and the app must show the
...              same ticket and status, and a ticket raised in the app must show in the CMS.
...              Ticket A (001-005): created in the CMS -> listed in the app -> status / SLA pause / resume /
...              resolve done in the CMS -> each checked in the app.
...              Ticket B (006-013): raised in the app -> checked in the CMS -> assign / Waiting for Client
...              Response / Pending at Charger Support / Pending at CPO / SLA pause / resume / resolve done
...              in the CMS -> each checked in the app.
...              Both tickets say 'This is testing ticket, Please avoid!' and are logged in
...              results/created_support_tickets.txt. A case that needs a ticket from an earlier case SKIPS
...              with that reason when it is missing.
...              Needs: the phone on adb with the app logged in, and a headed browser: the Charge_IN login has
...              Google reCAPTCHA, tick it once by hand (headless runs are reported BLOCKED / SKIPPED).
...
...              Run:  robot --variable CLIENT:chargein --variable HEADLESS:false --outputdir results\\support_e2e tests\\chargein\\support_ticket_e2e_test.robot
Library          Collections
Library          OperatingSystem
Library          SeleniumLibrary
Library          ../../resources/ChargeInAppSupport.py
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/support_ticket_page.robot
Resource         ../../config/test_config.robot
Suite Setup      Prepare App And CMS
Suite Teardown   Close Application Browser

*** Variables ***
# CMS-side ticket data on Charge_IN staging (override with --variable NAME:value)
${TICKET_RELATED_TO}      1
${TICKET_TYPE}            Complaint
${TICKET_CATEGORY}        Charger
${TICKET_SUB_CATEGORY}    Others
${TICKET_PRIORITY}        Low
${TICKET_SOURCE}          Incoming Call
${TICKET_STATION}         Testing station one
${TICKET_DESCRIPTION}     This is testing ticket, Please avoid!
${STATUS_COMMENT}         This Is Testing Ticket, Please Avoid.
${SLA_REASON}             This is testing ticket, Please avoid!
${WAITING_STATUS}         Waiting for Client Response
${PAUSE_MINUTES}          30
${RESOLVE_WAIT}           90s
# App-side ticket data (Raise A Complaint)
${APP_CATEGORY_TYPE}      Complaint
${APP_CATEGORY}           Charger
${APP_SUB_CATEGORY}       Others
${APP_STATION_QUERY}      Testing station one
${APP_REMARKS}            This is testing ticket, Please avoid!
# Filled during the run (or passed in to re-run later cases on existing test tickets)
${APP_MOBILE}             ${EMPTY}
${CMS_TICKET}             ${EMPTY}
${APP_TICKET}             ${EMPTY}
${SLA_PAUSED}             ${FALSE}
${APP_SLA_PAUSED}         ${FALSE}
${CMS_TICKET_IN_APP}      ${FALSE}
${LEDGER}                 ${CURDIR}/../../results/created_support_tickets.txt

*** Test Cases ***
E2E_SUPPORT_001: CMS creates a ticket for the app user and the app lists it
    [Tags]    Smoke    Critical    Regression    P1    e2e    support_ticket    cms_to_app    create
    Open Support Requests From Side Menu
    ${row}=    Search Customer By Mobile    ${APP_MOBILE}    ${TICKET_RELATED_TO}
    Should Contain    ${row}    ${APP_MOBILE}[-3:]    msg=CMS customer row is not the app user ${APP_MOBILE}: ${row}
    Click Visible Element    ${ST_CREATE_TICKET_BUTTON}
    Fill Create Ticket Form    ${TICKET_TYPE}    ${TICKET_CATEGORY}    ${TICKET_SUB_CATEGORY}    ${TICKET_PRIORITY}
    ...    ${TICKET_SOURCE}    ${TICKET_STATION}    ${TICKET_DESCRIPTION}
    ${no}=    Save Ticket And Get Number
    Set Suite Variable    ${CMS_TICKET}    ${no}
    Record Test Ticket    ${no}    CMS
    ${card}=    App Ticket Should Be Listed    ${no}    Open    wait_seconds=90
    Set Suite Variable    ${CMS_TICKET_IN_APP}    ${TRUE}
    Should Contain    ${card}[remark]    ${TICKET_DESCRIPTION}[:20]    msg=App card for ticket ${no} shows '${card}[remark]', not the CMS description.
    ${detail}=    App Get Ticket Detail    ${no}    Open
    ${cms_status}=    Get CMS Ticket Status    ${no}
    Statuses Should Match    ${no}    ${cms_status}    ${detail}[status]

E2E_SUPPORT_002: CMS status change to Waiting for Client Response shows in the app
    [Tags]    Regression    P1    e2e    support_ticket    cms_to_app    status
    Skip If No Ticket    ${CMS_TICKET}    E2E_SUPPORT_001
    Set Ticket Status In CMS    ${CMS_TICKET}    ${WAITING_STATUS}    ${STATUS_COMMENT}
    ${cms_status}=    Get CMS Ticket Status    ${CMS_TICKET}
    Should Be Equal As Strings    ${cms_status}    ${WAITING_STATUS}    ignore_case=True    msg=CMS Tracker shows '${cms_status}' after setting '${WAITING_STATUS}'.
    Fail If CMS Ticket Not In App
    App Ticket Status Should Be    ${CMS_TICKET}    ${WAITING_STATUS}    Open    wait_seconds=90

E2E_SUPPORT_003: CMS pauses the ticket SLA and the app shows the same status
    [Tags]    Regression    P2    e2e    support_ticket    cms_to_app    sla
    Skip If No Ticket    ${CMS_TICKET}    E2E_SUPPORT_001
    Open Ticket Tracker    ${CMS_TICKET}
    Pause Ticket SLA    ${PAUSE_MINUTES}    ${SLA_REASON}
    Expect Alert And Click Ok    Ticket paused successfully    timeout=20s
    Open Ticket Tracker    ${CMS_TICKET}
    Wait Until Element Is Visible    ${ST_RESUME_OPEN}    timeout=20s
    ...    error=SLA pause reported success but no 'Resume Ticket' button is shown on ticket ${CMS_TICKET}.
    Set Suite Variable    ${SLA_PAUSED}    ${TRUE}
    ${cms_status}=    Get CMS Ticket Status    ${CMS_TICKET}
    Fail If CMS Ticket Not In App
    ${app}=    App Get Ticket Detail    ${CMS_TICKET}    Open
    Statuses Should Match    ${CMS_TICKET}    ${cms_status}    ${app}[status]

E2E_SUPPORT_004: CMS resumes the ticket SLA and the app shows the same status
    [Tags]    Regression    P2    e2e    support_ticket    cms_to_app    sla
    Skip If No Ticket    ${CMS_TICKET}    E2E_SUPPORT_001
    Skip If    not ${SLA_PAUSED}    Needs the SLA paused by E2E_SUPPORT_003 on ticket ${CMS_TICKET}, which did not happen in this run.
    Open Ticket Tracker    ${CMS_TICKET}
    Resume Ticket SLA    ${SLA_REASON}
    Expect Alert And Click Ok    Ticket resumed successfully    timeout=20s
    Open Ticket Tracker    ${CMS_TICKET}
    Wait Until Element Is Visible    ${ST_PAUSE_OPEN}    timeout=20s
    ...    error=SLA resume reported success but no 'Pause Ticket' button is shown on ticket ${CMS_TICKET}.
    ${cms_status}=    Get CMS Ticket Status    ${CMS_TICKET}
    Fail If CMS Ticket Not In App
    ${app}=    App Get Ticket Detail    ${CMS_TICKET}    Open
    Statuses Should Match    ${CMS_TICKET}    ${cms_status}    ${app}[status]

E2E_SUPPORT_005: CMS resolves the ticket and the app moves it to Closed
    [Tags]    Smoke    Regression    P1    e2e    support_ticket    cms_to_app    resolve
    Skip If No Ticket    ${CMS_TICKET}    E2E_SUPPORT_001
    Log To Console    \n[SUPPORT] Waiting ${RESOLVE_WAIT} before resolving (as in the manual flow)...
    Sleep    ${RESOLVE_WAIT}
    Set Ticket Status In CMS    ${CMS_TICKET}    Resolved    ${STATUS_COMMENT}
    Navigate To Direct Route    /Support/AssistanceNew/Index
    Wait Until Page Contains Element    ${ST_TILES}    timeout=${DEFAULT_TIMEOUT}
    Ticket Should Be Listed Under Tile    Resolved    ${CMS_TICKET}
    Fail If CMS Ticket Not In App
    App Ticket Should Be Listed    ${CMS_TICKET}    Closed    wait_seconds=90
    ${app}=    App Get Ticket Detail    ${CMS_TICKET}    Closed
    Should Be Equal As Strings    ${app}[status]    Resolved    ignore_case=True    msg=App shows ticket ${CMS_TICKET} under Closed with status '${app}[status]', CMS says Resolved.
    App Ticket Should Not Be Listed    ${CMS_TICKET}    Open

E2E_SUPPORT_006: App raises a complaint and the CMS shows the same ticket
    [Tags]    Smoke    Critical    Regression    P1    e2e    support_ticket    app_to_cms    create
    ${no}=    App Raise Complaint    ${APP_CATEGORY_TYPE}    ${APP_CATEGORY}    ${APP_SUB_CATEGORY}
    ...    ${APP_STATION_QUERY}    ${APP_REMARKS}
    Set Suite Variable    ${APP_TICKET}    ${no}
    Record Test Ticket    ${no}    APP
    ${row}=    Get Dashboard Row For Ticket    ${no}
    Log To Console    \n[CMS] Row for app ticket ${no}: ${row}
    Should Not Be Empty    ${row}    msg=Ticket ${no} raised in the app is not in the CMS Support Requests list.
    Should Contain    ${row}    App Initiated    msg=CMS row for app ticket ${no} does not say 'App Initiated': ${row}
    Should Contain    ${row}    ${APP_CATEGORY}    msg=CMS row for app ticket ${no} does not show category ${APP_CATEGORY}: ${row}
    Open Ticket Tracker    ${no}
    ${cms_status}=    Get CMS Ticket Status    ${no}
    ${app}=    App Get Ticket Detail    ${no}    Open
    Statuses Should Match    ${no}    ${cms_status}    ${app}[status]

E2E_SUPPORT_007: CMS assigns the app-raised ticket and the app shows In Progress
    [Tags]    Regression    P1    e2e    support_ticket    app_to_cms    assign
    Skip If No Ticket    ${APP_TICKET}    E2E_SUPPORT_006
    Open Ticket Tracker    ${APP_TICKET}
    ${assigned}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${ST_CHANGE_STATUS}    timeout=10s
    IF    ${assigned}
        Log To Console    \n[CMS] Ticket ${APP_TICKET} is already assigned (re-run): checking its current status only.
    ELSE
        Assign Ticket In CMS    ${APP_TICKET}    ${CMS_ASSIGNEE}
    END
    ${cms_status}=    Get CMS Ticket Status    ${APP_TICKET}
    Log To Console    \n[CMS] Ticket ${APP_TICKET} after assignment: '${cms_status}'
    App Status Should Match CMS    ${APP_TICKET}    ${cms_status}

E2E_SUPPORT_008: CMS sets the app-raised ticket to Waiting for Client Response and the app shows it
    [Tags]    Regression    P1    e2e    support_ticket    app_to_cms    status
    Skip If No Ticket    ${APP_TICKET}    E2E_SUPPORT_006
    CMS Status Change Shows In App    ${APP_TICKET}    ${WAITING_STATUS}

E2E_SUPPORT_009: CMS sets the app-raised ticket to Pending at Charger Support and the app shows it
    [Tags]    Regression    P2    e2e    support_ticket    app_to_cms    status
    Skip If No Ticket    ${APP_TICKET}    E2E_SUPPORT_006
    CMS Status Change Shows In App    ${APP_TICKET}    Pending at Charger Support

E2E_SUPPORT_010: CMS sets the app-raised ticket to Pending at CPO and the app shows it
    [Tags]    Regression    P2    e2e    support_ticket    app_to_cms    status
    Skip If No Ticket    ${APP_TICKET}    E2E_SUPPORT_006
    CMS Status Change Shows In App    ${APP_TICKET}    Pending at CPO

E2E_SUPPORT_011: CMS pauses the SLA of the app-raised ticket and the app shows the same status
    [Tags]    Regression    P2    e2e    support_ticket    app_to_cms    sla
    Skip If No Ticket    ${APP_TICKET}    E2E_SUPPORT_006
    Open Ticket Tracker    ${APP_TICKET}
    Pause Ticket SLA    ${PAUSE_MINUTES}    ${SLA_REASON}
    Expect Alert And Click Ok    Ticket paused successfully    timeout=20s
    Open Ticket Tracker    ${APP_TICKET}
    Wait Until Element Is Visible    ${ST_RESUME_OPEN}    timeout=20s
    ...    error=SLA pause reported success but no 'Resume Ticket' button is shown on ticket ${APP_TICKET}.
    Set Suite Variable    ${APP_SLA_PAUSED}    ${TRUE}
    ${cms_status}=    Get CMS Ticket Status    ${APP_TICKET}
    App Status Should Match CMS    ${APP_TICKET}    ${cms_status}

E2E_SUPPORT_012: CMS resumes the SLA of the app-raised ticket and the app shows the same status
    [Tags]    Regression    P2    e2e    support_ticket    app_to_cms    sla
    Skip If No Ticket    ${APP_TICKET}    E2E_SUPPORT_006
    Skip If    not ${APP_SLA_PAUSED}    Needs the SLA paused by E2E_SUPPORT_011 on ticket ${APP_TICKET}, which did not happen in this run.
    Open Ticket Tracker    ${APP_TICKET}
    Resume Ticket SLA    ${SLA_REASON}
    Expect Alert And Click Ok    Ticket resumed successfully    timeout=20s
    Open Ticket Tracker    ${APP_TICKET}
    Wait Until Element Is Visible    ${ST_PAUSE_OPEN}    timeout=20s
    ...    error=SLA resume reported success but no 'Pause Ticket' button is shown on ticket ${APP_TICKET}.
    ${cms_status}=    Get CMS Ticket Status    ${APP_TICKET}
    App Status Should Match CMS    ${APP_TICKET}    ${cms_status}

E2E_SUPPORT_013: CMS resolves the app-raised ticket and the app moves it to Closed
    [Tags]    Smoke    Critical    Regression    P1    e2e    support_ticket    app_to_cms    resolve
    Skip If No Ticket    ${APP_TICKET}    E2E_SUPPORT_006
    Set Ticket Status In CMS    ${APP_TICKET}    Resolved    ${STATUS_COMMENT}
    App Ticket Should Be Listed    ${APP_TICKET}    Closed    wait_seconds=90
    ${app}=    App Get Ticket Detail    ${APP_TICKET}    Closed
    Should Be Equal As Strings    ${app}[status]    Resolved    ignore_case=True    msg=App shows ticket ${APP_TICKET} under Closed with status '${app}[status]', CMS says Resolved.

*** Keywords ***
Prepare App And CMS
    ${mobile}=    App Connect Device
    IF    '''${APP_MOBILE}''' != '' and '''${APP_MOBILE}''' != '''${mobile}'''
        Fail    The app is logged in as ${mobile}, but APP_MOBILE was set to ${APP_MOBILE}.
    END
    Set Suite Variable    ${APP_MOBILE}    ${mobile}
    Login To Portal

Skip If No Ticket
    [Arguments]    ${ticket}    ${case}
    Skip If    '''${ticket}''' == ''    Needs the test ticket from ${case}, which was not created in this run.

Record Test Ticket
    [Arguments]    ${no}    ${side}
    ${ts}=    Evaluate    __import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    Append To File    ${LEDGER}    ${ts}\t${CLIENT}\t${no}\t${APP_MOBILE}\tcreated in ${side}\t${TICKET_DESCRIPTION}\n
    Log To Console    \n[SUPPORT] Test ticket ${no} created in the ${side} for ${APP_MOBILE}

Statuses Should Match
    [Arguments]    ${ticket}    ${cms_status}    ${app_status}
    [Documentation]    The app must show the status the CMS shows (case and spacing ignored).
    ${a}=    Evaluate    ''.join(str($cms_status).split()).lower()
    ${b}=    Evaluate    ''.join(str($app_status).split()).lower()
    Log To Console    \n[E2E] Ticket ${ticket}: CMS '${cms_status}' / app '${app_status}'
    Should Be Equal    ${a}    ${b}    msg=Ticket ${ticket}: the CMS shows '${cms_status}' but the app shows '${app_status}'.

CMS Status Change Shows In App
    [Arguments]    ${ticket}    ${status}
    [Documentation]    Sets status on the ticket in the CMS, checks the CMS Tracker shows it, then the app must
    ...                show the same status for the ticket under Open.
    Set Ticket Status In CMS    ${ticket}    ${status}    ${STATUS_COMMENT}
    ${cms_status}=    Get CMS Ticket Status    ${ticket}
    Should Be Equal As Strings    ${cms_status}    ${status}    ignore_case=True    msg=CMS Tracker shows '${cms_status}' after setting '${status}' on ticket ${ticket}.
    App Ticket Status Should Be    ${ticket}    ${status}    Open    wait_seconds=90

App Status Should Match CMS
    [Arguments]    ${ticket}    ${cms_status}
    [Documentation]    Waits (like the other app checks) for the ticket to be listed under Open, then compares statuses.
    App Ticket Should Be Listed    ${ticket}    Open    wait_seconds=90
    ${app}=    App Get Ticket Detail    ${ticket}    Open
    Statuses Should Match    ${ticket}    ${cms_status}    ${app}[status]

Fail If CMS Ticket Not In App
    [Documentation]    The CMS action above was done; the app part cannot be checked when the ticket never reached the app.
    IF    not ${CMS_TICKET_IN_APP}
        Fail    CMS action done on ticket ${CMS_TICKET}, but this ticket never appeared in the app for ${APP_MOBILE} (see E2E_SUPPORT_001), so the app cannot show the change.
    END
