import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def dump():
    sh("uiautomator", "dump", "/sdcard/dump_2w.xml")
    return subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_2w.xml"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

print("Tapping 2W (Two-Wheeler) at (259, 765)...")
sh("logcat", "-c")
sh("input", "tap", "259", "765")
time.sleep(2)

xml = dump()
for n in re.findall(r'<node[^>]+>', xml):
    if "manufacturerSpinner" in n or "modelSpinner" in n:
        print(n)

# Open manufacturer spinner
print("Tapping manufacturerSpinner at (619, 1421)...")
sh("input", "tap", "619", "1421")
time.sleep(2)

xml_spin = dump()
subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/2w_manufacturers.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/2w_manufacturers.png", r"D:\ElectreeFi\Bugs\scratch_regression\2w_manufacturers.png"])

print("\n--- Manufacturers listed under 2W ---")
for n in re.findall(r'<node[^>]+>', xml_spin):
    t = re.search(r'text="([^"]+)"', n)
    if t and t.group(1) not in ["Edit Vehicle", "Select Vehicle Types", "Vehicle Number", "Manufacturer*"]:
        print("  ", t.group(1))
