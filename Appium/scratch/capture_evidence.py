import subprocess
import time

SERIAL = "10.158.61.9:5037"

def tap(x, y):
    subprocess.run(["adb", "-s", SERIAL, "shell", "input", "tap", str(x), str(y)])

def text(s):
    subprocess.run(["adb", "-s", SERIAL, "shell", "input", "text", s.replace(" ", "%s")])

print("Tapping Add Vehicle (+) FAB...")
tap(1107, 2485)
time.sleep(2)

print("Entering registration number HR88A9216...")
tap(619, 1135)
time.sleep(1)
text("HR88A9216")
time.sleep(1)

# Hide keyboard
subprocess.run(["adb", "-s", SERIAL, "shell", "input", "keyevent", "111"])
time.sleep(1)

print("Selecting Manufacturer...")
tap(619, 1625)
time.sleep(2)
# Select MAHINDRA (around y=1630)
tap(619, 1630)
time.sleep(2)

print("Selecting Model...")
tap(619, 1910)
time.sleep(2)
# Select model
tap(619, 2100)
time.sleep(2)

print("Taking screenshot of filled dialog...")
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\02_add_vehicle_dialog_duplicate_entry.png", "wb"))

print("Tapping Submit...")
tap(619, 2314)
time.sleep(3)

print("Taking screenshot after submit...")
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\03_after_submit_attempt.png", "wb"))

# Close dialog if still open
tap(1035, 392)
time.sleep(2)

print("Taking final screenshot of My Vehicles list...")
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\04_my_vehicles_showing_duplicates.png", "wb"))
print("Done!")
