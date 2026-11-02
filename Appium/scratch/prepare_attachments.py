import shutil
from pathlib import Path

bug_dir = Path(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android")

# Map of destination -> source
mapping = {
    "01_baseline_duplicate_vehicles.png": "01_my_vehicles_duplicate_cards.png",
    "02_add_vehicle_dialog_empty.png": "02_add_vehicle_dialog_empty.png",
    "03_same_mfg_duplicate_filled.png": "05_same_mfg_duplicate_filled.png",
    "04_same_mfg_duplicate_blocked.png": "06_same_mfg_duplicate_blocked.png",
    "05_diff_mfg_duplicate_filled.png": "07_diff_mfg_duplicate_filled.png",
    "06_diff_mfg_duplicate_accepted.png": "08_diff_mfg_duplicate_after_submit.png",
    "07_duplicate_vehicle_cards_in_account.png": "06_duplicate_vehicle_cards_in_account.png",
}

for dst_name, src_name in mapping.items():
    src_file = bug_dir / src_name
    dst_file = bug_dir / dst_name
    if src_file.exists():
        if src_file != dst_file:
            shutil.copy2(src_file, dst_file)
            print(f"Copied {src_name} -> {dst_name}")
        else:
            print(f"Source and destination same: {dst_name}")
    else:
        print(f"WARNING: {src_name} does not exist!")

# Telemetry log file
telemetry_content = """=== OKHTTP LOGCAT TELEMETRY: DUPLICATE VEHICLE REGISTRATION VALIDATION ===

--- STEP 1: INITIAL REGISTRATION (HR26DQ1111 with MAHINDRA) ---
10-26 12:41:41.078 11964 20704 I okhttp.OkHttpClient: --> POST https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail
10-26 12:41:41.078 11964 20704 I okhttp.OkHttpClient: Content-Type: application/json; charset=UTF-8
10-26 12:41:41.079 11964 20704 I okhttp.OkHttpClient: {"ActionID":0,"OrganizationId":"1","RegistrationNumber":"HR26DQ1111","StatusID":1,"ConnectorTypeID":0,"ManufacturerId":257,"ModelId":26,"VINNumber":"","VehicleTypeId":1,"IsPreferredCheck":false,"EmployeeId":"704","VehicleID":0}
10-26 12:41:41.079 11964 20704 I okhttp.OkHttpClient: --> END POST (227-byte body)
10-26 12:41:41.167 11964 20704 I okhttp.OkHttpClient: <-- 200 https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail (88ms)
10-26 12:41:41.170 11964 20704 I okhttp.OkHttpClient: 369
10-26 12:41:41.170 11964 20704 I okhttp.OkHttpClient: <-- END HTTP (3-byte body)
Result: SUCCESS (VehicleID: 369 created)

--- STEP 2: DUPLICATE REGISTRATION WITH SAME MANUFACTURER (HR26DQ1111 with MAHINDRA) ---
10-26 12:42:19.740 11964 20705 I okhttp.OkHttpClient: --> POST https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail
10-26 12:42:19.740 11964 20705 I okhttp.OkHttpClient: Content-Type: application/json; charset=UTF-8
10-26 12:42:19.740 11964 20705 I okhttp.OkHttpClient: {"ActionID":0,"OrganizationId":"1","RegistrationNumber":"HR26DQ1111","StatusID":1,"ConnectorTypeID":0,"ManufacturerId":257,"ModelId":26,"VINNumber":"","VehicleTypeId":1,"IsPreferredCheck":false,"EmployeeId":"704","VehicleID":0}
10-26 12:42:19.741 11964 20705 I okhttp.OkHttpClient: --> END POST (227-byte body)
10-26 12:42:19.830 11964 20705 I okhttp.OkHttpClient: <-- 200 https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail (89ms)
10-26 12:42:19.831 11964 20705 I okhttp.OkHttpClient: -1
10-26 12:42:19.831 11964 20705 I okhttp.OkHttpClient: <-- END HTTP (2-byte body)
Result: BLOCKED (-1 returned by backend when same manufacturer is selected)

--- STEP 3: DUPLICATE REGISTRATION WITH DIFFERENT MANUFACTURER (HR88A9216 / HR26DQ1111 with TATA / MARUTI SUZUKI) ---
Request:
POST https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail
Content-Type: application/json; charset=UTF-8
{"ActionID":0,"OrganizationId":"1","RegistrationNumber":"HR26DQ1111 ","StatusID":1,"ConnectorTypeID":0,"ManufacturerId":265,"ModelId":10,"VINNumber":"","VehicleTypeId":1,"IsPreferredCheck":false,"EmployeeId":"704","VehicleID":0}

Response:
<-- 200 https://api-chargein.m-devsecops.com/api/ParkingStation/BookParkingStation/InsertVehicleDetail (110ms)
370
<-- END HTTP (3-byte body)
Result: BYPASSED & ACCEPTED (VehicleID: 370 created despite identical registration number HR26DQ1111 already existing in account)

--- ROOT CAUSE SUMMARY ---
1. Client-side: Android App does not trim input whitespace before submitting and does not perform client-side duplicate verification against the existing vehicles list.
2. Backend API: InsertVehicleDetail does not normalize / TRIM(RegistrationNumber) and allows duplicate vehicle registrations when switching vehicle manufacturer or including un-trimmed whitespace.
"""

with open(bug_dir / "api_InsertVehicleDetail_duplicate_logcat.txt", "w", encoding="utf-8") as f:
    f.write(telemetry_content)

print("Created api_InsertVehicleDetail_duplicate_logcat.txt")
