*** Settings ***
Documentation    Page keywords for the CMS Support Ticket module (Support > Support Requests).
...              Same screens on every client CMS: dashboard tiles, Create (customer search), the
...              Create Support Ticket form and the ticket Tracker (status change, SLA pause / resume).
...              Locators and validation rules were taken from the live Charge_IN staging CMS.
Library          SeleniumLibrary
Resource         ../common_keywords.robot

*** Variables ***
${ST_MENU_SUPPORT}            id:SuperParent_343
${ST_MENU_SUPPORT_REQUESTS}   id:Parent_384
${ST_CREATE_LINK}             xpath://a[contains(@onclick,'LoadSupportUserSearch')]
${ST_RELATED_TO}              id:TicketRelatedTo
${ST_USER_SEARCH}             css:#UserSearch
${ST_SEARCH_BUTTON}           xpath://button[contains(@onclick,'SearchUserDetails')]
${ST_CREATE_TICKET_BUTTON}    xpath://button[contains(@onclick,'LoadTicketForm')]
${ST_SAVE_BUTTON}             xpath://input[@value='Save' and contains(@onclick,'CreateTicket')]
${ST_STATION_INPUT}           id:ChargingStationName
${ST_CHARGER_SELECT}          id:ChargerId
${ST_DESCRIPTION}             id:DescriptionBox
${ST_DECLARATION}             id:IsDetailsTrue
${ST_CHANGE_STATUS}           xpath://*[contains(@onclick,'ShowStatusUpdateModel')]
${ST_STATUS_LIST}             id:Statuslist
${ST_STATUS_COMMENT}          id:statuscomments
${ST_UPDATE_STATUS}           xpath://input[@value='Update Status' and contains(@onclick,'UpdateTicketStatus')]
${ST_PAUSE_OPEN}              xpath://button[contains(@onclick,'OpenPauseSLA')]
${ST_PAUSE_TIME}              id:SLAPausedTime
${ST_PAUSE_REASON}            id:pausecomments
${ST_PAUSE_CONFIRM}           xpath://input[@value='Pause Ticket' and contains(@onclick,'PauseResumeTicketSLA(1)')]
${ST_RESUME_OPEN}             xpath://button[normalize-space(.)='Resume Ticket' or contains(@onclick,'OpenResumeSLA')]
${ST_RESUME_REASON}           id:resumecomments
${ST_RESUME_CONFIRM}          xpath://input[@value='Resume Ticket' and contains(@onclick,'PauseResumeTicketSLA(2)')]
${ST_ALERT_MESSAGE}           xpath://p[contains(@class,'messagePara')]
${ST_ALERT_OK}                xpath://button[contains(@class,'alertButtons')]
${ST_TILES}                   css:.small-box
${CMS_ASSIGNEE}               Amit Sheoran

*** Keywords ***
Open Support Requests From Side Menu
    [Arguments]    ${allow_direct_url}=${TRUE}
    [Documentation]    Support > Support Requests from the side menu, then checks the dashboard URL and tiles.
    ...                The CMS sometimes renders a page without its side menu: reload once; if it is still
    ...                missing, open the dashboard URL directly (logged) unless allow_direct_url is False.
    ${menu}=    Run Keyword And Return Status    Wait Until Page Contains Element    ${ST_MENU_SUPPORT}    timeout=15s
    IF    not ${menu}
        Log To Console    \n[SUPPORT] Side menu not rendered; reloading the page once...
        Reload Page
        ${menu}=    Run Keyword And Return Status    Wait Until Page Contains Element    ${ST_MENU_SUPPORT}    timeout=20s
    END
    IF    ${menu}
        Click Visible Element               ${ST_MENU_SUPPORT}
        Sleep    1s
        Click Visible Element               ${ST_MENU_SUPPORT_REQUESTS}
    ELSE IF    ${allow_direct_url}
        Capture Page Screenshot
        Log To Console    \n[SUPPORT] Side menu still missing after reload: opening Support Requests by URL.
        Navigate To Direct Route    /Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384
    ELSE
        Capture Page Screenshot
        Fail    The CMS side menu (Support) was not rendered, even after a reload.
    END
    Wait Until Location Contains        /Support/AssistanceNew    timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${ST_TILES}    timeout=${DEFAULT_TIMEOUT}
    # Tile counts and the grid load by AJAX after the page: wait for the grid pager text
    Run Keyword And Ignore Error    Wait Until Page Contains Element
    ...    xpath://*[contains(@class,'k-pager-info') and (contains(.,'items') or contains(.,'No'))]    timeout=20s
    Sleep    1s

