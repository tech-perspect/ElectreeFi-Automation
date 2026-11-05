import json
import requests
import urllib3
urllib3.disable_warnings()

url = "https://api-chargein.m-devsecops.com/api/ChargingLocation/AppMobile_ChargingStationAutoCompleteGetByFilter"
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJodHRwOi8vc2NoZW1hcy54bWxzb2FwLm9yZy93cy8yMDA1LzA1L2lkZW50aXR5L2NsYWltcy9uYW1laWRlbnRpZmllciI6ImFsUDJndW40V2hBS3RvMU5vd2MvM2c9PSIsIkVtcElEIjoiNzA0IiwiT3JnSUQiOiIxIiwiZGZwIjoiMzg3NURBOUEwM0IyNkQwODFEQjVFM0UxOUQwNzIzMjdBNTVDQTVBQkFBNkMwMDk1RDQ1MjE3NUQ5MDQyOTQxRSIsIklQIjoiOjpmZmZmOjEyNy4wLjAuMSIsIkFQUElEIjoiMCIsIm5iZiI6MTc5MzcwNjgyNSwiZXhwIjoxNzkzNzA4NjI1LCJpc3MiOiJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIiwiYXVkIjpbImh0dHA6Ly8xMjcuMC4wLjE6MTI3Ny8iLCJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIl0sImp0aSI6ImE5M2Y2NThiLWI4ZGUtNDBiNS1iOTlmLTJkMTAxMTE3MzQ5OSJ9.1gQ-paifrKjJsvs4dckeaYDBpfR7otUocIG_RAC0mr8"

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

for q in ["AS", "AS EV", "Free", "Station", "Test", "EV"]:
    payload = {
        "ActionID": 6,
        "StatusID": 1,
        "OrganizationId": "1",
        "CreatedBy": "704",
        "MasterRoleID": "3",
        "FilterKey": q
    }
    r = requests.post(url, json=payload, headers=headers, verify=False)
    print(f"Query: '{q}' -> Status: {r.status_code}, Found: {len(r.json())}")
    for item in r.json()[:5]:
        print("  -", item)
