import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping OK on Preferred confirmation at (808, 1467)...")
sh("input", "tap", "808", "1467")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_ok_pref.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_ok_pref.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_ok_pref.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after OK on Preferred ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "preferred", "status", "toast", "uservehicle", "insert", "update"]):
        print("  " + l[:140])
