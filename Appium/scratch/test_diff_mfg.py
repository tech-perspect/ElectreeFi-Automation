import subprocess
import time
import re
import json

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def tap(x, y):
    print(f"Tap ({x}, {y})")
    sh("input", "tap", str(x), str(y))

def text(s):
    print(f"Type: {s}")
    sh("input", "text", s.replace(" ", "%s"))

def dump():
    sh("uiautomator", "dump", "/sdcard/dump_t.xml")
    return subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_t.xml"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def close_dialog_if_open():
    xml = dump()
    m = re.search(r'resource-id="com\.mahendra\.chargin:id/closeDialog"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
    if m:
        cx = (int(m.group(1)) + int(m.group(3))) // 2
        cy = (int(m.group(2)) + int(m.group(4))) // 2
        print(f"Closing dialog at ({cx}, {cy})...")
        tap(cx, cy)
        time.sleep(2)

close_dialog_if_open()

TEST_REG = "DL04EV1234"

print(f"\n=======================================================")
print(f"TEST 1: Adding fresh vehicle {TEST_REG} with MAHINDRA")
print(f"=======================================================")

# Tap Add Vehicle FAB (1107, 2485)
tap(1107, 2485)
time.sleep(2)

# Enter registration number
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/addregistrationnumbertxt"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(1)
    text(TEST_REG)
    time.sleep(1)
    sh("input", "keyevent", "111")
    time.sleep(1)

# Select Manufacturer = MAHINDRA
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/manufacturerSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(2)
    s_xml = dump()
    m_opt = re.search(r'text="MAHINDRA"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    if m_opt:
        tap((int(m_opt.group(1)) + int(m_opt.group(3))) // 2, (int(m_opt.group(2)) + int(m_opt.group(4))) // 2)
        time.sleep(2)

# Select Model = XUV400EL
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/modelSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(2)
    s_xml = dump()
    m_opt = re.search(r'text="XUV400EL"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    if m_opt:
        tap((int(m_opt.group(1)) + int(m_opt.group(3))) // 2, (int(m_opt.group(2)) + int(m_opt.group(4))) // 2)
        time.sleep(2)

# Take screenshot
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\test1_mahindra_filled.png", "wb"))

sh("logcat", "-c")
# Tap Submit
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/submitvehiclebtn"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(4)

subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\test1_mahindra_after_submit.png", "wb"))

log1 = sh("logcat", "-d", "-v", "threadtime")
print("Response for TEST 1 (Mahindra):")
for l in log1.splitlines():
    if "insertvehicledetail" in l.lower() or "okhttp" in l.lower():
        print("  " + l[:140])

close_dialog_if_open()

print(f"\n=======================================================")
print(f"TEST 2: Attempting to add SAME vehicle {TEST_REG} with TATA")
print(f"=======================================================")

# Tap Add Vehicle FAB (1107, 2485)
tap(1107, 2485)
time.sleep(2)

# Enter same registration number
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/addregistrationnumbertxt"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(1)
    text(TEST_REG)
    time.sleep(1)
    sh("input", "keyevent", "111")
    time.sleep(1)

# Select Manufacturer = TATA
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/manufacturerSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(2)
    s_xml = dump()
    m_opt = re.search(r'text="TATA"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    if m_opt:
        tap((int(m_opt.group(1)) + int(m_opt.group(3))) // 2, (int(m_opt.group(2)) + int(m_opt.group(4))) // 2)
        time.sleep(2)

# Select Model = Tata Tiago or Nexon or Harrier
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/modelSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(2)
    s_xml = dump()
    # tap first model option
    opts = re.findall(r'text="([^"]+)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    for opt_t, x1, y1, x2, y2 in opts:
        if opt_t != "Select model":
            print(f"Selecting model: {opt_t}")
            tap((int(x1) + int(x2)) // 2, (int(y1) + int(y2)) // 2)
            time.sleep(2)
            break

# Take screenshot
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\test2_tata_filled.png", "wb"))

sh("logcat", "-c")
# Tap Submit
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/submitvehiclebtn"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    cx = (int(m.group(1)) + int(m.group(3))) // 2
    cy = (int(m.group(2)) + int(m.group(4))) // 2
    tap(cx, cy)
    time.sleep(4)

subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\test2_tata_after_submit.png", "wb"))

log2 = sh("logcat", "-d", "-v", "threadtime")
print("Response for TEST 2 (Tata with same registration):")
for l in log2.splitlines():
    if "insertvehicledetail" in l.lower() or "okhttp" in l.lower():
        print("  " + l[:140])

close_dialog_if_open()

print("\n=== FINAL: My Vehicles List ===")
subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
               stdout=open(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android\final_my_vehicles_list.png", "wb"))

xml = dump()
for n in re.findall(r'<node[^>]+>', xml):
    if any(k in n for k in ['vehicle_number_val', 'vehicle_manufacture_name_val', 'vehicle_model_name_val']):
        t_m = re.search(r'text="([^"]+)"', n)
        r_m = re.search(r'resource-id="com\.mahendra\.chargin:id/([^"]+)"', n)
        if t_m and r_m:
            print(f"  {r_m.group(1)}: {t_m.group(1)}")
