*** Settings ***
Documentation    Charge_IN CMS Web - Settings > Push Notifications.
...              A push goes to the app customers of the selected CPO(s). It carries text and emoji only
...              (no image). Type = App Notification only, Category = Charging only, the send date is
...              today or later, and the CPO is required.
...
...              SAFETY: a submitted push really reaches customers and cannot be edited or deleted
...              afterwards (the Action column says "No Action Available"). So TC01-TC15 never send:
...              before any Submit click the page's network calls (jQuery $.post/$.ajax, fetch, XHR,
...              form.submit) are replaced with recorders. The CMS's own validation still runs, and the
...              tests read whether the form WOULD have sent. TC16 is the only real send. It SKIPs
...              unless it is run with -v PUSH_REAL_SEND:true -v PUSH_TEST_CPO_VALUE:<cpo option value>.
Resource         ../../config/test_config.robot
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/push_notification_page.robot
Test Setup       Login To Portal
Test Teardown    Close Application Browser

*** Variables ***
${PUSH_REAL_SEND}          false
${PUSH_TEST_CPO_VALUE}     ${EMPTY}
${PUSH_TEST_TITLE}         Automation test - please ignore
${PUSH_TEST_TEXT}          This is testing notification, Please avoid! ⚡🔋

*** Test Cases ***
TC01: Push Notification List Page Loads With Tiles Grid And Create New
    [Documentation]    Settings > Push Notifications opens with the four status tiles (Active, Pending,
    ...                Inactive, Deleted) showing numbers, the grid with all seven columns, the
    ...                "Create New" link and a pager.
    [Tags]             Smoke    Critical    Regression    push_notification    p1    severity_high
    Open Push Notification List
    Title Should Be    ${PUSH_LIST_TITLE}
    ${tiles}=    Get Push Tile Counts
    FOR    ${t}    IN    @{PUSH_TILES}
        Dictionary Should Contain Key    ${tiles}    ${t}    Tile '${t}' is missing. Tiles found: ${tiles}
        Should Match Regexp    ${tiles}[${t}]    ^\\d+$    Tile '${t}' does not show a number: '${tiles}[${t}]'
    END
    ${hdrs}=    Get Push Grid Headers
    FOR    ${c}    IN    @{PUSH_GRID_COLUMNS}
        List Should Contain Value    ${hdrs}    ${c}    Grid column '${c}' is missing. Columns: ${hdrs}
    END
    Element Should Be Visible    ${PUSH_CREATE_NEW_LINK}
    Element Should Be Visible    ${PUSH_PAGER_INFO}
    Capture Page Screenshot    push_tc01_list_page.png

TC02: Status Tile Counts Match The Grid Total
    [Documentation]    Clicking each status tile filters the grid. The pager total must equal the
    ...                number on that tile.
    [Tags]             Regression    push_notification    data_consistency    p2    severity_medium
    Open Push Notification List
    ${tiles}=    Get Push Tile Counts
    @{mismatch}=    Create List
    FOR    ${t}    IN    @{PUSH_TILES}
        Click Push Status Tile    ${t}
        ${total}=    Get Push Pager Total
        Log    ${t}: tile=${tiles}[${t}] grid=${total}
        IF    '${total}' != '${tiles}[${t}]'    Append To List    ${mismatch}    ${t}: tile shows ${tiles}[${t}], grid lists ${total}
    END
    Capture Page Screenshot    push_tc02_tile_vs_grid.png
    Should Be Empty    ${mismatch}    Tile count and grid total differ -> ${mismatch}

TC03: Export To Excel And PDF Buttons Are Available
    [Documentation]    The list offers Export to Excel and Export to PDF.
    [Tags]             Regression    push_notification    export    p3    severity_low
    Open Push Notification List
    Element Should Be Visible    ${PUSH_EXPORT_EXCEL}
    Element Should Be Visible    ${PUSH_EXPORT_PDF}

