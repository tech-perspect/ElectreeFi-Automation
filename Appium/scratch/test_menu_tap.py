import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def dump():
    sh("uiautomator", "dump", "/sdcard/dump_menu.xml")
    return subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_menu.xml"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Ensure we are in UserVehicleListActivity
focus = sh("dumpsys", "window").splitlines()
for l in focus:
    if "mCurrentFocus" in l:
        print("Current focus:", l.strip())

# Tap vehicle_menu_img on the first card
# In previous dump: vehicle_menu_img bounds="[1075,636][1180,811]" -> center (1127, 723)
sh("logcat", "-c")
print("Tapping vehicle_menu_img at (1127, 723)...")
sh("input", "tap", "1127", "723")
time.sleep(2)

xml = dump()
subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/menu_tap.png"], check=True)
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/menu_tap.png", r"D:\ElectreeFi\Bugs\scratch_regression\menu_tap.png"], check=True)

print("--- Dump after tapping 3 dots ---")
for n in re.findall(r'<node[^>]+>', xml):
    t = re.search(r'text="([^"]*)"', n)
    rid = re.search(r'resource-id="([^"]*)"', n)
    b = re.search(r'bounds="([^"]*)"', n)
    if t and t.group(1):
        print(f"Text: '{t.group(1)}' | rid: '{rid.group(1) if rid else ''}' | bounds: {b.group(1) if b else ''}")

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after tapping 3 dots ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["popup", "menu", "click", "toast", "uservehiclelist"]):
        print(l[:140])
