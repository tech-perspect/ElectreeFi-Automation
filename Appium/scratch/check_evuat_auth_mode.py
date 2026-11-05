import json
import requests
import urllib3
urllib3.disable_warnings()

url = "https://evuatapi.electreefi.com/api/Organization/OrganizationalInformation/GetOrganizationFromSecretKey"
payload = {
    "CustomerSecretKey": "LVQYFMKlH0IVCVYfHETViUac0UJVJEjnxS9nVJK7b9YKWEhCwsyIBA==",
    "FilterKey": "",
    "ActionID": 2,
    "StatusID": 1
}

try:
    res = requests.post(url, json=payload, verify=False, timeout=10)
    print("STATUS_CODE:", res.status_code)
    try:
        data = res.json()
        print("RESPONSE_JSON:", json.dumps(data, indent=2))
        print("AuthenticationMode:", data.get("AuthenticationMode") or data.get("data", {}).get("AuthenticationMode"))
    except Exception as je:
        print("RAW_TEXT:", res.text[:500])
except Exception as e:
    print("ERROR:", e)
