*** Settings ***
Documentation    Automated test suite for Module 2: Alert Management (Alert Configuration & My Alerts).
Resource         ../../resources/common_keywords.robot
Resource         ../../resources/pages/login_page.robot
Resource         ../../resources/pages/alert_management_page.robot
Resource         ../../config/test_config.robot
Test Teardown    Close Application Browser

*** Test Cases ***
TC01: Navigate To Alert Configuration Page and Verify UI Elements
    [Documentation]    Logs into the portal, navigates to Alert Configuration, and verifies header, status cards, and Create Alert form.
    [Tags]             Smoke    Critical    Regression    alert_management    alert_configuration    ui_verification    p1    severity_high
    Set Selenium Speed                   0.2s

    # Step 1: Login
    Login To Portal

    # Step 2: Navigate to Alert Configuration page directly
    Navigate To Alert Configuration Page Direct
    Verify Alert Configuration Page Loaded
    Capture Page Screenshot              alert_config_page_loaded.png

    # Step 3: Open Create Alert form and verify elements
    Navigate To Create Alert Configuration Form
    Verify Create Alert Configuration Form Elements
    Capture Page Screenshot              alert_create_form_verified.png

    Log To Console                       \n[PASS] TC01: Alert Configuration Page and Create Form UI Elements verified.
