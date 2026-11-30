import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
# Submit button at (619, 2314)
print("Tapping Submit in Edit Vehicle dialog...")
sh("input", "tap", "619", "2314")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/edit_submit.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/edit_submit.png", r"D:\ElectreeFi\Bugs\scratch_regression\edit_submit.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Edit Submit ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "insertvehicle", "updatevehicle", "toast", "edit"]):
        print("  " + l[:140])
