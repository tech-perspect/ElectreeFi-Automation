*** Settings ***
Documentation    E2E Support Ticket (CMS) - Charge_IN staging.
...              Catalog module 'Support Ticket (CMS)', cases E2E_SUPPORT_CMS_001 - 007, run in order on ONE
...              ticket that this suite creates (description 'This is testing ticket, Please avoid!').
...              Log in once in Suite Setup: the Charge_IN login has Google reCAPTCHA, so run it headed and tick
...              it by hand (headless runs are reported BLOCKED / SKIPPED, never failed or passed).
...              A case that needs the ticket from an earlier case SKIPS with that reason when it is missing.
...              Re-run 004-007 on an existing test ticket with:  --variable TICKET_NO:<number>
...
...              Run:  robot --variable CLIENT:chargein --variable HEADLESS:false --outputdir results\\support_ticket tests\\chargein\\support_ticket_test.robot
Library          Collections
Library          OperatingSystem
Library          SeleniumLibrary
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/support_ticket_page.robot
Resource         ../../config/test_config.robot
Suite Setup      Login To Portal
Suite Teardown   Close Application Browser

*** Variables ***
# Test data on Charge_IN staging (override any of them with --variable NAME:value)
${CUSTOMER_MOBILE}        8588934132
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
${PAUSE_MINUTES}          30
${RESOLVE_WAIT}           90s
${TICKET_NO}              ${EMPTY}
${SLA_PAUSED}             ${FALSE}
${LEDGER}                 ${CURDIR}/../../results/created_support_tickets.txt

*** Test Cases ***
E2E_SUPPORT_CMS_001: Navigate to Support Requests from the CMS side menu
    [Tags]    Smoke    Critical    Regression    P1    support_ticket    cms
    Open Support Requests From Side Menu
    ${tiles}=    Get Support Tile Counts
    Log To Console    \n[SUPPORT] Tiles: ${tiles}
    FOR    ${t}    IN    Open    In progress    Ticket Paused    Resolved    All
        Dictionary Should Contain Key    ${tiles}    ${t}    msg=Tile '${t}' is missing on the Support Requests dashboard (tiles: ${tiles})
    END
    Capture Test Evidence Screenshot    support_dashboard

E2E_SUPPORT_CMS_002: Search a customer by mobile number for ticket creation
    [Tags]    Regression    P1    support_ticket    cms
    Open Support Requests From Side Menu
    ${row}=    Search Customer By Mobile    ${CUSTOMER_MOBILE}    ${TICKET_RELATED_TO}
    Should Contain    ${row}    ${CUSTOMER_MOBILE}[-3:]    msg=Customer row does not show mobile ending ${CUSTOMER_MOBILE}[-3:]: ${row}
    Should Contain    ${row}    Create Ticket
    Capture Test Evidence Screenshot    customer_search

E2E_SUPPORT_CMS_003: Create a support ticket for a customer charger (Charger / Hardware Damage)
    [Tags]    Smoke    Critical    Regression    P1    support_ticket    cms    create
    Open Support Requests From Side Menu
    Search Customer By Mobile    ${CUSTOMER_MOBILE}    ${TICKET_RELATED_TO}
    Click Visible Element    ${ST_CREATE_TICKET_BUTTON}
    Fill Create Ticket Form    ${TICKET_TYPE}    ${TICKET_CATEGORY}    ${TICKET_SUB_CATEGORY}    ${TICKET_PRIORITY}
    ...    ${TICKET_SOURCE}    ${TICKET_STATION}    ${TICKET_DESCRIPTION}
    ${no}=    Save Ticket And Get Number
    Set Suite Variable    ${TICKET_NO}    ${no}
    ${ts}=    Evaluate    __import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    Append To File    ${LEDGER}    ${ts}\t${CLIENT}\t${no}\t${CUSTOMER_MOBILE}\t${TICKET_DESCRIPTION}\n
    Log To Console    \n[SUPPORT] Created test ticket ${no}
    Capture Test Evidence Screenshot    ticket_created_${no}