Get Support Tile Counts
    [Documentation]    Returns a dict tile-name -> count read from the dashboard tiles (e.g. {'Open': 42, ...}).
    ${tiles}=    Execute Javascript
    ...    var o = {}; document.querySelectorAll('.small-box').forEach(function(b){
    ...      var t = b.innerText.replace(/\\s+/g,' ').trim(); var m = t.match(/^(\\d+)\\s+(.+)$/);
    ...      if (m) { o[m[2].trim()] = parseInt(m[1], 10); } }); return o;
    RETURN    ${tiles}

Click Visible Element
    [Arguments]    ${locator}
    [Documentation]    Scrolls the first visible match to the centre and clicks it (falls back to a JS click
    ...                when a sticky header / footer covers it).
    Wait Until Element Is Visible    ${locator}    timeout=${DEFAULT_TIMEOUT}
    ${el}=    Get WebElement    ${locator}
    Execute Javascript    arguments[0].scrollIntoView({block:'center'});    ARGUMENTS    ${el}
    Sleep    0.3s
    ${ok}=    Run Keyword And Return Status    Click Element    ${locator}
    IF    not ${ok}
        Execute Javascript    arguments[0].click();    ARGUMENTS    ${el}
    END

Search Customer By Mobile
    [Arguments]    ${mobile}    ${related_to}=1
    [Documentation]    Create > search a customer by mobile. related_to: 1 = Public Charging, 2 = Home Charging.
    Click Visible Element               ${ST_CREATE_LINK}
    Wait Until Location Contains        /Support/AssistanceNew/LoadSupportUserSearch    timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible       ${ST_USER_SEARCH}    timeout=${DEFAULT_TIMEOUT}
    Select From List By Value           ${ST_RELATED_TO}    ${related_to}
    Input Text                          ${ST_USER_SEARCH}    ${mobile}
    # The search box sometimes ignores typed keys; make sure the value is really there
    ${typed}=    Get Value    ${ST_USER_SEARCH}
    IF    '''${typed}''' != '''${mobile}'''
        ${el}=    Get WebElement    ${ST_USER_SEARCH}
        Execute Javascript    arguments[0].value = arguments[1]; jQuery(arguments[0]).trigger('input').trigger('change');
        ...    ARGUMENTS    ${el}    ${mobile}
    END
    Click Visible Element               ${ST_SEARCH_BUTTON}
    ${found}=    Run Keyword And Return Status
    ...    Wait Until Element Is Visible    ${ST_CREATE_TICKET_BUTTON}    timeout=30s
    IF    not ${found}
        Capture Page Screenshot
        Fail    No customer row with a 'Create Ticket' button for mobile ${mobile} within 30s (test data missing on ${CLIENT_NAME}?).
    END
    ${row}=    Execute Javascript
    ...    var b = document.querySelector("button[onclick*='LoadTicketForm']"); var r = b.closest('tr') || b.parentElement.parentElement;
    ...    return r.innerText.replace(/\\s+/g,' ').trim();
    Log To Console    \n[SUPPORT] Customer row: ${row}
    RETURN    ${row}

Select First Option By Label
    [Arguments]    ${locator}    ${label}
    [Documentation]    Selects the FIRST option whose text equals label (the category list repeats names such as
    ...                'Charger'), and fails with the real list when the label is not offered.
    ${el}=    Get WebElement    ${locator}
    ${value}=    Execute Javascript
    ...    var lbl = arguments[1]; var o = Array.from(arguments[0].options).find(function(x){ return x.text.trim() === lbl; });
    ...    return o ? o.value : null;
    ...    ARGUMENTS    ${el}    ${label}
    IF    $value is None
        ${opts}=    Execute Javascript    return Array.from(arguments[0].options).map(function(x){return x.text.trim();}).join(' | ');
        ...    ARGUMENTS    ${el}
        Fail    '${label}' is not offered in ${locator}. Options shown: ${opts}
    END
    Select From List By Value    ${locator}    ${value}
    Sleep    1s