TC04: Create New Opens The Push Notification Form
    [Documentation]    "Create New" on the list opens the create form.
    [Tags]             Smoke    Regression    push_notification    navigation    p1    severity_high
    Open Push Notification List
    Click Element    ${PUSH_CREATE_NEW_LINK}
    Wait Until Location Contains    LoadCreatePushNotifications    timeout=${DEFAULT_TIMEOUT}
    Wait Until Page Contains Element    ${PUSH_FORM}    timeout=${DEFAULT_TIMEOUT}
    Page Should Contain    PUSH NOTIFICATIONS

TC05: Create Form Shows All Fields And Submit
    [Documentation]    The form has Title, Contents, Notification Type, Notification Category, Send
    ...                Notification Date, Send Notification Time, Select CPO and Submit, with labels.
    [Tags]             Smoke    Critical    Regression    push_notification    create_form    p1    severity_high
    Open Push Notification Create Form
    FOR    ${loc}    IN    ${PUSH_TITLE}    ${PUSH_CONTENTS}    ${PUSH_TYPE}    ${PUSH_CATEGORY}    ${PUSH_DATE}    ${PUSH_TIME}    ${PUSH_CPO}    ${PUSH_SUBMIT}
        Element Should Be Visible    ${loc}
    END
    FOR    ${label}    IN    Title:    Contents:    Notification Type:    Notification Category:    Send Notification Date:    Send Notification Time:    Select CPO:
        Page Should Contain Element    xpath=//form[@id='InsertUpdateNotificationForm']//label[normalize-space()='${label}']
    END
    Capture Page Screenshot    push_tc05_create_form.png

TC06: Notification Type Offers Only App Notification
    [Documentation]    Type dropdown = the placeholder plus exactly one option, "App Notification".
    [Tags]             Regression    push_notification    create_form    dropdown    p2    severity_medium
    Open Push Notification Create Form
    ${opts}=    Get Select Options    NotificationTypeId
    ${real}=    Evaluate    [o for o in $opts if not o.startswith('=')]
    Should Be Equal    ${real}    ${{['3=App Notification']}}    Type options should be only App Notification, got ${opts}

TC07: Notification Category Offers Only Charging
    [Documentation]    Category dropdown = the placeholder plus exactly one option, "Charging".
    [Tags]             Regression    push_notification    create_form    dropdown    p2    severity_medium
    Open Push Notification Create Form
    ${opts}=    Get Select Options    NotificationCategoryId
    ${real}=    Evaluate    [o for o in $opts if not o.startswith('=')]
    Should Be Equal    ${real}    ${{['1=Charging']}}    Category options should be only Charging, got ${opts}

TC08: Select CPO Is A Multi Select Listing The CPOs
    [Documentation]    Select CPO allows several CPOs, lists at least one, and includes the
    ...                portal's own CPO (${DEFAULT_CPO_NAME}). Selections are made and cleared again,
    ...                nothing is submitted.
    [Tags]             Regression    push_notification    create_form    cpo    p2    severity_medium
    Open Push Notification Create Form
    ${multi}=    Get Element Attribute    ${PUSH_CPO}    multiple
    Should Be True    $multi in ('true', 'multiple', True)    Select CPO is not a multi-select.
    ${labels}=    Get List Items    ${PUSH_CPO}
    Should Not Be Empty    ${labels}
    List Should Contain Value    ${labels}    ${DEFAULT_CPO_NAME}
    ${values}=    Get List Items    ${PUSH_CPO}    values=True
    Select From List By Value    ${PUSH_CPO}    ${values}[0]
    Select From List By Value    ${PUSH_CPO}    ${values}[1]
    ${sel}=    Get Selected List Values    ${PUSH_CPO}
    Length Should Be    ${sel}    2
    Unselect All From List    ${PUSH_CPO}

