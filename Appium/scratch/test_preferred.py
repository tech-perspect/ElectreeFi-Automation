import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Card 3 3-dots is at (1127, 2192) in previous dump: bounds="[1075,2105][1180,2280]"
print("Opening 3-dots popup on Card 3 (HR26DQ1111) at (1127, 2192)...")
sh("input", "tap", "1127", "2192")
time.sleep(2)

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/card3_menu.png"])
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/card3_menu.png", r"D:\ElectreeFi\Bugs\scratch_regression\card3_menu.png"])

# The menu might open upwards or downwards depending on screen position!
# Let's see where the popup opened for Card 3!