Fill Create Ticket Form
    [Arguments]    ${ticket_type}    ${category}    ${sub_category}    ${priority}    ${source}
    ...            ${station}    ${description}
    [Documentation]    Fills the Create Support Ticket form. A station is picked from the autocomplete and its
    ...                first charger is selected (Public Charging needs station + charger for Charger tickets).
    Wait Until Location Contains        /Support/AssistanceNew/CreateSupportTicket    timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible       id:IssueType    timeout=${DEFAULT_TIMEOUT}
    Select First Option By Label        id:TicketTypeId      ${ticket_type}
    Select First Option By Label        id:IssueType         ${category}
    Wait Until Keyword Succeeds    10x    1s    List Should Have More Than One Option    id:SubType
    Select First Option By Label        id:SubType           ${sub_category}
    ${prio_locked}=    Execute Javascript    return document.getElementById('PriorityType').disabled;
    IF    ${prio_locked}
        # The CMS sets the priority from the sub-category's SLA config and locks the field
        ${auto}=    Execute Javascript    var p = document.getElementById('PriorityType'); return p.options[p.selectedIndex].text.trim();
        Log To Console    \n[SUPPORT] Priority is set by the CMS for this sub-category: '${auto}'
    ELSE
        Select First Option By Label    id:PriorityType      ${priority}
    END
    Select First Option By Label        id:TicketReasonId    ${source}
    ${needs_station}=    Run Keyword And Return Status    Element Should Be Visible    ${ST_STATION_INPUT}
    IF    ${needs_station}    Pick Station And First Charger    ${station}
    Select Radio Button                 authorize    1
    Set Preferred Call Window Tomorrow
    Input Text                          ${ST_DESCRIPTION}    ${description}
    Tick Checkbox Safely                ${ST_DECLARATION}
    Capture Test Evidence Screenshot    create_ticket_form_filled

Tick Checkbox Safely
    [Arguments]    ${locator}
    [Documentation]    Ticks a checkbox even when a sticky footer covers it (scroll to centre, JS click fallback).
    ${el}=    Get WebElement    ${locator}
    Execute Javascript    arguments[0].scrollIntoView({block:'center'});    ARGUMENTS    ${el}
    Sleep    0.3s
    ${on}=    Run Keyword And Return Status    Checkbox Should Be Selected    ${locator}
    IF    not ${on}
        ${ok}=    Run Keyword And Return Status    Click Element    ${locator}
        IF    not ${ok}    Execute Javascript    arguments[0].click();    ARGUMENTS    ${el}
    END
    Checkbox Should Be Selected    ${locator}

List Should Have More Than One Option
    [Arguments]    ${locator}
    ${n}=    Execute Javascript    return document.querySelector('#' + arguments[0]).options.length;    ARGUMENTS    ${locator.replace('id:', '')}
    Should Be True    ${n} > 1    msg=${locator} has no options yet

Pick Station And First Charger
    [Arguments]    ${station}
    # The CMS lists each station twice with a suffix, e.g. "Testing station one (I)" and "(R)", and keeps
    # older hidden autocomplete lists in the page: pick the first VISIBLE item whose name (suffix ignored) matches.
    # The first typing right after the form loads often opens no list, so type again (up to 3 tries).
    ${status}=    Set Variable    FAIL
    FOR    ${try}    IN RANGE    3
        ${el}=    Get WebElement    ${ST_STATION_INPUT}
        Execute Javascript    arguments[0].scrollIntoView({block:'center'}); arguments[0].focus(); arguments[0].value='';    ARGUMENTS    ${el}
        Sleep    1s
        Press Keys    ${ST_STATION_INPUT}    ${station}
        ${status}    ${picked}=    Run Keyword And Ignore Error
        ...    Wait Until Keyword Succeeds    8x    1s    Mark Visible Station Option    ${station}
        IF    '${status}' == 'PASS'    BREAK
        Execute Javascript
        ...    try { var j = jQuery(arguments[0]); if (j.autocomplete) { j.autocomplete('search', arguments[0].value); } } catch (e) {}
        ...    ARGUMENTS    ${el}
        ${status}    ${picked}=    Run Keyword And Ignore Error
        ...    Wait Until Keyword Succeeds    5x    1s    Mark Visible Station Option    ${station}
        IF    '${status}' == 'PASS'    BREAK
    END
    IF    '${status}' != 'PASS'
        Capture Page Screenshot
        Fail    Station '${station}' was not offered by the Station Name autocomplete.
    END
    Log To Console    \n[SUPPORT] Station option picked: '${picked}'
    Click Visible Element    css:li[data-auto-pick='1']
    Wait Until Keyword Succeeds    15x    1s    Charger List Is Loaded
    ${charger}=    Execute Javascript
    ...    var s = document.getElementById('ChargerId'); var o = Array.from(s.options).find(function(x){ return x.value && x.value !== '0'; });
    ...    s.value = o.value; jQuery(s).trigger('change'); return o.text;
    Log To Console    \n[SUPPORT] Station '${station}', charger '${charger}'