E2E_SUPPORT_CMS_004: Change ticket status to Waiting for Client Response
    [Tags]    Regression    P1    support_ticket    cms    status
    Skip If No Test Ticket
    Open Ticket Tracker    ${TICKET_NO}
    Change Ticket Status    Waiting for Client Response    ${STATUS_COMMENT}
    Expect Alert And Click Ok    Status saved successfully    timeout=20s
    Sleep    5s
    Open Ticket Tracker    ${TICKET_NO}
    Page Should Contain    Waiting for Client Response
    Capture Test Evidence Screenshot    status_waiting

E2E_SUPPORT_CMS_005: Pause ticket SLA for up to one hour with a reason
    [Tags]    Regression    P2    support_ticket    cms    sla
    Skip If No Test Ticket
    Open Ticket Tracker    ${TICKET_NO}
    Pause Ticket SLA    ${PAUSE_MINUTES}    ${SLA_REASON}
    Expect Alert And Click Ok    Ticket paused successfully    timeout=20s
    Sleep    5s
    Open Ticket Tracker    ${TICKET_NO}
    Wait Until Element Is Visible    ${ST_RESUME_OPEN}    timeout=20s
    ...    error=SLA pause reported success but no 'Resume Ticket' button is shown on ticket ${TICKET_NO}.
    Set Suite Variable    ${SLA_PAUSED}    ${TRUE}
    Capture Test Evidence Screenshot    sla_paused

E2E_SUPPORT_CMS_006: Resume a paused ticket SLA with a reason
    [Tags]    Regression    P2    support_ticket    cms    sla
    Skip If No Test Ticket
    Skip If    not ${SLA_PAUSED}    Needs the SLA paused by E2E_SUPPORT_CMS_005 on ticket ${TICKET_NO}, which did not happen in this run.
    Open Ticket Tracker    ${TICKET_NO}
    Resume Ticket SLA    ${SLA_REASON}
    Expect Alert And Click Ok    Ticket resumed successfully    timeout=20s
    Sleep    5s
    Open Ticket Tracker    ${TICKET_NO}
    Wait Until Element Is Visible    ${ST_PAUSE_OPEN}    timeout=20s
    ...    error=SLA resume reported success but no 'Pause Ticket' button is shown on ticket ${TICKET_NO}.
    Capture Test Evidence Screenshot    sla_resumed

E2E_SUPPORT_CMS_007: Resolve the ticket and verify it in the Resolved tile
    [Tags]    Smoke    Critical    Regression    P1    support_ticket    cms    status    resolve
    Skip If No Test Ticket
    Log To Console    \n[SUPPORT] Waiting ${RESOLVE_WAIT} before resolving (as in the manual flow)...
    Sleep    ${RESOLVE_WAIT}
    Open Ticket Tracker    ${TICKET_NO}
    Change Ticket Status    Resolved    ${STATUS_COMMENT}
    Expect Alert And Click Ok    Status saved successfully    timeout=30s
    Wait Until Location Contains    /Support/AssistanceNew    timeout=${DEFAULT_TIMEOUT}
    ${url}=    Get Location
    Log To Console    \n[SUPPORT] After resolve: ${url}
    IF    'TicketNo=' in '''${url}'''
        Log To Console    \n[SUPPORT] No redirect to the dashboard after resolving; opening it directly.
        Navigate To Direct Route    /Support/AssistanceNew/Index
    END
    Wait Until Page Contains Element    ${ST_TILES}    timeout=${DEFAULT_TIMEOUT}
    Ticket Should Be Listed Under Tile    Resolved    ${TICKET_NO}

*** Keywords ***
Skip If No Test Ticket
    Skip If    '''${TICKET_NO}''' == ''
    ...    Needs the test ticket created by E2E_SUPPORT_CMS_003, which was not created in this run (or pass --variable TICKET_NO:<number>).
