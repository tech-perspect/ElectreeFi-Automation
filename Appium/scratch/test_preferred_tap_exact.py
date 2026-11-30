import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping 'Mark Preferred' at (870, 1915)...")
sh("input", "tap", "870", "1915")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_preferred_tap.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_preferred_tap.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_preferred_tap.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Mark Preferred tap ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "preferred", "status", "toast", "uservehicle", "insert", "update"]):
        print("  " + l[:140])
