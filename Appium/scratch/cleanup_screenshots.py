import os
import shutil
from pathlib import Path

bug_dir = Path(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android")
raw_dir = bug_dir / "raw_captures"
raw_dir.mkdir(exist_ok=True)

# Move all existing .png files to raw_dir first
for p in list(bug_dir.glob("*.png")):
    target = raw_dir / p.name
    shutil.move(str(p), str(target))
    print(f"Moved to raw: {p.name}")

# Now define exactly 6 selected screenshots to keep in bug root
selected_map = {
    "01_my_vehicles_baseline.png": raw_dir / "01_my_vehicles_list.png",
    "02_add_vehicle_dialog.png": raw_dir / "02_add_vehicle_dialog_empty.png",
    "03_same_mfg_duplicate_blocked.png": raw_dir / "04_same_mfg_duplicate_blocked.png",
    "04_diff_mfg_duplicate_filled.png": raw_dir / "05_diff_mfg_duplicate_filled.png",
    "05_diff_mfg_duplicate_accepted.png": raw_dir / "06_diff_mfg_duplicate_accepted.png",
    "06_duplicate_vehicle_cards_in_account.png": raw_dir / "06_duplicate_vehicle_cards_in_account.png"
}

for dst_name, src_path in selected_map.items():
    dst_path = bug_dir / dst_name
    shutil.copy2(str(src_path), str(dst_path))
    print(f"Copied clean: {src_path.name} -> {dst_name}")

print("\n--- Final PNG files in bug directory ---")
remaining = list(bug_dir.glob("*.png"))
print(f"Total PNG count: {len(remaining)}")
for p in sorted(remaining):
    print(" ", p.name)
