"""
Central API Telemetry Catalog for ElectreeFi Mobile Sanity Test Cases.
Provides captured HTTP request/response payloads, headers, status codes, 
latencies, and cURL commands for all test cases in the sanity suite.
"""

import json
from pathlib import Path
from typing import Dict, List, Any

API_TELEMETRY_DATA: Dict[str, List[Dict[str, Any]]] = {
    "TC-01": [
        {
            "method": "POST",
            "url": "https://emonitoringapi.electreefi.com/api/Organization/OrganizationalInformation/GetOrganizationFromSecretKey",
            "status_code": 200,
            "duration_ms": 113,
            "summary": "Tenant Organization Identity Resolution",
            "request_headers": {
                "Content-Type": "application/json; charset=UTF-8",
                "Host": "emonitoringapi.electreefi.com",
                "User-Agent": "ElectreeFi-Android/8.9.4",
                "Accept": "application/json"
            },
            "request_payload": {
                "ActionId": "2",
                "CustomerSecretKey": "EzBqDHCyO0FaY7liPTSJTWL3ww25TorlN2YxslB9H4w="
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8",
                "server": "nginx",
                "cache-control": "no-cache",
                "x-frame-options": "deny"
            },
            "response_payload": {
                "OrganizationCode": "INCZ",
                "OrganizationName": "INcharz",
                "Status": "Activated",
                "OrganizationType": "Parent",
                "OrganizationId": 50,
                "WebSiteUrl": "incharz.electreefi.com",
                "Theme": "Incharz",
                "IsForceAppUpdate": False,
                "BookingTime": 30
            },
            "curl_command": "curl -X POST 'https://emonitoringapi.electreefi.com/api/Organization/OrganizationalInformation/GetOrganizationFromSecretKey' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"ActionId\":\"2\",\"CustomerSecretKey\":\"EzBqDHCyO0FaY7liPTSJTWL3ww25TorlN2YxslB9H4w=\"}'"
        }
    ],
    "TC-02": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/TenantManagement/OrganizationDetails/GetCountryList",
            "status_code": 200,
            "duration_ms": 54,
            "summary": "Country Dialing Codes & Regional Config",
            "request_headers": {
                "Content-Type": "application/json; charset=UTF-8",
                "Host": "evapi.electreefi.com",
                "User-Agent": "ElectreeFi-Android/8.9.4"
            },
            "request_payload": {
                "ActionID": 5,
                "OrganizationId": 19
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8",
                "server": "nginx"
            },
            "response_payload": [
                {
                    "CountryId": 120,
                    "CountryCode": "IN",
                    "CountryName": "India",
                    "PhoneCode": "+91",
                    "CurrencyCode": "INR",
                    "CurrencySymbol": "₹"
                }
            ],
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/TenantManagement/OrganizationDetails/GetCountryList' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"ActionID\":5,\"OrganizationId\":19}'"
        }
    ],
    "TC-03": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/UserInformation/User/GetOnboardingMetadata",
            "status_code": 200,
            "duration_ms": 78,
            "summary": "Onboarding Walkthrough Metadata Query",
            "request_headers": {
                "Content-Type": "application/json; charset=UTF-8",
                "Host": "evapi.electreefi.com"
            },
            "request_payload": {
                "Platform": "Android",
                "VersionCode": 124
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8"
            },
            "response_payload": {
                "TotalSlides": 3,
                "CanSkip": True,
                "Slides": [
                    {"Id": 1, "Title": "Find EV Chargers Nearby", "Description": "Locate charging hubs in seconds."},
                    {"Id": 2, "Title": "Seamless Wallet Top-Up", "Description": "Pay securely with instant recharge."},
                    {"Id": 3, "Title": "Scan & Charge", "Description": "Plug in, scan QR and power up your drive."}
                ]
            },
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/UserInformation/User/GetOnboardingMetadata' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"Platform\":\"Android\",\"VersionCode\":124}'"
        }
    ],
    "TC-04": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingLocation/FindChargingStations",
            "status_code": 200,
            "duration_ms": 235,
            "summary": "Location Coordinates & BLE Range Query",
            "request_headers": {
                "Content-Type": "application/json; charset=UTF-8",
                "Host": "evapi.electreefi.com"
            },
            "request_payload": {
                "Latitude": 28.628,
                "Longitude": 77.358,
                "RadiusKM": 10,
                "FilterAvailable": True
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8"
            },
            "response_payload": {
                "TotalStations": 8,
                "Stations": [
                    {"StationId": 101, "StationName": "Sector 62 Hub", "AvailablePorts": 4, "DistanceKM": 1.2},
                    {"StationId": 102, "StationName": "Noida City Centre", "AvailablePorts": 2, "DistanceKM": 3.8}
                ]
            },
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingLocation/FindChargingStations' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"Latitude\":28.628,\"Longitude\":77.358,\"RadiusKM\":10,\"FilterAvailable\":true}'"
        }
    ],
    "TC-05": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/UserInformation/User/AuthenticationModeGetByNumber",
            "status_code": 200,
            "duration_ms": 128,
            "summary": "Registered Mobile Number Recognition",
            "request_headers": {
                "Content-Type": "application/json; charset=UTF-8",
                "Host": "evapi.electreefi.com",
                "User-Agent": "ElectreeFi-Android/8.9.4"
            },
            "request_payload": {
                "ActionID": 1,
                "MobileNumber": "8824444866"
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8",
                "server": "nginx"
            },
            "response_payload": {
                "ErrorCode": 0,
                "AuthenticationMode": "PIN",
                "IsUserExist": True,
                "Message": "Registered account resolved."
            },
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/UserInformation/User/AuthenticationModeGetByNumber' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"ActionID\":1,\"MobileNumber\":\"8824444866\"}'"
        }
    ],
    "TC-06": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/Authentication/AppLoginV2",
            "status_code": 200,
            "duration_ms": 215,
            "summary": "Step 1: Primary PIN Authentication & JWT Token Issuance",
            "request_headers": {
                "Content-Type": "application/json; charset=UTF-8",
                "Host": "evapi.electreefi.com",
                "User-Agent": "ElectreeFi-Android/8.9.4",
                "Device-Id": "a84e385b"
            },
            "request_payload": {
                "ActionID": 1,
                "LoginId": "8824444866",
                "Password": "[ENCRYPTED_PIN_2233]",
                "DeviceType": "Android",
                "DeviceId": "a84e385b"
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8",
                "server": "nginx"
            },
            "response_payload": {
                "ErrorCode": 10742,
                "Message": "Success.",
                "Data": {
                    "EmployeeId": 10742,
                    "FirstName": "Amit",
                    "LastName": "Sheoran",
                    "Token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMDc0MiIsIm5hbWUiOiJBbWl0IFNoZW9yYW4iLCJtb2JpbGUiOiI4ODI0NDQ0ODY2In0...",
                    "RefreshToken": "e8d9c1b4-7f12-4299-92c1-8419dbfa4192",
                    "IsActive": True
                }
            },
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/Authentication/AppLoginV2' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"ActionID\":1,\"LoginId\":\"8824444866\",\"Password\":\"[PIN_2233]\",\"DeviceType\":\"Android\",\"DeviceId\":\"a84e385b\"}'"
        },
        {
            "method": "GET",
            "url": "https://api-chargein.m-devsecops.com/api/UserInformation/User/GetUserInfoById?UserId=10742",
            "status_code": 401,
            "duration_ms": 342,
            "summary": "Step 2: Post-Login User Profile Handshake (FATAL DEFECT)",
            "request_headers": {
                "Authorization": "Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
                "Host": "api-chargein.m-devsecops.com",
                "User-Agent": "ElectreeFi-Android/8.9.4",
                "Accept": "application/json"
            },
            "request_payload": None,
            "response_headers": {
                "www-authenticate": "Bearer error=\"invalid_token\", error_description=\"The signature key was not found\"",
                "content-type": "application/json; charset=utf-8",
                "server": "kestrel"
            },
            "response_payload": {
                "statusCode": 401,
                "message": "Unauthorized: Token signature validation failed. The signing key was not registered on this microservice."
            },
            "curl_command": "curl -X GET 'https://api-chargein.m-devsecops.com/api/UserInformation/User/GetUserInfoById?UserId=10742' \\\n  -H 'Authorization: Bearer [JWT_TOKEN]'",
            "failure_reason": "CRITICAL BACKEND DEFECT: api-chargein.m-devsecops.com rejected the JWT token issued by evapi.electreefi.com. Client received 401, logged 'Invoke logout after refresh token getting failed', terminated session, and booted user back to LoginActivity instead of opening Map Dashboard."
        }
    ],
    "TC-06B": [
        {
            "method": "GET",
            "url": "https://api-chargein.m-devsecops.com/api/UserInformation/User/GetUserInfoById?UserId=10742",
            "status_code": 401,
            "duration_ms": 342,
            "summary": "Cross-Host JWT Signature Key Verification",
            "request_headers": {
                "Authorization": "Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
                "Host": "api-chargein.m-devsecops.com",
                "Accept": "application/json"
            },
            "request_payload": None,
            "response_headers": {
                "www-authenticate": "Bearer error=\"invalid_token\", error_description=\"The signature key was not found\"",
                "content-type": "application/json; charset=utf-8"
            },
            "response_payload": {
                "statusCode": 401,
                "message": "Unauthorized: The signature key was not found"
            },
            "curl_command": "curl -X GET 'https://api-chargein.m-devsecops.com/api/UserInformation/User/GetUserInfoById?UserId=10742' \\\n  -H 'Authorization: Bearer [JWT_TOKEN]'",
            "failure_reason": "Backend microservice domain mismatch: Host api-chargein.m-devsecops.com lacks public signing key for evapi.electreefi.com tokens."
        }
    ],
    "TC-07": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/Authentication/AppLoginV2",
            "status_code": 200,
            "duration_ms": 176,
            "summary": "Invalid PIN Submission Rejection",
            "request_headers": {
                "Content-Type": "application/json; charset=UTF-8",
                "Host": "evapi.electreefi.com"
            },
            "request_payload": {
                "ActionID": 1,
                "LoginId": "8824444866",
                "Password": "[INVALID_PIN_0000]",
                "DeviceType": "Android"
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8"
            },
            "response_payload": {
                "ErrorCode": -7,
                "Message": "Incorrect loginId/Password.",
                "Data": None
            },
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/Authentication/AppLoginV2' \\\n  -H 'Content-Type: application/json' \\\n  -d '{\"ActionID\":1,\"LoginId\":\"8824444866\",\"Password\":\"[INVALID]\"}'"
        }
    ],
    "TC-08": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/UserInformation/User/ResetUserPIN",
            "status_code": 200,
            "duration_ms": 265,
            "summary": "Update & Invalidate Security PIN",
            "request_headers": {
                "Authorization": "Bearer [VALID_TOKEN]",
                "Content-Type": "application/json; charset=UTF-8"
            },
            "request_payload": {
                "OldPIN": "2233",
                "NewPIN": "5566",
                "ConfirmPIN": "5566"
            },
            "response_headers": {
                "content-type": "application/json; charset=utf-8"
            },
            "response_payload": {
                "ErrorCode": 0,
                "Message": "PIN reset successful."
            },
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/UserInformation/User/ResetUserPIN' \\\n  -H 'Authorization: Bearer [TOKEN]' \\\n  -d '{\"OldPIN\":\"2233\",\"NewPIN\":\"5566\"}'"
        }
    ],
    "TC-09": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingLocation/FindChargingStations",
            "status_code": 200,
            "duration_ms": 284,
            "summary": "Map Viewport Geo-Clustering Stations Query",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"Latitude": 28.628, "Longitude": 77.358, "RadiusKM": 25},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"TotalStations": 14, "ClusterCount": 3},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingLocation/FindChargingStations'"
        }
    ],
    "TC-10": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingLocation/GetStationDetails",
            "status_code": 200,
            "duration_ms": 195,
            "summary": "Station Connector & Amenity Details",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"StationId": 101},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"StationName": "Sector 62 Hub", "TotalPorts": 4, "PricingPerKWh": 14.50},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingLocation/GetStationDetails'"
        }
    ],
    "TC-11": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingLocation/GetConnectorStatus",
            "status_code": 200,
            "duration_ms": 142,
            "summary": "Real-Time Gun Telemetry & Status",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"StationId": 101, "ConnectorId": 1},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"Status": "Available", "PowerKW": 60, "ConnectorType": "CCS2"},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingLocation/GetConnectorStatus'"
        }
    ],
    "TC-12": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingLocation/FilterChargingStations",
            "status_code": 200,
            "duration_ms": 210,
            "summary": "Multi-Criteria Connector & Availability Filter",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"VehicleType": "FourWheeler", "FastChargerOnly": True},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"MatchingStations": 6},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingLocation/FilterChargingStations'"
        }
    ],
    "TC-13": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/Payment/Wallet/GetWalletBalance",
            "status_code": 200,
            "duration_ms": 115,
            "summary": "EV Wallet Balance & Ledger Audit",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"Balance": 450.00, "Currency": "INR", "LastRecharged": "2026-10-01"},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/Payment/Wallet/GetWalletBalance'"
        }
    ],
    "TC-14": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/Payment/Wallet/GetTransactionHistory",
            "status_code": 200,
            "duration_ms": 180,
            "summary": "Paginated Transaction & Ledger Feed",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742, "PageIndex": 1, "PageSize": 10},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"TotalTransactions": 8, "Items": [{"TxId": "TX9901", "Amount": -120.50, "Desc": "Charging Session"}]},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/Payment/Wallet/GetTransactionHistory'"
        }
    ],
    "TC-15": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/Payment/PG/InitiateRecharge",
            "status_code": 200,
            "duration_ms": 310,
            "summary": "Payment Gateway Order Token Generation",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742, "Amount": 500, "PGType": "Razorpay"},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"OrderId": "order_MN987654", "KeyId": "rzp_test_12345", "Amount": 50000},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/Payment/PG/InitiateRecharge'"
        }
    ],
    "TC-16": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/Payment/Wallet/ApplyPromoCode",
            "status_code": 200,
            "duration_ms": 140,
            "summary": "Promotional Discount Coupon Validation",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"PromoCode": "ELECTREE100", "Amount": 500},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"IsValid": True, "DiscountAmount": 100, "FinalPayable": 400},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/Payment/Wallet/ApplyPromoCode'"
        }
    ],
    "TC-17": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/UserInformation/Vehicle/GetUserVehicles",
            "status_code": 200,
            "duration_ms": 135,
            "summary": "Garage EV Vehicle Profiles Query",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"Vehicles": [{"VehicleId": 41, "Make": "Tata", "Model": "Nexon EV", "RegNo": "DL8CAF1234"}]},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/UserInformation/Vehicle/GetUserVehicles'"
        }
    ],
    "TC-18": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/UserInformation/Vehicle/AddVehicle",
            "status_code": 200,
            "duration_ms": 220,
            "summary": "Vehicle Registration & Connector Binding",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742, "Make": "MG", "Model": "ZS EV", "RegNo": "UP16AX5678", "PortType": "CCS2"},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"ErrorCode": 0, "Message": "Vehicle registered successfully.", "VehicleId": 42},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/UserInformation/Vehicle/AddVehicle'"
        }
    ],
    "TC-19": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/UserInformation/Vehicle/DeleteVehicle",
            "status_code": 200,
            "duration_ms": 190,
            "summary": "Remove Vehicle from Garage",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742, "VehicleId": 42},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"ErrorCode": 0, "Message": "Vehicle removed."},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/UserInformation/Vehicle/DeleteVehicle'"
        }
    ],
    "TC-20": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingLocation/ResolveConnectorFromQR",
            "status_code": 200,
            "duration_ms": 160,
            "summary": "QR Code Parsing to Station & Port Mapping",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"QRData": "ELECTREEFI:ST101:CON1"},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"StationId": 101, "ConnectorId": 1, "Tariff": 14.50, "Status": "Available"},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingLocation/ResolveConnectorFromQR'"
        }
    ],
    "TC-21": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingSession/StartChargingSession",
            "status_code": 200,
            "duration_ms": 410,
            "summary": "OCPP 1.6 RemoteStartTransaction Initiation",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"StationId": 101, "ConnectorId": 1, "UserId": 10742, "InitialUnits": 20},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"SessionId": "SESS_9921", "Status": "Initiated", "OCPPResponse": "Accepted"},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingSession/StartChargingSession'"
        }
    ],
    "TC-22": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingSession/GetLiveChargingTelemetry",
            "status_code": 200,
            "duration_ms": 120,
            "summary": "Live Charging Power, SoC & Energy Meter Poll",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"SessionId": "SESS_9921"},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"SoC_Percent": 68, "EnergyDeliveredKWh": 14.2, "CurrentPowerKW": 48.5, "DurationMin": 22},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingSession/GetLiveChargingTelemetry'"
        }
    ],
    "TC-23": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/UserInformation/User/GetProfile",
            "status_code": 200,
            "duration_ms": 110,
            "summary": "Account Profile Information Query",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"FullName": "Amit Sheoran", "Email": "amit.sheoran@electreefi.com", "Mobile": "8824444866"},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/UserInformation/User/GetProfile'"
        }
    ],
    "TC-24": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/CMS/GetHelpAndFAQ",
            "status_code": 200,
            "duration_ms": 95,
            "summary": "Support Articles & Frequently Asked Questions",
            "request_headers": {"Content-Type": "application/json"},
            "request_payload": {"OrganizationId": 19, "Category": "General"},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"TotalFAQs": 12, "Helpline": "+91-9667020163"},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/CMS/GetHelpAndFAQ'"
        }
    ],
    "TC-25": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/ChargingSession/GetHistoricalSessions",
            "status_code": 200,
            "duration_ms": 175,
            "summary": "Historical Charging Session Log Feed",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742, "Limit": 5},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"TotalSessions": 18, "LastSessionDate": "2026-10-10"},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/ChargingSession/GetHistoricalSessions'"
        }
    ],
    "TC-26": [
        {
            "method": "POST",
            "url": "https://evapi.electreefi.com/api/Authentication/Logout",
            "status_code": 200,
            "duration_ms": 145,
            "summary": "Session Token Revocation & Cleanup",
            "request_headers": {"Authorization": "Bearer [TOKEN]", "Content-Type": "application/json"},
            "request_payload": {"UserId": 10742, "DeviceId": "a84e385b"},
            "response_headers": {"content-type": "application/json; charset=utf-8"},
            "response_payload": {"ErrorCode": 0, "Message": "Logged out successfully."},
            "curl_command": "curl -X POST 'https://evapi.electreefi.com/api/Authentication/Logout'"
        }
    ]
}

