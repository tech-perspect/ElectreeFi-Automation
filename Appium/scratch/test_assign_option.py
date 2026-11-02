import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Card 1 3-dots is at (1127, 723)
print("Opening 3-dots on Card 1...")
sh("input", "tap", "1127", "723")
time.sleep(2)

# In the top popup [670 to 1200, 800 to 1300], Assign was at y=1210, x=850
sh("logcat", "-c")
print("Tapping 'Assign' at (850, 1210)...")
sh("input", "tap", "850", "1210")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_assign.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_assign.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_assign.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Assign tap ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "assign", "user", "dialog", "toast", "activity"]):
        print("  " + l[:140])
