import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def tap(x, y):
    print(f"Tap ({x}, {y})")
    subprocess.run(["adb", "-s", SERIAL, "shell", "input", "tap", str(x), str(y)])

# Select 'IONIQ 5' at center of [140,2168][1099,2336] -> (619, 2252)
print("Tapping 'IONIQ 5' at (619, 2252)...")
tap(619, 2252)
time.sleep(2)

# Clear logcat
subprocess.run(["adb", "-s", SERIAL, "shell", "logcat", "-c"])

# Take screenshot before submit
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\03_hyundai_ioniq5_duplicate_filled.png", "wb"))
print("Saved 03_hyundai_ioniq5_duplicate_filled.png")

# Now find where Submit button is located
subprocess.run(['adb', '-s', SERIAL, 'shell', 'uiautomator', 'dump', '/sdcard/dump_filled.xml'])
xml = subprocess.run(['adb', '-s', SERIAL, 'exec-out', 'cat', '/sdcard/dump_filled.xml'],
                     capture_output=True, text=True, encoding='utf-8', errors='replace').stdout

sub_bounds = None
for n in re.findall(r'<node[^>]+>', xml):
    if 'submitvehiclebtn' in n:
        m = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n)
        if m:
            x1, y1, x2, y2 = map(int, m.groups())
            sub_bounds = ((x1 + x2) // 2, (y1 + y2) // 2)

print(f"Submit button center: {sub_bounds}")
if sub_bounds:
    tap(sub_bounds[0], sub_bounds[1])
    time.sleep(4)

# Take screenshot after submit
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\04_after_submit_hyundai_ioniq5.png", "wb"))
print("Saved 04_after_submit_hyundai_ioniq5.png")

# Check logcat for OkHttp InsertVehicleDetail
log = subprocess.run(["adb", "-s", SERIAL, "shell", "logcat", "-d", "-v", "threadtime"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

for line in log.splitlines():
    if "okhttp.OkHttpClient" in line or "insertvehicledetail" in line.lower() or "toast" in line.lower():
        print("LOG: " + line[:150])
