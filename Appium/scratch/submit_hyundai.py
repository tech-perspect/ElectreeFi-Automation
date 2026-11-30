import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def tap(x, y):
    print(f"Tap ({x}, {y})")
    subprocess.run(["adb", "-s", SERIAL, "shell", "input", "tap", str(x), str(y)])

# Tap Model spinner (bounds around y=1910)
print("Tapping Model spinner...")
tap(619, 1910)
time.sleep(2)

# Dump dropdown options
xml = subprocess.run(["adb", "-s", SERIAL, "exec-out", "uiautomator", "dump", "/dev/tty"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
xml2 = subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/window_dump.xml"],
                      capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

print("Model dropdown items:")
for n in re.findall(r'<node[^>]+>', xml2):
    t_m = re.search(r'text="([^"]+)"', n)
    if t_m:
        print(f"  Option: '{t_m.group(1)}'")

# Tap first model (around y=1850)
print("Selecting first model...")
tap(619, 1850)
time.sleep(2)

# Take screenshot before submit
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\05_hyundai_duplicate_filled.png", "wb"))
print("Saved 05_hyundai_duplicate_filled.png")

# Clear logcat
subprocess.run(["adb", "-s", SERIAL, "shell", "logcat", "-c"])

# Tap Submit button (bounds [140,2230][1099,2398] -> center 619, 2314)
print("Tapping Submit button at (619, 2314)...")
tap(619, 2314)
time.sleep(4)

# Take screenshot after submit
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\06_after_submit_hyundai.png", "wb"))
print("Saved 06_after_submit_hyundai.png")

# Dump logcat
log = subprocess.run(["adb", "-s", SERIAL, "shell", "logcat", "-d", "-v", "threadtime"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

for line in log.splitlines():
    if any(k in line.lower() for k in ["okhttp.okhttpclient", "insertvehicledetail", "toast", "uservehicledetail"]):
        print("LOG: " + line[:150])