TC09: Send Date Picker Blocks Past Dates And Time Defaults To Now
    [Documentation]    Date starts empty, the date picker disables every day before today and allows
    ...                today, and Send Time comes pre-filled with the current time (HH:MM).
    [Tags]             Regression    push_notification    create_form    date    p2    severity_medium
    Open Push Notification Create Form
    ${d}=    Get Push Field Value    NotificationDate
    Should Be Empty    ${d}
    ${t}=    Get Push Field Value    SendTime
    Should Match Regexp    ${t}    ^\\d{2}:\\d{2}
    Click Element    ${PUSH_DATE}
    Wait Until Element Is Visible    css=.datepicker-days    timeout=10s
    ${r}=    Execute Javascript
    ...    var today = new Date().getDate(); var bad = [], todayOk = null;
    ...    document.querySelectorAll('.datepicker-days td.day').forEach(function(td){ var n = parseInt(td.innerText, 10); var cur = !td.classList.contains('old') && !td.classList.contains('new'); var past = td.classList.contains('old') || (cur && n < today); var dis = td.classList.contains('disabled'); if (past && !dis) { bad.push(td.innerText); } if (cur && n === today) { todayOk = !dis; } });
    ...    return {bad: bad, todayOk: todayOk};
    Capture Page Screenshot    push_tc09_datepicker.png
    Should Be Empty    ${r}[bad]    Past days are selectable in the date picker: ${r}[bad]
    Should Be True    ${r}[todayOk]    Today is not selectable in the date picker.

TC10: Submit Empty Form Shows All Mandatory Messages And Sends Nothing
    [Documentation]    Submit on an empty form shows "... is Mandatory." for Title, Contents, Type,
    ...                Category, Date and CPO, and the form does not try to send.
    [Tags]             Smoke    Critical    Regression    push_notification    validation    negative    p1    severity_high
    Open Push Notification Create Form
    ${calls}=    Click Push Submit Safely
    Push Submit Should Not Send    ${calls}
    ${msgs}=    Get Push Error Messages
    ${expected_msgs}=    Get Dictionary Values    ${PUSH_REQUIRED_MESSAGES}
    FOR    ${m}    IN    @{expected_msgs}
        List Should Contain Value    ${msgs}    ${m}    Missing message '${m}'. Shown: ${msgs}
    END
    Capture Page Screenshot    push_tc10_empty_submit.png

TC11: Each Missing Required Field Is Reported On Its Own
    [Documentation]    Fill a valid form, then leave out one required field at a time. Only that
    ...                field's "... is Mandatory." message appears and nothing is sent.
    [Tags]             Regression    push_notification    validation    negative    p1    severity_high
    ${future}=    Get Future Push Date    365
    @{problems}=    Create List
    ${fields}=    Get Dictionary Keys    ${PUSH_REQUIRED_MESSAGES}    sort_keys=False
    FOR    ${field}    IN    @{fields}
        Open Push Notification Create Form
        ${values}=    Get List Items    ${PUSH_CPO}    values=True
        Fill Push Notification Form
        ...    title=${{'' if $field == 'Title' else $PUSH_TEST_TITLE}}
        ...    contents=${{'' if $field == 'Contents' else $PUSH_TEST_TEXT}}
        ...    type=${{'' if $field == 'NotificationTypeId' else 'App Notification'}}
        ...    category=${{'' if $field == 'NotificationCategoryId' else 'Charging'}}
        ...    date=${{'' if $field == 'NotificationDate' else $future}}
        IF    '${field}' != 'CPOId'    Select From List By Value    ${PUSH_CPO}    ${values}[0]
        ${calls}=    Click Push Submit Safely
        ${msgs}=    Get Push Error Messages
        ${expected}=    Set Variable    ${PUSH_REQUIRED_MESSAGES}[${field}]
        ${n}=    Get Length    ${calls}
        IF    ${n} > 0    Append To List    ${problems}    ${field} empty: form tried to send
        IF    $expected not in $msgs    Append To List    ${problems}    ${field} empty: no '${expected}' (shown ${msgs})
        ${others}=    Evaluate    [m for m in $msgs if m != $expected]
        IF    ${others}    Append To List    ${problems}    ${field} empty: extra messages ${others}
        Capture Page Screenshot    push_tc11_missing_${field}.png
    END
    Should Be Empty    ${problems}    ${problems}

