import requests
import json
import urllib3
urllib3.disable_warnings()

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJodHRwOi8vc2NoZW1hcy54bWxzb2FwLm9yZy93cy8yMDA1LzA1L2lkZW50aXR5L2NsYWltcy9uYW1laWRlbnRpZmllciI6ImFsUDJndW40V2hBS3RvMU5vd2MvM2c9PSIsIkVtcElEIjoiNzA0IiwiT3JnSUQiOiIxIiwiZGZwIjoiMzg3NURBOUEwM0IyNkQwODFEQjVFM0UxOUQwNzIzMjdBNTVDQTVBQkFBNkMwMDk1RDQ1MjE3NUQ5MDQyOTQxRSIsIklQIjoiOjpmZmZmOjEyNy4wLjAuMSIsIkFQUElEIjoiMCIsIm5iZiI6MTc5MzcwNjgyNSwiZXhwIjoxNzkzNzA4NjI1LCJpc3MiOiJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIiwiYXVkIjpbImh0dHA6Ly8xMjcuMC4wLjE6MTI3Ny8iLCJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIl0sImp0aSI6ImE5M2Y2NThiLWI4ZGUtNDBiNS1iOTlmLTJkMTAxMTE3MzQ5OSJ9.1gQ-paifrKjJsvs4dckeaYDBpfR7otUocIG_RAC0mr8"
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

base = "https://api-chargein.m-devsecops.com/api"

endpoints = [
    f"{base}/ChargingLocation/AppMobile_ChargingStationGetByChargingStationId",
    f"{base}/ChargingLocation/AppMobile_GetChargingStationDetails",
    f"{base}/ChargingLocation/AppMobile_ChargingStationDetailsGetById",
    f"{base}/ChargingLocation/AppMobile_GetChargingStationDetailsByStationId",
    f"{base}/ChargingLocation/AppMobile_GetStationDetails",
    f"{base}/ChargingStation/AppMobile_ChargingStationDetailsGetById",
    f"{base}/ChargingStation/AppMobile_GetChargingStationDetails",
    f"{base}/Charger/AppMobile_GetChargersByStationId",
    f"{base}/Charger/AppMobile_GetChargerDetails",
    f"{base}/EVCharger/AppMobile_GetChargersByStationId",
    f"{base}/ChargingLocation/GetChargingStationInformation",
]

payloads = [
    {"ChargingStationId": 62565, "LocationId": "89", "PartyId": "MPC", "ActionID": 1, "StatusID": 1},
    {"ChargingStationId": 62565, "ActionID": 1, "StatusID": 1},
    {"StationId": 62565, "LocationId": "89"},
    {"ChargingStationId": "62565"},
    {"LocationId": "89"}
]

for ep in endpoints:
    r = requests.post(ep, json=payloads[0], headers=headers, verify=False)
    if r.status_code != 404:
        print(f"FOUND: {ep} -> {r.status_code}")
        print("  Resp:", r.text[:300])
