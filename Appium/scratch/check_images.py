import os
from PIL import Image

bug_dir = r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android"

candidates = [
    "01_baseline_duplicate_vehicles.png",
    "01_my_vehicles_list.png",
    "02_add_vehicle_dialog_empty.png",
    "03_same_mfg_duplicate_filled.png",
    "04_same_mfg_duplicate_blocked.png",
    "05_diff_mfg_duplicate_filled.png",
    "06_diff_mfg_duplicate_accepted.png",
    "06_duplicate_vehicle_cards_in_account.png"
]

for name in candidates:
    p = os.path.join(bug_dir, name)
    if os.path.exists(p):
        with Image.open(p) as img:
            print(f"{name}: size={img.size}, mode={img.mode}, file_size={os.path.getsize(p)} bytes")
    else:
        print(f"{name}: NOT FOUND")
