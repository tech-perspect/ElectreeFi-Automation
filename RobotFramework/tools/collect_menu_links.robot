*** Settings ***
Documentation    Helper (not a test suite): logs in and saves every sidebar menu link to ${OUTPUT DIR}/menu_links.json,
...              the input for tools/generate_menu_link_tests.py.
Library          OperatingSystem
Library          ../resources/MenuLinkChecker.py
Resource         ../resources/common_keywords.robot
Resource         ../resources/pages/login_page.robot
Resource         ../config/test_config.robot
Test Teardown    Close Application Browser
Test Tags        nobug

*** Test Cases ***
Collect Sidebar Menu Links
    Login To Portal
    Wait Until Page Contains Element    css:a[id^='SuperParent_']    timeout=${DEFAULT_TIMEOUT}
    Set Selenium Timeout    300s
    ${script}=    Get File    ${CURDIR}/../resources/js/check_menu_links.js
    ${links}=    Execute Async Javascript    ${script}    ARGUMENTS    ALL
    Create File    ${OUTPUT DIR}/menu_links.json    ${links}    encoding=UTF-8
    Log To Console    \nSaved menu links to ${OUTPUT DIR}${/}menu_links.json