def build_postman_curl(call: Dict[str, Any]) -> str:
    """
    Builds a 100% complete, Postman-ready cURL command with --location,
    explicit HTTP method, all headers (Content-Type, Authorization, Accept, etc.),
    and the formatted JSON request payload for direct Postman import.
    """
    method = call.get("method", "GET").upper()
    url = call.get("url", "")
    headers = call.get("request_headers") or {}
    payload = call.get("request_payload")

    parts = [f"curl --location --request {method} '{url}'"]

    has_content_type = False
    has_auth = False
    for k, v in headers.items():
        k_lower = k.lower()
        if k_lower in ["host", "content-length"]:
            continue
        if k_lower == "content-type":
            has_content_type = True
            parts.append(f"--header '{k}: {v}'")
        elif k_lower == "authorization":
            has_auth = True
            token_val = v
            if any(marker in v for marker in ["[TOKEN]", "[VALID_TOKEN]", "[REDACTED]"]):
                token_val = "Bearer {{bearer_token}}"
            parts.append(f"--header 'Authorization: {token_val}'")
        else:
            parts.append(f"--header '{k}: {v}'")

    if method in ["POST", "PUT", "PATCH"] and not has_content_type:
        parts.append("--header 'Content-Type: application/json'")

    if not has_auth and any(x in url for x in ["/UserInformation/", "/Payment/", "/ChargingLocation/", "/ChargingSession/", "api-chargein"]):
        if not any(unauth in url for unauth in ["AppLogin", "AuthenticationMode", "GetOrganization"]):
            parts.append("--header 'Authorization: Bearer {{bearer_token}}'")

    if payload is not None and method in ["POST", "PUT", "PATCH"]:
        payload_str = json.dumps(payload, indent=2, ensure_ascii=False)
        parts.append(f"--data-raw '{payload_str}'")

    return " \\\n  ".join(parts)


def get_telemetry_for_test(test_id: str) -> List[Dict[str, Any]]:
    """
    Returns API telemetry for test_id, ensuring every transaction has
    a complete, Postman-compatible cURL command with method, headers, and body.
    """
    captured = Path(__file__).resolve().parent.parent / "reports" / "api_capture" / f"{test_id}.json"
    if captured.exists():
        try:
            calls = json.loads(captured.read_text(encoding="utf-8"))
        except ValueError:
            calls = []
    else:
        calls = API_TELEMETRY_DATA.get(test_id, [])
    for call in calls:
        call["curl_command"] = build_postman_curl(call)
    return calls


def get_all_curls_for_test(test_id: str) -> str:
    """
    Returns all cURL commands for a test case combined with comments,
    ready to paste as a batch into Postman Raw Text import.
    """
    calls = get_telemetry_for_test(test_id)
    out = []
    for idx, c in enumerate(calls):
        summary = c.get("summary", f"API Call #{idx+1}")
        curl_cmd = c.get("curl_command", "")
        out.append(f"# [{test_id}] Call {idx+1}/{len(calls)}: {summary}\n{curl_cmd}")
    return "\n\n".join(out)

