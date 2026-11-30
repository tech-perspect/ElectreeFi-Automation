import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping vehicle_menu_img at (1127, 723)...")
sh("input", "tap", "1127", "723")
time.sleep(2)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/menu_open.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/menu_open.png", r"D:\ElectreeFi\Bugs\scratch_regression\menu_open.png"])

sh("uiautomator", "dump", "/sdcard/dump_menu2.xml")
xml = subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_menu2.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

print("--- Dump after tap ---")
found_popup = False
for n in re.findall(r'<node[^>]+>', xml):
    t = re.search(r'text="([^"]+)"', n)
    r = re.search(r'resource-id="([^"]+)"', n)
    b = re.search(r'bounds="([^"]+)"', n)
    if t:
        text = t.group(1)
        if any(w in text.lower() for w in ["delete", "edit", "remove", "update", "share", "view"]):
            print(f"FOUND MENU OPTION: '{text}' rid={r.group(1) if r else ''} bounds={b.group(1) if b else ''}")
            found_popup = True

if not found_popup:
    print("NO popup menu options (Delete/Edit) found in UI tree!")

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Relevant Logcat ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["menu", "popup", "click", "toast", "delete", "edit"]):
        print("  " + l[:140])
