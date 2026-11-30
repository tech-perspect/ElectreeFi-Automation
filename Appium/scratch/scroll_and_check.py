import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Swipe up
sh("input", "swipe", "500", "2000", "500", "800")
time.sleep(2)

sh("uiautomator", "dump", "/sdcard/dump_scrolled.xml")
xml = subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_scrolled.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

print("=== SCROLLED CARDS ===")
for n in re.findall(r'<node[^>]+>', xml):
    for k in ["vehicle_number_val", "vehicle_manufacture_name_val", "vehicle_model_name_val"]:
        if k in n:
            t = re.search(r'text="([^"]*)"', n)
            print(f"{k}: '{t.group(1) if t else ''}'")

subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\scrolled_duplicate_card.png", "wb"))
