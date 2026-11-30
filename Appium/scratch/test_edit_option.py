import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Ensure 3 dots are tapped to open menu
print("Opening 3-dots popup menu...")
sh("input", "tap", "1127", "723")
time.sleep(1)

# Tap Edit at (850, 850)
sh("logcat", "-c")
print("Tapping 'Edit' at (850, 850)...")
sh("input", "tap", "850", "850")
time.sleep(2)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_edit.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_edit.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_edit.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after tapping Edit ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "edit", "dialog", "uservehicle", "toast", "activity"]):
        print("  " + l[:140])