TC12: Whitespace Only Title And Contents Are Rejected
    [Documentation]    Title and Contents made of spaces count as empty.
    [Tags]             Regression    push_notification    validation    negative    p2    severity_medium
    Open Push Notification Create Form
    ${future}=    Get Future Push Date    365
    ${values}=    Get List Items    ${PUSH_CPO}    values=True
    Fill Push Notification Form    title=${SPACE * 3}    contents=${SPACE * 3}    type=App Notification
    ...    category=Charging    date=${future}    cpo=${values}[0]
    ${calls}=    Click Push Submit Safely
    Push Submit Should Not Send    ${calls}
    ${msgs}=    Get Push Error Messages
    List Should Contain Value    ${msgs}    Title is Mandatory.
    List Should Contain Value    ${msgs}    Contents is Mandatory.

TC13: A Typed Past Send Date Is Not Accepted
    [Documentation]    The date picker hides past days, but the field is a text box. A past date typed
    ...                in must still be refused, because a push can only be sent today or later.
    ...                (Network blocked: if the form tries to send, the test fails and nothing goes out.)
    [Tags]             Regression    push_notification    validation    negative    date    p2    severity_medium
    Open Push Notification Create Form
    ${past}=    Get Future Push Date    -2
    ${values}=    Get List Items    ${PUSH_CPO}    values=True
    Fill Push Notification Form    title=${PUSH_TEST_TITLE}    contents=${PUSH_TEST_TEXT}    type=App Notification
    ...    category=Charging    date=${past}    cpo=${values}[0]
    ${calls}=    Click Push Submit Safely
    Capture Page Screenshot    push_tc13_past_date.png
    ${n}=    Get Length    ${calls}
    Should Be Equal As Integers    ${n}    0
    ...    DEFECT: the form passes validation with a past send date (${past}) and would post it to the server. Nothing was sent (network blocked). Server-side handling is not tested so that no real push goes out.

TC14: A Past Send Time For Today Is Not Accepted
    [Documentation]    Choosing today's date with a time earlier than now must be refused
    ...                (the page has CheckValidTime() for this).
    [Tags]             Regression    push_notification    validation    negative    time    p2    severity_medium
    ${hour}=    Get Current Date    result_format=%H
    Skip If    int('${hour}') < 1    No earlier hour exists right after midnight - run later in the day.
    Open Push Notification Create Form
    ${today}=    Get Future Push Date    0
    ${values}=    Get List Items    ${PUSH_CPO}    values=True
    Fill Push Notification Form    title=${PUSH_TEST_TITLE}    contents=${PUSH_TEST_TEXT}    type=App Notification
    ...    category=Charging    date=${today}    time=00:00    cpo=${values}[0]
    ${t_after}=    Get Push Field Value    SendTime
    ${calls}=    Click Push Submit Safely
    Capture Page Screenshot    push_tc14_past_time.png
    ${n}=    Get Length    ${calls}
    Should Be True    ${n} == 0 or '${t_after}' != '00:00'
    ...    DEFECT: today's date with a past time (00:00) passes validation and would be posted. The time was not corrected and no warning appeared. Nothing was sent (network blocked).