Mark Visible Station Option
    [Arguments]    ${station}
    [Documentation]    Marks (data-auto-pick=1) the first visible autocomplete item equal to ${station}, or equal to it
    ...                once a trailing " (X)" suffix is removed. Fails when there is none yet.
    ${txt}=    Execute Javascript
    ...    var want = arguments[0].trim().toLowerCase();
    ...    document.querySelectorAll('li[data-auto-pick]').forEach(function (x) { x.removeAttribute('data-auto-pick'); });
    ...    var lis = Array.from(document.querySelectorAll('ul.ui-autocomplete li')).filter(function (li) { return li.offsetParent !== null; });
    ...    var base = function (t) { return t.trim().replace(/\\s*\\([A-Za-z]+\\)$/, '').trim().toLowerCase(); };
    ...    var hit = lis.find(function (li) { return li.innerText.trim().toLowerCase() === want; }) || lis.find(function (li) { return base(li.innerText) === want; });
    ...    if (!hit) { return ''; }
    ...    hit.setAttribute('data-auto-pick', '1'); return hit.innerText.trim();
    ...    ARGUMENTS    ${station}
    Should Not Be Empty    ${txt}    msg=No visible autocomplete item for '${station}' yet
    RETURN    ${txt}

Charger List Is Loaded
    ${n}=    Execute Javascript
    ...    return Array.from(document.getElementById('ChargerId').options).filter(function(x){ return x.value && x.value !== '0'; }).length;
    Should Be True    ${n} > 0    msg=No charger listed for the selected station

Set Preferred Call Window Tomorrow
    [Documentation]    Preferred call time tomorrow 10:00 - 17:00 (inside the 09:00 am - 06:00 pm window) via the
    ...                Kendo DateTimePicker API, so the values are in the form's own yyyy-MM-dd HH:mm format.
    ${vals}=    Execute Javascript
    ...    var f = jQuery('#PreferredTimeFrom').data('kendoDateTimePicker'), t = jQuery('#PreferredTimeTo').data('kendoDateTimePicker');
    ...    var d = new Date(); d.setDate(d.getDate() + 1);
    ...    var a = new Date(d); a.setHours(10, 0, 0, 0); var b = new Date(d); b.setHours(17, 0, 0, 0);
    ...    f.value(a); f.trigger('change'); t.value(b); t.trigger('change');
    ...    return jQuery('#PreferredTimeFrom').val() + ' -> ' + jQuery('#PreferredTimeTo').val();
    Log To Console    \n[SUPPORT] Preferred call window: ${vals}

Expect Alert And Click Ok
    [Arguments]    ${expected}    ${timeout}=20s
    [Documentation]    Waits for the CMS alert pop-up, checks its text contains expected, then clicks Ok.
    ...                A different message (e.g. a validation error) fails with that message.
    ${shown}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${ST_ALERT_MESSAGE}    timeout=${timeout}
    IF    not ${shown}
        Capture Page Screenshot
        Fail    No confirmation pop-up within ${timeout} (expected '${expected}').
    END
    ${msg}=    Get Text    ${ST_ALERT_MESSAGE}
    Capture Test Evidence Screenshot    alert_${expected}
    ${ok}=    Evaluate    $expected.lower().rstrip('.') in $msg.lower()
    Click Visible Element    ${ST_ALERT_OK}
    Should Be True    ${ok}    msg=Expected pop-up '${expected}' but the CMS showed: '${msg}'
    Sleep    1s

Save Ticket And Get Number
    [Documentation]    Clicks Save, expects 'Ticket saved successfully', and returns the TicketNo from the Tracker URL.
    Click Visible Element    ${ST_SAVE_BUTTON}
    Expect Alert And Click Ok    Ticket saved successfully    timeout=20s
    Wait Until Location Contains    TicketNo=    timeout=${DEFAULT_TIMEOUT}
    ${url}=    Get Location
    ${no}=    Evaluate    __import__('re').search(r'TicketNo=(\\d+)', $url).group(1)
    RETURN    ${no}

