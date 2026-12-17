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
    # No automation steps exist yet: this used to log three lines and PASS, which reported a check that never ran.
    Skip               Not automated yet: End User edit steps (Manage Users > End Users, filter by VIN, update email / display name / Is Subscriber) still need to be written.
