*** Settings ***
Documentation    Locators for the ElectreeFi Login Page including validation errors and alerts.

*** Variables ***
# Form Fields
${LOGIN_USERNAME_INPUT}         id:LoginId
${LOGIN_PASSWORD_INPUT}         id:password-field
${LOGIN_SIGN_IN_BUTTON}         xpath://input[@value='Sign In']
${PASSWORD_TOGGLE_BUTTON}       xpath://*[contains(@class,'toggle-password')]
${GUEST_USER_CHECKBOX}          id:IsGuestUser

# Client-Side Field Validation Messages
${LOGIN_USERNAME_ERROR}         xpath://span[contains(@class,'errorMessage') and contains(.,'Login ID is Mandatory')]
${LOGIN_PASSWORD_ERROR}         xpath://span[contains(@class,'errorMessage') and contains(.,'Password is Mandatory')]

# Server-Side Alert Modal
${LOGIN_ALERT_MODAL}            xpath://div[contains(@class,'modal-dialog')]
${LOGIN_ALERT_MESSAGE}          xpath://p[contains(@class,'messagePara')]
${LOGIN_ALERT_OK_BUTTON}        xpath://button[contains(@class,'alertButtons')]
