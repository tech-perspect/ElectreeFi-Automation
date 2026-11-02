import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping 'Mark Preferred' at (800, 1840)...")
sh("input", "tap", "800", "1840")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_preferred.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_preferred.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_preferred.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Mark Preferred ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "preferred", "status", "toast", "uservehicle"]):
        print("  " + l[:140])
