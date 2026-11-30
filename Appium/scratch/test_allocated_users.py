import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping Allocated Users at (991, 1302)...")
sh("input", "tap", "991", "1302")
time.sleep(2)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/alloc_users.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/alloc_users.png", r"D:\ElectreeFi\Bugs\scratch_regression\alloc_users.png"])

sh("uiautomator", "dump", "/sdcard/dump_alloc.xml")
xml = subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_alloc.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

log = sh("logcat", "-d", "-v", "threadtime")
print("\n--- Relevant Logcat ---")
for l in log.splitlines():
    if any(k in l.lower() for k in ["okhttp", "allocated", "user", "dialog", "error", "exception"]):
        print("  " + l[:140])