Open Ticket Tracker
    [Arguments]    ${ticket_no}
    Navigate To Direct Route    /Support/AssistanceNew/EditSupportTicket?Tab=4&TicketNo=${ticket_no}
    Wait Until Page Contains    ${ticket_no}    timeout=${DEFAULT_TIMEOUT}
    Sleep    2s

Get Ticket Status On Tracker
    [Documentation]    Status text shown under the SLA timer on the Tracker (e.g. 'Open', 'Resolved').
    ${st}=    Execute Javascript
    ...    var rows = document.querySelectorAll('table tbody tr'); var s = '';
    ...    if (rows.length) { var c = rows[0].querySelectorAll('td'); if (c.length > 4) { s = c[4].innerText.trim(); } }
    ...    return s;
    RETURN    ${st}

Change Ticket Status
    [Arguments]    ${status}    ${comment}
    Click Visible Element    ${ST_CHANGE_STATUS}
    Wait Until Element Is Visible    ${ST_STATUS_LIST}    timeout=15s
    Select First Option By Label     ${ST_STATUS_LIST}    ${status}
    Input Text                       ${ST_STATUS_COMMENT}    ${comment}
    Fill Status Popup Call Window If Needed
    Capture Test Evidence Screenshot    status_${status}
    Click Visible Element            ${ST_UPDATE_STATUS}

Fill Status Popup Call Window If Needed
    [Documentation]    App-raised tickets with 'Authorised to call' have no preferred call time; the CMS then refuses
    ...                the status update with 'The selected day () is marked as a non-working day.'. When the
    ...                pop-up has call = Yes and empty times, set the next weekday 10:00 - 17:00 (logged).
    ${r}=    Execute Javascript
    ...    var pop = document.getElementById('UpdateTicketStatusPopup'); if (!pop) { return 'no popup'; }
    ...    var yes = pop.querySelector("input[name='authorize'][value='1']");
    ...    var f = pop.querySelector('#PreferredTimeFrom'), t = pop.querySelector('#PreferredTimeTo');
    ...    if (!yes || !yes.checked || !f || !t || (f.value && t.value)) { return ''; }
    ...    var d = new Date(); do { d.setDate(d.getDate() + 1); } while (d.getDay() === 0 || d.getDay() === 6);
    ...    var a = new Date(d); a.setHours(10, 0, 0, 0); var b = new Date(d); b.setHours(17, 0, 0, 0);
    ...    var kf = jQuery(f).data('kendoDateTimePicker'), kt = jQuery(t).data('kendoDateTimePicker');
    ...    var p = function(n){ return String(n).padStart(2, '0'); };
    ...    var fmt = function(x){ return x.getFullYear() + '-' + p(x.getMonth() + 1) + '-' + p(x.getDate()) + ' ' + p(x.getHours()) + ':' + p(x.getMinutes()); };
    ...    if (kf) { kf.value(a); kf.trigger('change'); } else { jQuery(f).val(fmt(a)).trigger('change'); }
    ...    if (kt) { kt.value(b); kt.trigger('change'); } else { jQuery(t).val(fmt(b)).trigger('change'); }
    ...    return f.value + ' -> ' + t.value;
    IF    '''${r}''' not in ['', 'no popup']
        Log To Console    \n[CMS] Status pop-up had call = Yes but no preferred time: set ${r}
    END

Get Offered Statuses
    [Documentation]    Opens Change Status and returns the statuses offered for the ticket's current state (closes the pop-up).
    Click Visible Element    ${ST_CHANGE_STATUS}
    Wait Until Element Is Visible    ${ST_STATUS_LIST}    timeout=15s
    ${opts}=    Execute Javascript
    ...    return Array.from(document.getElementById('Statuslist').options).map(function(o){ return o.text.trim(); }).filter(function(t){ return t && t.indexOf('Select') < 0; });
    Execute Javascript    jQuery('#UpdateTicketStatusPopup').modal('hide');
    Sleep    1s
    RETURN    ${opts}

