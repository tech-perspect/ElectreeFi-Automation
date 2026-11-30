import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def ensure_user_vehicle_list():
    for _ in range(5):
        focus = sh("dumpsys", "window")
        if "UserVehicleListActivity" in focus:
            print("Already on UserVehicleListActivity!")
            return True
        elif "BottomNavigationBarActivity" in focus:
            # Tap More tab (1116, 2515)
            sh("input", "tap", "1116", "2515")
            time.sleep(2)
            # Tap Manage vehicles (500, 1120)
            sh("input", "tap", "500", "1120")
            time.sleep(3)
        else:
            sh("input", "keyevent", "4") # Back
            time.sleep(2)
    return False

ensure_user_vehicle_list()
focus = sh("dumpsys", "window")
for l in focus.splitlines():
    if "mCurrentFocus" in l:
        print("Final focus:", l.strip())
