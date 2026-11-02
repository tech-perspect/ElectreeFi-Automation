import requests
import json

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJodHRwOi8vc2NoZW1hcy54bWxzb2FwLm9yZy93cy8yMDA1LzA1L2lkZW50aXR5L2NsYWltcy9uYW1laWRlbnRpZmllciI6ImFsUDJndW40V2hBS3RvMU5vd2MvM2c9PSIsIkVtcElEIjoiNzA0IiwiT3JnSUQiOiIxIiwiZGZwIjoiMzg3NURBOUEwM0IyNkQwODFEQjVFM0UxOUQwNzIzMjdBNTVDQTVBQkFBNkMwMDk1RDQ1MjE3NUQ5MDQyOTQxRSIsIklQIjoiOjpmZmZmOjEyNy4wLjAuMSIsIkFQUElEIjoiMCIsIm5iZiI6MTc5Mjk5NzkzMSwiZXhwIjoxNzkyOTk5NzMxLCJpc3MiOiJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIiwiYXVkIjpbImh0dHA6Ly8xMjcuMC4wLjE6MTI3Ny8iLCJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIiwiaHR0cDovLzEyNy4wLjAuMToxMjc3LyJdLCJqdGkiOiIwZjA3YjE2NS0yMmIyLTQ2Y2EtYjRiYi0xNzUwOTUzY2Q4YmUifQ.UZmYusWqP5nSKC4h9OfU0mVWgv4McL0KQF7kfVe5kuE"
url = "https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail"
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8", "User-Agent": "okhttp/4.9.1"}

def test_insert(label, reg, mfg_id, model_id, v_type=1):
    payload = {
        "ActionID": 0, "OrganizationId": "1", "RegistrationNumber": reg,
        "StatusID": 1, "ConnectorTypeID": 0, "ManufacturerId": mfg_id,
        "ModelId": model_id, "VINNumber": "", "VehicleTypeId": v_type,
        "IsPreferredCheck": False, "EmployeeId": "704", "VehicleID": 0
    }
    r = requests.post(url, headers=headers, json=payload)
    print(f"{label} -> Status: {r.status_code}, Body: {r.text}")

# Test with a brand new registration number 'DL01EV9999'
NEW_REG = "DL01EV9999"

print("--- NEW REGISTRATION TEST: DL01EV9999 ---")
print("1. Fresh insert DL01EV9999 with MAHINDRA (257, 26):")
test_insert("Step 1 (Mahindra)", NEW_REG, 257, 26)

print("\n2. Duplicate insert DL01EV9999 with SAME MAHINDRA (257, 26):")
test_insert("Step 2 (Same Mfg - Mahindra)", NEW_REG, 257, 26)

print("\n3. Duplicate insert DL01EV9999 with DIFFERENT MFG - TATA (265, 10):")
test_insert("Step 3 (Diff Mfg - Tata)", NEW_REG, 265, 10)

print("\n4. Duplicate insert DL01EV9999 with DIFFERENT MFG - HYUNDAI (267, 28):")
test_insert("Step 4 (Diff Mfg - Hyundai)", NEW_REG, 267, 28)

print("\n5. Duplicate insert with trailing space 'DL01EV9999 ' with MAHINDRA (257, 26):")
test_insert("Step 5 (Trailing space - Mahindra)", NEW_REG + " ", 257, 26)

print("\n6. Duplicate insert with trailing space 'DL01EV9999 ' with TATA (265, 10):")
test_insert("Step 6 (Trailing space - Tata)", NEW_REG + " ", 265, 10)
