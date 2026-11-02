import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping Assign at (1003, 1609)...")
sh("input", "tap", "1003", "1609")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_assign_tap.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_assign_tap.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_assign_tap.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Assign tap ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "toast", "assign", "error"]):
        try:
            print("  " + l[:140])
        except UnicodeEncodeError:
            print("  " + l.encode('ascii', 'replace').decode('ascii')[:140])
