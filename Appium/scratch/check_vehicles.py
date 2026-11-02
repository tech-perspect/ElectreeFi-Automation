import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Close dialog
sh("input", "keyevent", "111") # Back key or tap closeDialog
time.sleep(2)

# Dump UI
sh("uiautomator", "dump", "/sdcard/dump_curr.xml")
xml = subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_curr.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

print("=== UserVehicleListActivity Content ===")
for n in re.findall(r'<node[^>]+>', xml):
    for k in ["vehicle_number_val", "vehicle_manufacture_name_val", "vehicle_model_name_val", "deleteBtn", "defaultVehicleBtn"]:
        if k in n:
            t = re.search(r'text="([^"]*)"', n)
            print(f"{k}: '{t.group(1) if t else ''}'")

# Take screenshot
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\my_vehicles_dump.png", "wb"))
