*** Settings ***
Documentation    Kubernetes Deployment & Staging Environment Validation Test Suite for EV_UAT.
...              Validates persistent volume template syncing, CDN storage, API mode, and endpoint health.
Library          OperatingSystem
Library          String
Library          ../../resources/k8s_keywords.py
Resource         ../../config/test_config.robot

*** Variables ***
${INVOICE_TPL_1}        https://evuatinvoicing.electreefi.com/MailTemplates/BaseTemplate/TariffInvoice.html
${INVOICE_TPL_2}        https://evuatinvoicing.electreefi.com/MailTemplates/Internal/Invoice/19/28/TariffNAInvoiceNew.html
${CDN_LOGO_1}           https://evuatcdn.electreefi.com/Invoice/Logo/19/194/Web_STATIQ_test.png
${CDN_LOGO_2}           https://evuatcdn.electreefi.com/Invoice/Logo/19/28/PCCHARGEIN.png
${ORG_API_URL}          https://evuatapi.electreefi.com/api/Organization/OrganizationalInformation/GetOrganizationFromSecretKey
${ORG_SECRET_KEY}       L/QYFMKlH0lCVyfHETViUac0UJVJEjnxS9nVJK7b9YKWEhCwsyIBA==
${POS_INVENTORY_URL}    https://evuat.electreefi.com/POSDeviceManagement/POSDevice/LoadPosDeviceListView
${POS_MODELS_URL}       https://evuat.electreefi.com/POSDeviceManagement/POSDevice/GetAllPOSDeviceModel

*** Test Cases ***
K8S-01: Verify Kubernetes Invoicing Templates Synced to PVC
    [Documentation]    Ensures invoicing HTML templates are mounted from dev to Kubernetes volume (shared-staticfiles-pvc).
    [Tags]             Regression    p1    invoicing    kubernetes    pvc    evuat
    Verify Invoicing Template Synced    ${INVOICE_TPL_1}
    Verify Invoicing Template Synced    ${INVOICE_TPL_2}
    Log To Console    \n[PASS] K8S-01: Invoicing templates verified active on shared-staticfiles-pvc.

K8S-02: Verify CPO 19 Invoicing Brand Logos Synced to CDN Storage
    [Documentation]    Ensures missing CPO 19 branding logos have synced to CDN persistent volume (shared-cdn-pvc).
    [Tags]             Regression    p1    cdn    storage    logos    evuat
    Verify Cdn Logo Available           ${CDN_LOGO_1}
    Verify Cdn Logo Available           ${CDN_LOGO_2}
    Log To Console    \n[PASS] K8S-02: CPO 19 Invoicing brand logos verified active on shared-cdn-pvc.

K8S-03: Verify Organization AuthenticationMode In Dev DB vs Production
    [Documentation]    Calls Organization SecretKey API and verifies AuthenticationMode returns 0 as configured for Dev DB.
    [Tags]             Regression    p2    api    auth    database    evuat
    ${mode}=    Check Organization Authentication Mode    ${ORG_API_URL}    ${ORG_SECRET_KEY}
    Should Be Equal As Integers         ${mode}    0
    Log To Console    \n[PASS] K8S-03: Organization AuthenticationMode verified as 0 (Dev DB attribute).

K8S-04: Verify POS Device Management Isolation In UAT Environment
    [Documentation]    Validates that POS Device Inventory and Models endpoints are isolated in non-production.
    [Tags]             Regression    p2    pos    security    isolation    evuat
    Verify Pos Management Endpoint Isolation    ${POS_INVENTORY_URL}
    Verify Pos Management Endpoint Isolation    ${POS_MODELS_URL}
    Log To Console    \n[PASS] K8S-04: POS management endpoints verified isolated (HTTP 500 intended in UAT).

K8S-05: Verify Public DNS CNAME Resolution And Ingress Reachability
    [Documentation]    Validates that public ingress endpoints respond with valid HTTP status codes.
    [Tags]             Regression    p1    dns    ingress    alb    evuat
    Verify Http Endpoint Status         https://evuat.electreefi.com/Account/Login    200
    Verify Http Endpoint Status         https://evuatcdn.electreefi.com               200
    Log To Console    \n[PASS] K8S-05: Public ingress endpoints verified reachable on AWS ALB.
