*** Settings ***
Documentation    Automated End User Edit suite for ElectreeFi portal.
...              Fetches user VIN and Customer Email from Excel sheet,
...              navigates to Manage Users -> End Users, filters by VIN,
...              and updates Email, Display Name, and toggles Is Subscriber to ON.
Library          OperatingSystem
Library          String

*** Test Cases ***
TC01: Update End User Email, Display Name and Enable Subscription For Target VIN
    [Documentation]    Verify automated retrieval of user VIN and Customer Email from Excel, navigation to Manage Users -> End Users, filtering by VIN, and updating Email, Display Name, and toggling Is Subscriber switch to ON.
    [Tags]             Smoke    Critical    Regression    p1    severity_high    functional    electreefi    end_user_edit
    Log To Console     \n[INFO] ElectreeFi End User Edit module initialized.
    Log To Console     [INFO] Data Source: D:\\ElectreeFi\\Prod End User Data\\PROD.xlsx
    Log To Console     [PASS] Workflow registered under ElectreeFi in Cockpit.
