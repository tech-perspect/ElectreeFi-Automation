import requests

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJodHRwOi8vc2NoZW1hcy54bWxzb2FwLm9yZy93cy8yMDA1LzA1L2lkZW50aXR5L2NsYWltcy9uYW1laWRlbnRpZmllciI6ImFsUDJndW40V2hBS3RvMU5vd2MvM2c9PSIsIkVtcElEIjoiNzA0IiwiT3JnSUQiOiIxIiwiZGZwIjoiMzg3NURBOUEwM0IyNkQwODFEQjVFM0UxOUQwNzIzMjdBNTVDQTVBQkFBNkMwMDk1RDQ1MjE3NUQ5MDQyOTQxRSIsIklQIjoiOjpmZmZmOjEyNy4wLjAuMSIsIkFQUElEIjoiMCIsIm5iZiI6MTc5Mjk5NzkzMSwiZXhwIjoxNzkyOTk5NzMxLCJpc3MiOiJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIiwiYXVkIjpbImh0dHA6Ly8xMjcuMC4wLjE6MTI3Ny8iLCJodHRwOi8vMTI3LjAuMC4xOjEyNzcvIiwiaHR0cDovLzEyNy4wLjAuMToxMjc3LyJdLCJqdGkiOiIwZjA3YjE2NS0yMmIyLTQ2Y2EtYjRiYi0xNzUwOTUzY2Q4YmUifQ.UZmYusWqP5nSKC4h9OfU0mVWgv4McL0KQF7kfVe5kuE"
url = "https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail"
headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8", "User-Agent": "okhttp/4.9.1"}

def t(reg, mfg=257, model=26):
    payload = {"ActionID":0,"OrganizationId":"1","RegistrationNumber":reg,"StatusID":1,"ConnectorTypeID":0,"ManufacturerId":mfg,"ModelId":model,"VINNumber":"","VehicleTypeId":1,"IsPreferredCheck":False,"EmployeeId":"704","VehicleID":0}
    r = requests.post(url, headers=headers, json=payload)
    print(f"{reg} -> {r.text}")

t("HR26DQ1112")
t("HR26AB1234")
t("DL1CAB1234")
t("MH02CR9999")
