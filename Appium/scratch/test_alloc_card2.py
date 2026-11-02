import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

sh("logcat", "-c")
print("Tapping Allocated Users on Card 2 at (991, 1985)...")
sh("input", "tap", "991", "1985")
time.sleep(2)

log = sh("logcat", "-d", "-v", "threadtime")
print("Logcat:")
for l in log.splitlines():
    if any(k in l.lower() for k in ["allocated", "click", "toast", "uservehicle"]):
        try:
            print("  " + l[:140])
        except UnicodeEncodeError:
            print("  " + l.encode('ascii', 'replace').decode('ascii')[:140])
