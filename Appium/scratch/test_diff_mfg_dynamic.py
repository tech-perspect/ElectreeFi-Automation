import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"
out_dir = r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android"
TEST_REG = "HR26DQ1111"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def tap(x, y):
    print(f"Tap ({x}, {y})")
    sh("input", "tap", str(x), str(y))

def text(s):
    print(f"Type: {s}")
    sh("input", "text", s.replace(" ", "%s"))

def dump():
    sh("uiautomator", "dump", "/sdcard/dump_dyn.xml")
    return subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_dyn.xml"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def screencap(path):
    subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
                   stdout=open(path, "wb"))

def get_node_center(xml, rid=None, text_val=None):
    for n in re.findall(r'<node[^>]+>', xml):
        rid_match = True if not rid else (f'resource-id="{rid}"' in n)
        text_match = True if not text_val else (f'text="{text_val}"' in n)
        if rid_match and text_match:
            b_m = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n)
            if b_m:
                cx = (int(b_m.group(1)) + int(b_m.group(3))) // 2
                cy = (int(b_m.group(2)) + int(b_m.group(4))) // 2
                return cx, cy
    return None

print(f"\n=======================================================")
print(f"STEP: Adding DUPLICATE vehicle {TEST_REG} with TATA")
print(f"=======================================================")

xml = dump()
# Check if dialog is open
reg_center = get_node_center(xml, rid="com.mahendra.chargin:id/addregistrationnumbertxt")
if not reg_center:
    print("Opening Add Vehicle dialog...")
    fab = get_node_center(xml, rid="com.mahendra.chargin:id/add_vehicle_btn")
    if not fab:
        fab = (1107, 2485)
    tap(fab[0], fab[1])
    time.sleep(2)
    xml = dump()
    reg_center = get_node_center(xml, rid="com.mahendra.chargin:id/addregistrationnumbertxt")

# Enter registration number
print(f"Entering registration number {TEST_REG} at {reg_center}...")
tap(reg_center[0], reg_center[1])
time.sleep(1)
text(TEST_REG)
time.sleep(1)
sh("input", "keyevent", "111")
time.sleep(1)

# Select Manufacturer = TATA
xml = dump()
mfg_center = get_node_center(xml, rid="com.mahendra.chargin:id/manufacturerSpinner")
print(f"Tapping Manufacturer Spinner at {mfg_center}...")
tap(mfg_center[0], mfg_center[1])
time.sleep(2)

xml = dump()
tata_center = get_node_center(xml, text_val="TATA")
print(f"Selecting TATA at {tata_center}...")
tap(tata_center[0], tata_center[1])
time.sleep(2)

# Select Model
xml = dump()
model_center = get_node_center(xml, rid="com.mahendra.chargin:id/modelSpinner")
print(f"Tapping Model Spinner at {model_center}...")
tap(model_center[0], model_center[1])
time.sleep(2)

xml = dump()
# Find first option in popup that is not 'Select Model'
model_opt_center = None
model_opt_name = ""
for n in re.findall(r'<node[^>]+>', xml):
    t_m = re.search(r'text="([^"]+)"', n)
    if t_m and t_m.group(1).lower() not in ["select model", "select manufacturer", "add vehicle", "submit"]:
        b_m = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n)
        if b_m:
            model_opt_name = t_m.group(1)
            model_opt_center = ((int(b_m.group(1)) + int(b_m.group(3))) // 2,
                                (int(b_m.group(2)) + int(b_m.group(4))) // 2)
            break

print(f"Selecting Model '{model_opt_name}' at {model_opt_center}...")
tap(model_opt_center[0], model_opt_center[1])
time.sleep(2)

# Screenshot filled form
print("Capturing filled duplicate form...")
screencap(f"{out_dir}\\07_diff_mfg_duplicate_filled.png")

# Clear logcat before submit
sh("logcat", "-c")

# Tap Submit
xml = dump()
submit_center = get_node_center(xml, rid="com.mahendra.chargin:id/submitvehiclebtn")
print(f"Tapping Submit at {submit_center}...")
tap(submit_center[0], submit_center[1])
time.sleep(4)

# Screencap after submit
screencap(f"{out_dir}\\08_diff_mfg_duplicate_after_submit.png")

# Capture logcat
log = sh("logcat", "-d", "-v", "threadtime")
with open(f"{out_dir}\\logcat_tata_duplicate.txt", "w", encoding="utf-8") as f:
    f.write(log)

print("\n--- Network Response ---")
for l in log.splitlines():
    if "insertvehicledetail" in l.lower() or "okhttp" in l.lower():
        print("  " + l[:140])

# Close dialog if still open
xml = dump()
close_center = get_node_center(xml, rid="com.mahendra.chargin:id/closeDialog")
if close_center:
    print(f"Dialog still open, closing at {close_center}...")
    tap(close_center[0], close_center[1])
    time.sleep(2)

print("\n--- Final Vehicles in Account ---")
screencap(f"{out_dir}\\09_my_vehicles_final_with_duplicate.png")
xml = dump()
for n in re.findall(r'<node[^>]+>', xml):
    for k in ["vehicle_number_val", "vehicle_manufacture_name_val", "vehicle_model_name_val"]:
        if k in n:
            t = re.search(r'text="([^"]*)"', n)
            print(f"  {k}: {t.group(1) if t else ''}")