TC15: Text And Emoji Content Passes Validation And Would Post Correctly
    [Documentation]    Title and Contents keep text plus emoji. The form has no image or file upload
    ...                (pushes are text and emoji only). A fully valid form passes the CMS validation and
    ...                would post Title, Contents, Type 3, Category 1, date, time and CPO to
    ...                ${PUSH_POST_ENDPOINT}. The post is captured, NOT sent.
    [Tags]             Smoke    Regression    push_notification    create_form    emoji    positive    p1    severity_high
    Open Push Notification Create Form
    ${files}=    Get Element Count    css=#InsertUpdateNotificationForm input[type=file]
    Should Be Equal As Integers    ${files}    0    The push form has a file/image upload, but pushes should be text and emoji only.
    ${future}=    Get Future Push Date    365
    ${values}=    Get List Items    ${PUSH_CPO}    values=True
    Fill Push Notification Form    title=${PUSH_TEST_TITLE} 🔔    contents=${PUSH_TEST_TEXT}    type=App Notification
    ...    category=Charging    date=${future}    time=10:30    cpo=${values}[0]
    ${title}=    Get Push Field Value    Title
    ${body}=    Get Push Field Value    Contents
    Should Be Equal    ${title}    ${PUSH_TEST_TITLE} 🔔
    Should Be Equal    ${body}    ${PUSH_TEST_TEXT}
    ${calls}=    Click Push Submit Safely
    Capture Page Screenshot    push_tc15_valid_form_captured.png
    ${msgs}=    Get Push Error Messages
    Should Be Empty    ${msgs}    A valid form showed validation errors: ${msgs}
    Length Should Be    ${calls}    1    A valid form should make exactly one post, got: ${calls}
    Should Contain    ${calls}[0][url]    ${PUSH_POST_ENDPOINT}
    ${payload}=    Evaluate    dict(urllib.parse.parse_qsl($calls[0]['body']))    modules=urllib.parse
    Should Be Equal    ${payload}[Title]    ${PUSH_TEST_TITLE} 🔔
    Should Be Equal    ${payload}[Contents]    ${PUSH_TEST_TEXT}
    Should Be Equal    ${payload}[NotificationTypeId]    3
    Should Be Equal    ${payload}[NotificationCategoryId]    1
    Should Be Equal    ${payload}[NotificationDate]    ${future}
    Should Be Equal    ${payload}[SendTime]    10:30
    Should Be Equal    ${payload}[CPOId]    ${values}[0]

TC16: Create A Scheduled Push Notification For A Test CPO (Real Send - Opt In)
    [Documentation]    REAL SEND. Schedules a push about 1 year ahead for ONE test CPO and checks it
    ...                appears under Pending Notifications. The CMS cannot delete it afterwards, so this
    ...                SKIPs unless run with -v PUSH_REAL_SEND:true -v PUSH_TEST_CPO_VALUE:<value>
    ...                (a CPO with no real customers).
    [Tags]             Regression    push_notification    real_send    positive    p2    severity_high
    Skip If    '${PUSH_REAL_SEND}'.lower() != 'true' or not '${PUSH_TEST_CPO_VALUE}'
    ...    Real push send is opt-in (it reaches customers and cannot be deleted). Set PUSH_REAL_SEND:true and PUSH_TEST_CPO_VALUE.
    Open Push Notification List
    ${before}=    Get Push Tile Counts
    Open Push Notification Create Form
    ${future}=    Get Future Push Date    365
    ${stamp}=    Get Current Date    result_format=%d%m%H%M%S
    ${title}=    Set Variable    ${PUSH_TEST_TITLE} ${stamp}
    Fill Push Notification Form    title=${title}    contents=${PUSH_TEST_TEXT}    type=App Notification
    ...    category=Charging    date=${future}    time=10:30    cpo=${PUSH_TEST_CPO_VALUE}
    ${sel}=    Get Selected List Values    ${PUSH_CPO}
    Should Be Equal    ${sel}    ${{[$PUSH_TEST_CPO_VALUE]}}    Exactly the one test CPO must be selected before a real send.
    Submit Push Notification For Real
    Open Push Notification List
    Click Push Status Tile    Pending Notifications
    Wait Until Page Contains    ${title}    timeout=20s
    ${after}=    Get Push Tile Counts
    Should Be True    int($after['Pending Notifications']) == int($before['Pending Notifications']) + 1
    ...    Pending count did not go up by 1 (${before} -> ${after}).
    Capture Page Screenshot    push_tc16_created_pending.png
