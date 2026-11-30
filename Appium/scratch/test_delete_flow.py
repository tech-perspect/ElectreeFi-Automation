import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Card 2 3-dots is at (1127, 1510)
print("Tapping 3-dots on Card 2 at (1127, 1510)...")
sh("input", "tap", "1127", "1510")
time.sleep(2)

# In Card 2 popup: Delete was at center (870, 1793)
sh("logcat", "-c")
print("Tapping 'Delete' at (870, 1793)...")
sh("input", "tap", "870", "1793")
time.sleep(3)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/after_delete_tap.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/after_delete_tap.png", r"D:\ElectreeFi\Bugs\scratch_regression\after_delete_tap.png"])

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Logcat after Delete tap ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "delete", "dialog", "toast", "uservehicle"]):
        try:
            print("  " + l[:140])
        except UnicodeEncodeError:
            print("  " + l.encode('ascii', 'replace').decode('ascii')[:140])
