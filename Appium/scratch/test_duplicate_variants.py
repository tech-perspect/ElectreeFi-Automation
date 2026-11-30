import subprocess
import time
import re
import json

SERIAL = "10.158.61.9:5037"

def tap(x, y):
    subprocess.run(["adb", "-s", SERIAL, "shell", "input", "tap", str(x), str(y)])

def text(s):
    subprocess.run(["adb", "-s", SERIAL, "shell", "input", "text", s.replace(" ", "%s")])

# Tap Add Vehicle FAB: (1107, 2485)
print("Tapping Add Vehicle (+)...")
tap(1107, 2485)
time.sleep(2)

# Tap registration number field: (619, 1135)
print("Entering 'HR88A9216 ' (with trailing space)...")
tap(619, 1135)
time.sleep(1)
text("HR88A9216%s") # with trailing space
time.sleep(1)

# Tap Manufacturer: (619, 1420)
print("Tapping Manufacturer...")
tap(619, 1420)
time.sleep(2)

# Select HYUNDAI or KIA or MG: let's pick 3rd or 4th item: (619, 1850)
tap(619, 1850)
time.sleep(2)

# Tap Model: (619, 1700)
tap(619, 1700)
time.sleep(2)

# Select first model: (619, 1850)
tap(619, 1850)
time.sleep(2)

# Clear logcat
subprocess.run(["adb", "-s", SERIAL, "shell", "logcat", "-c"])

# Tap Submit: (619, 2314)
print("Tapping Submit...")
tap(619, 2314)
time.sleep(3)

# Dump logcat
log = subprocess.run(["adb", "-s", SERIAL, "shell", "logcat", "-d", "-v", "threadtime"], capture_output=True, text=True, errors="replace").stdout
for line in log.splitlines():
    if "okhttp.OkHttpClient" in line or "toast" in line.lower() or "insertvehicle" in line.lower():
        print(line[:150])
