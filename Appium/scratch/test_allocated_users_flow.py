import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Close assign dialog
sh("input", "keyevent", "4")
time.sleep(2)

sh("logcat", "-c")
print("Tapping Allocated Users on Card 1 at (991, 1302)...")
sh("input", "tap", "991", "1302")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_alloc_users.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_alloc_users.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_alloc_users.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Allocated Users tap ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "allocated", "user", "dialog", "toast"]):
        try:
            print("  " + l[:140])
        except UnicodeEncodeError:
            print("  " + l.encode('ascii', 'replace').decode('ascii')[:140])
