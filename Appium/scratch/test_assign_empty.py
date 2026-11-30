import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping Search with empty mobile number at (1102, 1412)...")
sh("input", "tap", "1102", "1412")
time.sleep(2)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/assign_empty_search.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/assign_empty_search.png", r"D:\ElectreeFi\Bugs\scratch_regression\assign_empty_search.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Empty Search ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "toast", "user", "error", "exception"]):
        print("  " + l[:140])