Set Ticket Status In CMS
    [Arguments]    ${ticket_no}    ${status}    ${comment}
    [Documentation]    Sets the ticket to status on its Tracker. The CMS only offers the next workflow steps
    ...                (e.g. an Open ticket offers just 'In Progress'): when status is not offered yet but
    ...                'In Progress' is, the ticket is moved to In Progress first (logged), then to status.
    Open Ticket Tracker    ${ticket_no}
    # The CMS shows 'Change Status' only on an assigned ticket (app-raised tickets arrive unassigned)
    ${can}=    Run Keyword And Return Status    Wait Until Element Is Visible    ${ST_CHANGE_STATUS}    timeout=10s
    IF    not ${can}
        Log To Console    \n[CMS] Ticket ${ticket_no} has no assignee (no 'Change Status'): assigning it to ${CMS_ASSIGNEE} first.
        Assign Ticket In CMS    ${ticket_no}    ${CMS_ASSIGNEE}
        Open Ticket Tracker    ${ticket_no}
    END
    ${opts}=    Get Offered Statuses
    Log To Console    \n[CMS] Ticket ${ticket_no} offers statuses: ${opts}
    IF    $status not in $opts and 'In Progress' in $opts
        Log To Console    \n[CMS] '${status}' is not offered yet: moving ticket ${ticket_no} to 'In Progress' first.
        Change Ticket Status    In Progress    ${comment}
        Expect Alert And Click Ok    Status saved successfully    timeout=30s
        Open Ticket Tracker    ${ticket_no}
        ${opts}=    Get Offered Statuses
        Log To Console    \n[CMS] Now offered: ${opts}
    END
    IF    $status not in $opts
        Fail    The CMS does not offer status '${status}' for ticket ${ticket_no} (offered: ${opts}).
    END
    Change Ticket Status    ${status}    ${comment}
    Expect Alert And Click Ok    Status saved successfully    timeout=30s

Assign Ticket In CMS
    [Arguments]    ${ticket_no}    ${assignee}
    [Documentation]    Support Requests grid: tick the ticket, Assign, pick the user by name, Submit,
    ...                expect 'Ticket assigned successfully'.
    Navigate To Direct Route    /Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384
    ${cb}=    Set Variable    xpath://input[@name='ticketSelect' and @value='${ticket_no}']
    Wait Until Page Contains Element    ${cb}    timeout=30s
    Tick Checkbox Safely    ${cb}
    Click Visible Element    id:btnBulkAssign
    Wait Until Page Contains Element    id:SupportTicketAssignmentGrid    timeout=20s
    Sleep    2s
    Execute Javascript    jQuery('#SupportTicketAssignmentGrid').data('kendoGrid').dataSource.pageSize(200);
    ${radio}=    Set Variable    xpath://div[@id='issueAssignmentGridModal']//input[@name='pocUserSelect' and @data-name='${assignee}']
    ${found}=    Run Keyword And Return Status    Wait Until Page Contains Element    ${radio}    timeout=15s
    IF    not ${found}
        Capture Page Screenshot
        Fail    '${assignee}' is not in the CMS Assign User list for ticket ${ticket_no}.
    END
    Click Visible Element    ${radio}
    Capture Test Evidence Screenshot    assign_${ticket_no}
    Click Visible Element    xpath://div[@id='issueAssignmentGridModal']//input[@value='Submit']
    Expect Alert And Click Ok    Ticket assigned successfully    timeout=20s
    Log To Console    \n[CMS] Ticket ${ticket_no} assigned to ${assignee}

Get CMS Ticket Status
    [Arguments]    ${ticket_no}
    [Documentation]    The status the CMS Tracker shows for the ticket (the label under the SLA timer;
    ...                falls back to the newest Event Timeline row).
    Open Ticket Tracker    ${ticket_no}
    ${st}=    Execute Javascript
    ...    var all = Array.from(document.querySelectorAll('body *')).filter(function(e){ return e.children.length === 0 && e.offsetParent !== null; });
    ...    var i = all.findIndex(function(e){ return /^\\d{2,3}:\\d{2}:\\d{2}$/.test(e.innerText.trim()); });
    ...    if (i >= 0) { for (var j = i + 1; j < Math.min(all.length, i + 6); j++) { var t = all[j].innerText.trim(); if (t && !/^\\d/.test(t)) { return t; } } }
    ...    var rows = document.querySelectorAll('table tbody tr'); if (rows.length) { var c = rows[0].querySelectorAll('td'); if (c.length > 4) { return c[4].innerText.trim(); } }
    ...    return '';
    Log To Console    \n[CMS] Ticket ${ticket_no} status on the Tracker: '${st}'
    RETURN    ${st}

