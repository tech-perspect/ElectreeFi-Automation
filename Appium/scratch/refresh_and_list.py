import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Go back to home and re-enter Manage Vehicles to refresh list
sh("input", "keyevent", "4") # Back to More menu
time.sleep(2)
sh("input", "tap", "500", "750") # Manage Vehicles
time.sleep(3)

# Dump UI
sh("uiautomator", "dump", "/sdcard/dump_refresh.xml")
xml = subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_refresh.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

print("=== CURRENT VEHICLES IN APP ===")
cards = []
curr_card = {}
for n in re.findall(r'<node[^>]+>', xml):
    for k in ["vehicle_number_val", "vehicle_manufacture_name_val", "vehicle_model_name_val", "vehicle_capicity_val"]:
        if k in n:
            t = re.search(r'text="([^"]*)"', n)
            val = t.group(1) if t else ""
            if k == "vehicle_number_val" and "vehicle_number_val" in curr_card:
                cards.append(curr_card)
                curr_card = {}
            curr_card[k] = val
if curr_card:
    cards.append(curr_card)

for i, c in enumerate(cards, 1):
    print(f"Vehicle #{i}: Number='{c.get('vehicle_number_val')}', Mfg='{c.get('vehicle_manufacture_name_val')}', Model='{c.get('vehicle_model_name_val')}', Cap='{c.get('vehicle_capicity_val')}'")

subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\live_vehicle_list_duplicates.png", "wb"))
