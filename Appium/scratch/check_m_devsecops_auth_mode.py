import json
import requests
import urllib3
urllib3.disable_warnings()

url = "https://api-chargein.m-devsecops.com/api/Organization/OrganizationalInformation/GetOrganizationFromSecretKey"
payload = {
    "ActionId": "2",
    "CustomerSecretKey": "chargeINn0T3YhponzpkbAYxKbTEuOHu2jh4OG18IcY%3d"
}

try:
    res = requests.post(url, json=payload, verify=False, timeout=10)
    print("STATUS_CODE:", res.status_code)
    try:
        data = res.json()
        print("RESPONSE_JSON:", json.dumps(data, indent=2))
    except Exception as je:
        print("RAW_TEXT:", res.text[:500])
except Exception as e:
    print("ERROR:", e)