Get Dashboard Row For Ticket
    [Arguments]    ${ticket_no}
    [Documentation]    Text of the ticket's row in the Support Requests grid (All tile), header:value pairs.
    Navigate To Direct Route    /Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384
    Wait Until Page Contains Element    ${ST_TILES}    timeout=${DEFAULT_TIMEOUT}
    Run Keyword And Ignore Error    Wait Until Page Contains Element    xpath://input[@name='ticketSelect' and @value='${ticket_no}']    timeout=30s
    ${row}=    Execute Javascript
    ...    var no = String(arguments[0]);
    ...    var cb = Array.from(document.querySelectorAll('input[name=ticketSelect]')).find(function(c){ return c.value === no; });
    ...    if (!cb) { return ''; }
    ...    var tr = cb.closest('tr'); var grid = tr.closest('.k-grid') || document;
    ...    var heads = Array.from(grid.querySelectorAll('thead th')).map(function(h){ return h.innerText.trim(); });
    ...    return Array.from(tr.querySelectorAll('td')).map(function(td, k){ return (heads[k] || ('col' + k)) + ': ' + td.innerText.replace(/\\s+/g, ' ').trim(); }).join(' | ');
    ...    ARGUMENTS    ${ticket_no}
    Capture Test Evidence Screenshot    dashboard_row_${ticket_no}
    RETURN    ${row}

Pause Ticket SLA
    [Arguments]    ${minutes_ahead}    ${reason}
    [Documentation]    Pause SLA until now + minutes_ahead (must be in the future and within one hour).
    Click Visible Element    ${ST_PAUSE_OPEN}
    Wait Until Element Is Visible    ${ST_PAUSE_REASON}    timeout=15s
    ${till}=    Execute Javascript
    ...    var d = new Date(Date.now() + arguments[0] * 60000);
    ...    var p = function(n){ return String(n).padStart(2, '0'); };
    ...    var s = d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()) + ' ' + p(d.getHours()) + ':' + p(d.getMinutes());
    ...    var k = jQuery('#SLAPausedTime').data('kendoDateTimePicker');
    ...    if (k) { k.value(d); k.trigger('change'); } else { jQuery('#SLAPausedTime').val(s).trigger('change'); }
    ...    return jQuery('#SLAPausedTime').val();
    ...    ARGUMENTS    ${minutes_ahead}
    Log To Console    \n[SUPPORT] Pause SLA till: ${till}
    Input Text    ${ST_PAUSE_REASON}    ${reason}
    Capture Test Evidence Screenshot    pause_sla_popup
    Click Visible Element    ${ST_PAUSE_CONFIRM}

Resume Ticket SLA
    [Arguments]    ${reason}
    Click Visible Element    ${ST_RESUME_OPEN}
    Wait Until Element Is Visible    ${ST_RESUME_REASON}    timeout=15s
    Input Text    ${ST_RESUME_REASON}    ${reason}
    Capture Test Evidence Screenshot    resume_sla_popup
    Click Visible Element    ${ST_RESUME_CONFIRM}

Ticket Should Be Listed Under Tile
    [Arguments]    ${tile}    ${ticket_no}
    [Documentation]    Clicks the dashboard tile and looks for the ticket number in the grid's Ticket Id column.
    ${el}=    Get WebElement    xpath://div[contains(@class,'small-box')][.//*[normalize-space(.)='${tile}']]
    Execute Javascript    arguments[0].scrollIntoView({block:'center'}); arguments[0].click();    ARGUMENTS    ${el}
    Sleep    4s
    ${found}=    Execute Javascript
    ...    var no = String(arguments[0]);
    ...    return Array.from(document.querySelectorAll('input[name=ticketSelect]')).some(function(c){ return c.value === no; })
    ...        || Array.from(document.querySelectorAll('table tbody td')).some(function(td){ return td.innerText.trim() === no; });
    ...    ARGUMENTS    ${ticket_no}
    Capture Test Evidence Screenshot    tile_${tile}
    Should Be True    ${found}    msg=Ticket ${ticket_no} is not listed after clicking the '${tile}' tile.
