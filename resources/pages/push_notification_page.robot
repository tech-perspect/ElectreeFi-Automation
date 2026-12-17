*** Settings ***
Documentation    Page object for CMS > Settings > Push Notifications (Charge_IN).
...              SAFETY: a submitted push goes to every app customer of the chosen CPO(s) and the
...              list offers no edit/delete ("No Action Available"). Every keyword here that clicks
...              Submit first calls "Block Push Network Calls", which replaces jQuery $.post/$.ajax,
...              fetch, XHR and form.submit in the page with recorders. The form's own validation runs
...              for real, but nothing can reach the server. Only "Submit Push Notification For Real"
...              sends, and only the gated real-send test uses it.
Library          SeleniumLibrary
Library          DateTime
Library          String
Library          Collections

*** Variables ***
${PUSH_LIST_PATH}          /NotificationsManagement/PushNotificationManagement?moc=2%7CsettingsMenuItems%7CSettingsMenu%7CPushNotifications%7C40
${PUSH_FORM_PATH}          /NotificationsManagement/PushNotificationManagement/LoadCreatePushNotifications
${PUSH_POST_ENDPOINT}      PostCreatePushNotifications
${PUSH_LIST_TITLE}         EVSP - Push Notifications

${PUSH_CREATE_NEW_LINK}    xpath=//a[contains(@href,'LoadCreatePushNotifications')]
${PUSH_EXPORT_EXCEL}       xpath=//*[self::a or self::button][normalize-space()='Export to Excel']
${PUSH_EXPORT_PDF}         xpath=//*[self::a or self::button][normalize-space()='Export to PDF']
${PUSH_GRID}               css=.k-grid
${PUSH_PAGER_INFO}         css=.k-pager-info

${PUSH_FORM}               id=InsertUpdateNotificationForm
${PUSH_TITLE}              id=Title
${PUSH_CONTENTS}           id=Contents
${PUSH_TYPE}               id=NotificationTypeId
${PUSH_CATEGORY}           id=NotificationCategoryId
${PUSH_DATE}               id=NotificationDate
${PUSH_TIME}               id=SendTime
${PUSH_CPO}                id=CPOId
${PUSH_SUBMIT}             xpath=//form[@id='InsertUpdateNotificationForm']//button[contains(@onclick,'SubmitNotificationInformation')]
${PUSH_ERROR_MSG}          css=#InsertUpdateNotificationForm span.error.errorMessage

@{PUSH_GRID_COLUMNS}       Notifications Title    Notification Date    Send Time    Status    Scope    IsNotificationSent    Action
@{PUSH_TILES}              Active Notifications    Pending Notifications    Inactive Notifications    Deleted Notifications
&{PUSH_REQUIRED_MESSAGES}  Title=Title is Mandatory.    Contents=Contents is Mandatory.
...                        NotificationTypeId=Notifications Type is Mandatory.
...                        NotificationCategoryId=Notifications Category is Mandatory.
...                        NotificationDate=Notification Date is Mandatory.    CPOId=CPO is Mandatory.

*** Keywords ***
Open Push Notification List
    Go To    ${BASE_HOST}${PUSH_LIST_PATH}
    Wait Until Page Contains Element    ${PUSH_CREATE_NEW_LINK}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${PUSH_GRID}    timeout=${DEFAULT_TIMEOUT}
    Wait For Push Grid To Load

Wait For Push Grid To Load
    Wait Until Keyword Succeeds    20s    1s    Push Pager Should Show Items

Push Pager Should Show Items
    ${txt}=    Get Text    ${PUSH_PAGER_INFO}
    Should Match Regexp    ${txt}    (items|No items)

Open Push Notification Create Form
    Go To    ${BASE_HOST}${PUSH_FORM_PATH}
    Wait Until Page Contains Element    ${PUSH_FORM}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Element Is Visible    ${PUSH_SUBMIT}    timeout=${DEFAULT_TIMEOUT}
    Wait Until Keyword Succeeds    10s    1s    Push Form Scripts Ready

Push Form Scripts Ready
    ${ok}=    Execute Javascript    return typeof SubmitNotificationInformation === 'function' && typeof Validate === 'function' && !!window.jQuery;
    Should Be True    ${ok}    Push form scripts (SubmitNotificationInformation / Validate / jQuery) did not load.

Get Push Tile Counts
    [Documentation]    Returns a dict {tile label: number} for the four status tiles.
    ${counts}=    Execute Javascript
    ...    var o = {};
    ...    document.querySelectorAll('.small-box .inner').forEach(function(b){ var p = b.querySelector('p'), h = b.querySelector('h3'); if (p && h) { o[p.innerText.trim()] = h.innerText.trim(); } });
    ...    return o;
    RETURN    ${counts}

Get Push Grid Headers
    ${hdrs}=    Execute Javascript
    ...    return Array.from(document.querySelectorAll('.k-grid th')).map(function(e){ return e.innerText.trim(); }).filter(Boolean);
    RETURN    ${hdrs}

Get Push Pager Total
    [Documentation]    Total item count from the Kendo pager ("1 - 2 of 2 items" -> 2, "No items" -> 0).
    ${txt}=    Get Text    ${PUSH_PAGER_INFO}
    ${m}=    Get Regexp Matches    ${txt}    of\\s+(\\d+)    1
    IF    not $m    RETURN    0
    RETURN    ${m}[0]

