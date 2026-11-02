import os
from PIL import Image

bug_dir = r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android"

files_to_check = [
    "01_baseline_vehicles.png",
    "01_my_vehicles_list.png",
    "02_add_vehicle_dialog_empty.png",
    "02_same_manufacturer_form_filled.png",
    "03_same_manufacturer_blocked_result.png",
    "05_same_mfg_duplicate_filled.png",
    "04_same_mfg_duplicate_blocked.png",
    "05_diff_mfg_duplicate_filled.png",
    "06_diff_mfg_duplicate_accepted.png",
    "06_duplicate_vehicle_cards_in_account.png",
    "09_my_vehicles_final_with_duplicate.png"
]

for f in files_to_check:
    p = os.path.join(bug_dir, f)
    if os.path.exists(p):
        try:
            with Image.open(p) as img:
                print(f"OK: {f} (size={img.size})")
        except Exception as e:
            print(f"CORRUPT: {f} ({e})")
    else:
        print(f"MISSING: {f}")
