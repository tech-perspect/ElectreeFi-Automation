import subprocess
import time
import re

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

def screencap(path):
    subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
                   stdout=open(path, "wb"))

def close_dialog_if_open():
    xml = dump()
    m = re.search(r'resource-id="com\.mahendra\.chargin:id/closeDialog"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
    if m:
        cx = (int(m.group(1)) + int(m.group(3))) // 2
        cy = (int(m.group(2)) + int(m.group(4))) // 2
        print(f"Closing dialog at ({cx}, {cy})...")
        tap(cx, cy)
        time.sleep(2)

out_dir = r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android"
TEST_REG = "HR26DQ1111"

close_dialog_if_open()

print("Capturing baseline...")
screencap(f"{out_dir}\\01_baseline_vehicles.png")

# ==========================================
# STEP 1: Add TEST_REG with MAHINDRA
# ==========================================
print(f"\n--- STEP 1: Add {TEST_REG} with MAHINDRA ---")
tap(1107, 2485) # Add vehicle FAB
time.sleep(2)

xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/addregistrationnumbertxt"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
    time.sleep(1)
    text(TEST_REG)
    time.sleep(1)
    sh("input", "keyevent", "111")
    time.sleep(1)

# Select Manufacturer = MAHINDRA
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/manufacturerSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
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
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
    time.sleep(2)
    s_xml = dump()
    m_opt = re.search(r'text="XUV400EL"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    if m_opt:
        tap((int(m_opt.group(1)) + int(m_opt.group(3))) // 2, (int(m_opt.group(2)) + int(m_opt.group(4))) // 2)
        time.sleep(2)

screencap(f"{out_dir}\\02_first_vehicle_mahindra_filled.png")

sh("logcat", "-c")
# Tap Submit
tap(619, 2314)
time.sleep(3)
screencap(f"{out_dir}\\03_first_vehicle_mahindra_submitted.png")

log1 = sh("logcat", "-d", "-v", "threadtime")
print("Response for STEP 1 (Mahindra):")
for l in log1.splitlines():
    if "insertvehicledetail" in l.lower() or "okhttp" in l.lower():
        print("  " + l[:140])

close_dialog_if_open()
time.sleep(2)
screencap(f"{out_dir}\\04_my_vehicles_after_first.png")

# ==========================================
# STEP 2: Try to add SAME REG with SAME MFG (MAHINDRA)
# ==========================================
print(f"\n--- STEP 2: Try to add {TEST_REG} with SAME MFG (MAHINDRA) ---")
tap(1107, 2485) # Add vehicle FAB
time.sleep(2)

xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/addregistrationnumbertxt"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
    time.sleep(1)
    text(TEST_REG)
    time.sleep(1)
    sh("input", "keyevent", "111")
    time.sleep(1)

# Select Manufacturer = MAHINDRA
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/manufacturerSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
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
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
    time.sleep(2)
    s_xml = dump()
    m_opt = re.search(r'text="XUV400EL"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    if m_opt:
        tap((int(m_opt.group(1)) + int(m_opt.group(3))) // 2, (int(m_opt.group(2)) + int(m_opt.group(4))) // 2)
        time.sleep(2)

screencap(f"{out_dir}\\05_same_mfg_duplicate_filled.png")

sh("logcat", "-c")
# Tap Submit
tap(619, 2314)
time.sleep(3)
screencap(f"{out_dir}\\06_same_mfg_duplicate_blocked.png")

log2 = sh("logcat", "-d", "-v", "threadtime")
print("Response for STEP 2 (Same MFG Mahindra duplicate):")
for l in log2.splitlines():
    if "insertvehicledetail" in l.lower() or "okhttp" in l.lower():
        print("  " + l[:140])

close_dialog_if_open()
time.sleep(2)

# ==========================================
# STEP 3: Try to add SAME REG with DIFFERENT MFG (TATA)
# ==========================================
print(f"\n--- STEP 3: Try to add {TEST_REG} with DIFFERENT MFG (TATA) ---")
tap(1107, 2485) # Add vehicle FAB
time.sleep(2)

xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/addregistrationnumbertxt"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
    time.sleep(1)
    text(TEST_REG)
    time.sleep(1)
    sh("input", "keyevent", "111")
    time.sleep(1)

# Select Manufacturer = TATA
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/manufacturerSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
    time.sleep(2)
    s_xml = dump()
    m_opt = re.search(r'text="TATA"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    if m_opt:
        tap((int(m_opt.group(1)) + int(m_opt.group(3))) // 2, (int(m_opt.group(2)) + int(m_opt.group(4))) // 2)
        time.sleep(2)

# Select Model = first model option under TATA
xml = dump()
m = re.search(r'resource-id="com\.mahendra\.chargin:id/modelSpinner"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m:
    tap((int(m.group(1)) + int(m.group(3))) // 2, (int(m.group(2)) + int(m.group(4))) // 2)
    time.sleep(2)
    s_xml = dump()
    opts = re.findall(r'text="([^"]+)"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', s_xml)
    for opt_t, x1, y1, x2, y2 in opts:
        if opt_t != "Select model":
            print(f"Selecting model: {opt_t}")
            tap((int(x1) + int(x2)) // 2, (int(y1) + int(y2)) // 2)
            time.sleep(2)
            break

screencap(f"{out_dir}\\07_diff_mfg_duplicate_filled.png")

sh("logcat", "-c")
# Tap Submit
tap(619, 2314)
time.sleep(3)
screencap(f"{out_dir}\\08_diff_mfg_duplicate_submitted.png")

log3 = sh("logcat", "-d", "-v", "threadtime")
print("Response for STEP 3 (Different MFG Tata duplicate):")
for l in log3.splitlines():
    if "insertvehicledetail" in l.lower() or "okhttp" in l.lower():
        print("  " + l[:140])

close_dialog_if_open()
time.sleep(2)

print("\n=== FINAL VEHICLE LIST ===")
screencap(f"{out_dir}\\09_my_vehicles_final_with_duplicate.png")
xml = dump()
for n in re.findall(r'<node[^>]+>', xml):
    for k in ["vehicle_number_val", "vehicle_manufacture_name_val", "vehicle_model_name_val"]:
        if k in n:
            t = re.search(r'text="([^"]*)"', n)
            print(f"  {k}: {t.group(1) if t else ''}")