Click Push Status Tile
    [Arguments]    ${label}
    ${tile}=    Set Variable    xpath=//div[contains(@class,'small-box')][.//p[normalize-space()='${label}']]
    Scroll Element Into View    ${tile}
    ${ok}=    Run Keyword And Return Status    Click Element    ${tile}
    IF    not ${ok}
        # The fixed sidebar can cover the first tile in a small/headless window - click it through JS.
        ${el}=    Get WebElement    ${tile}
        Execute Javascript    arguments[0].click();    ARGUMENTS    ${el}
    END
    Sleep    1s
    Wait For Push Grid To Load

Get Select Options
    [Arguments]    ${select_id}
    ${opts}=    Execute Javascript
    ...    return Array.from(document.getElementById('${select_id}').options).map(function(o){ return o.value + '=' + o.text.trim(); });
    RETURN    ${opts}

Block Push Network Calls
    [Documentation]    Replace every way the page could send the form with a recorder.
    ...    Recorded calls end up in window.__pushCalls (url + serialized body).
    Execute Javascript
    ...    window.__pushCalls = [];
    ...    var rec = function(u, d){ window.__pushCalls.push({url: String(u && u.url ? u.url : u), body: (typeof d === 'string') ? d : (u && u.data ? String(u.data) : '')}); var p = {done: function(){ return p; }, fail: function(){ return p; }, always: function(){ return p; }, then: function(){ return p; }}; return p; };
    ...    jQuery.post = rec; jQuery.ajax = rec; jQuery.get = rec; if (window.$) { $.post = rec; $.ajax = rec; $.get = rec; }
    ...    window.fetch = function(u){ window.__pushCalls.push({url: 'fetch:' + u, body: ''}); return new Promise(function(){}); };
    ...    XMLHttpRequest.prototype.send = function(){ window.__pushCalls.push({url: 'xhr', body: ''}); };
    ...    HTMLFormElement.prototype.submit = function(){ window.__pushCalls.push({url: 'form.submit', body: ''}); };
    ${ok}=    Execute Javascript    return Array.isArray(window.__pushCalls) && jQuery.post.toString().indexOf('__pushCalls') > -1;
    Should Be True    ${ok}    Could not install the network block - refusing to click Submit.

Click Push Submit Safely
    [Documentation]    Install the network block, then click Submit. Returns the recorded calls.
    Block Push Network Calls
    Click Element    ${PUSH_SUBMIT}
    Sleep    1s
    ${calls}=    Execute Javascript    return window.__pushCalls || [];
    RETURN    ${calls}

Push Submit Should Not Send
    [Arguments]    ${calls}
    ${n}=    Get Length    ${calls}
    Should Be Equal As Integers    ${n}    0
    ...    The form tried to send the notification (${calls}) although validation should have stopped it. Nothing was sent: the network was blocked.

Get Push Error Messages
    ${msgs}=    Execute Javascript
    ...    return Array.from(document.querySelectorAll('#InsertUpdateNotificationForm span.error.errorMessage')).filter(function(e){ return e.offsetParent; }).map(function(e){ return e.innerText.trim(); });
    RETURN    ${msgs}

Fill Push Notification Form
    [Documentation]    Fill the create form. Pass ${EMPTY} for any field to leave it blank.
    ...    date is yyyy-mm-dd, time is HH:MM, cpo is one CPO option value.
    [Arguments]    ${title}=${EMPTY}    ${contents}=${EMPTY}    ${type}=${EMPTY}    ${category}=${EMPTY}
    ...            ${date}=${EMPTY}    ${time}=${EMPTY}    ${cpo}=${EMPTY}
    Set Push Field Value    Title    ${title}
    Set Push Field Value    Contents    ${contents}
    IF    '${type}' != '${EMPTY}'    Select From List By Label    ${PUSH_TYPE}    ${type}
    IF    '${category}' != '${EMPTY}'    Select From List By Label    ${PUSH_CATEGORY}    ${category}
    Set Push Field Value    NotificationDate    ${date}
    IF    '${time}' != '${EMPTY}'    Set Push Field Value    SendTime    ${time}
    IF    '${cpo}' != '${EMPTY}'    Select From List By Value    ${PUSH_CPO}    ${cpo}

Set Push Field Value
    [Documentation]    Set a value through JS (works for emoji, which ChromeDriver cannot type) and fire input/change.
    [Arguments]    ${field_id}    ${value}
    Execute Javascript
    ...    var e = document.getElementById(arguments[0]); e.value = arguments[1];
    ...    e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true}));
    ...    ARGUMENTS    ${field_id}    ${value}

Get Push Field Value
    [Arguments]    ${field_id}
    ${v}=    Execute Javascript    return document.getElementById(arguments[0]).value;    ARGUMENTS    ${field_id}
    RETURN    ${v}

Get Future Push Date
    [Arguments]    ${days}=30
    ${d}=    Get Current Date    increment=${days} days    result_format=%Y-%m-%d
    RETURN    ${d}

Submit Push Notification For Real
    [Documentation]    SENDS A REAL PUSH. Used only by the gated real-send test.
    Click Element    ${PUSH_SUBMIT}
    Wait Until Location Does Not Contain    LoadCreatePushNotifications    timeout=30s
