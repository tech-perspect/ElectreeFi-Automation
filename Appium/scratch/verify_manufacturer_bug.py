import os
import re
import sys
import time
import json
import subprocess
from pathlib import Path

SERIAL = "10.158.61.9:5037"
PKG = "com.mahendra.chargin"
OUTPUT_DIR = Path(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

class Device:
    def __init__(self, serial):
        self.serial = serial

    def sh(self, *args, timeout=20):
        try:
            return subprocess.run(["adb", "-s", self.serial, "shell", *args],
                                  capture_output=True, text=True, timeout=timeout, check=False).stdout or ""
        except Exception as e:
            print(f"sh error: {e}")
            return ""

    def tap(self, x, y):
        print(f"  Tap ({x}, {y})")
        self.sh("input", "tap", str(int(x)), str(int(y)))

    def text(self, s):
        print(f"  Type text: {s}")
        self.sh("input", "text", s.replace(" ", "%s"))

    def dump(self):
        self.sh("uiautomator", "dump", "/sdcard/ui_dup.xml")
        try:
            return subprocess.run(["adb", "-s", self.serial, "exec-out", "cat", "/sdcard/ui_dup.xml"],
                                  capture_output=True, text=True, timeout=12, check=False).stdout
        except Exception:
            return ""

    def screenshot(self, filename):
        p = OUTPUT_DIR / filename
        try:
            data = subprocess.run(["adb", "-s", self.serial, "exec-out", "screencap", "-p"],
                                  capture_output=True, timeout=15, check=False).stdout
            if data:
                p.write_bytes(data)
                print(f"  [SAVED] Screenshot: {p}")
                return str(p)
        except Exception as e:
            print(f"Screenshot error: {e}")
        return None

def _nodes(xml):
    out = []
    for n in re.findall(r"<node[^>]+>", xml or ""):
        def g(a):
            m = re.search(a + r'="([^"]*)"', n)
            return m.group(1) if m else ""
        b = g("bounds")
        cx = cy = None
        mb = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", b)
        if mb:
            x1, y1, x2, y2 = map(int, mb.groups())
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
        out.append({
            "id": g("resource-id").split("/")[-1] if g("resource-id") else "",
            "full_id": g("resource-id"),
            "text": g("text"),
            "desc": g("content-desc"),
            "cls": g("class"),
            "cx": cx, "cy": cy, "bounds": b
        })
    return out

def _find(xml, rid=None, text=None):
    for nd in _nodes(xml):
        if rid and nd["id"] == rid:
            return nd
        if text and text.lower() in (nd["text"] or "").lower():
            return nd
    return None

def _find_all(xml, rid=None, text=None):
    res = []
    for nd in _nodes(xml):
        if rid and nd["id"] == rid:
            res.append(nd)
        elif text and text.lower() in (nd["text"] or "").lower():
            res.append(nd)
    return res

dev = Device(SERIAL)

print("=== STEP 1: Inspect My Vehicles Screen ===")
# Ensure Manage Vehicles is open
dev.sh("am", "start", "-n", f"{PKG}/com.example.electreefidemoapp.code.manageVehicle.UserVehicleListActivity")
time.sleep(3)

# Dismiss dialog if open
xml = dev.dump()
close_btn = _find(xml, rid="closeDialog")
if close_btn and close_btn["cx"]:
    print("Dismissing open dialog...")
    dev.tap(close_btn["cx"], close_btn["cy"])
    time.sleep(2)
    xml = dev.dump()

dev.screenshot("01_my_vehicles_list_initial.png")

vehs = _find_all(xml, rid="vehicle_number_val")
print(f"Current vehicles in My Vehicles list: {len(vehs)}")
for v in vehs:
    print(f"  - {v['text']}")

print("\n=== STEP 2: TEST CASE A - Attempt same registration number with SAME manufacturer (MAHINDRA) ===")
# Tap Add Vehicle FAB
add_btn = _find(xml, rid="add_vehicle_btn")
if add_btn and add_btn["cx"]:
    dev.tap(add_btn["cx"], add_btn["cy"])
    time.sleep(2)

xml = dev.dump()
# Enter HR88A9216
reg_f = _find(xml, rid="addregistrationnumbertxt")
if reg_f and reg_f["cx"]:
    dev.tap(reg_f["cx"], reg_f["cy"])
    time.sleep(1)
    dev.text("HR88A9216")
    time.sleep(1)

dev.sh("input", "keyevent", "111") # hide keyboard
time.sleep(1)

# Select Manufacturer = MAHINDRA
xml = dev.dump()
m_spin = _find(xml, rid="manufacturerSpinner")
if m_spin and m_spin["cx"]:
    dev.tap(m_spin["cx"], m_spin["cy"])
    time.sleep(2)
    spin_xml = dev.dump()
    m_opt = _find(spin_xml, text="MAHINDRA")
    if m_opt and m_opt["cx"]:
        dev.tap(m_opt["cx"], m_opt["cy"])
        time.sleep(2)

# Select Model = XUV400EL
xml = dev.dump()
mod_spin = _find(xml, rid="modelSpinner")
if mod_spin and mod_spin["cx"]:
    dev.tap(mod_spin["cx"], mod_spin["cy"])
    time.sleep(2)
    mod_xml = dev.dump()
    xuv_opt = _find(mod_xml, text="XUV400EL") or _find(mod_xml, text="XUV400") or _find(mod_xml, text="XUV")
    if xuv_opt and xuv_opt["cx"]:
        dev.tap(xuv_opt["cx"], xuv_opt["cy"])
        time.sleep(2)

dev.screenshot("02_same_manufacturer_form_filled.png")

# Clear logcat
dev.sh("logcat", "-c")

# Submit
xml = dev.dump()
sub_btn = _find(xml, rid="submitvehiclebtn")
if sub_btn and sub_btn["cx"]:
    print("Tapping Submit for SAME manufacturer (MAHINDRA)...")
    dev.tap(sub_btn["cx"], sub_btn["cy"])
    time.sleep(3)

dev.screenshot("03_same_manufacturer_blocked_result.png")

# Check logcat response
log_same = dev.sh("logcat", "-d", "-v", "threadtime")
same_api_lines = [l for l in log_same.splitlines() if "InsertVehicleDetail" in l or "okhttp" in l]
print(f"Same manufacturer API calls: {len(same_api_lines)}")
for l in same_api_lines[:15]:
    print("  " + l[:120])

# Close dialog
xml = dev.dump()
close_btn = _find(xml, rid="closeDialog")
if close_btn and close_btn["cx"]:
    dev.tap(close_btn["cx"], close_btn["cy"])
    time.sleep(2)

print("\n=== STEP 3: TEST CASE B - Attempt same registration number with DIFFERENT manufacturer (e.g. HYUNDAI) ===")
# Tap Add Vehicle FAB again
xml = dev.dump()
add_btn = _find(xml, rid="add_vehicle_btn")
if add_btn and add_btn["cx"]:
    dev.tap(add_btn["cx"], add_btn["cy"])
    time.sleep(2)

xml = dev.dump()
# Enter HR88A9216 again!
reg_f = _find(xml, rid="addregistrationnumbertxt")
if reg_f and reg_f["cx"]:
    dev.tap(reg_f["cx"], reg_f["cy"])
    time.sleep(1)
    dev.text("HR88A9216")
    time.sleep(1)

dev.sh("input", "keyevent", "111") # hide keyboard
time.sleep(1)

# Select Manufacturer = HYUNDAI
xml = dev.dump()
m_spin = _find(xml, rid="manufacturerSpinner")
if m_spin and m_spin["cx"]:
    dev.tap(m_spin["cx"], m_spin["cy"])
    time.sleep(2)
    spin_xml = dev.dump()
    # List available manufacturers
    print("Manufacturers in dropdown:")
    for nd in _nodes(spin_xml):
        if nd["text"] and nd["text"] != "Select manufacturer":
            print(f"  - {nd['text']}")
    
    h_opt = _find(spin_xml, text="Hyundai") or _find(spin_xml, text="HYUNDAI") or _find(spin_xml, text="Morris Garages") or _find(spin_xml, text="KIA")
    if h_opt and h_opt["cx"]:
        print(f"Selecting manufacturer: {h_opt['text']}...")
        dev.tap(h_opt["cx"], h_opt["cy"])
        time.sleep(2)

# Select Model
xml = dev.dump()
mod_spin = _find(xml, rid="modelSpinner")
if mod_spin and mod_spin["cx"]:
    dev.tap(mod_spin["cx"], mod_spin["cy"])
    time.sleep(2)
    mod_xml = dev.dump()
    opts = [nd for nd in _nodes(mod_xml) if nd["text"] and nd["text"] != "Select model"]
    if opts:
        print(f"Selecting model: {opts[0]['text']}...")
        dev.tap(opts[0]["cx"], opts[0]["cy"])
        time.sleep(2)

dev.screenshot("04_different_manufacturer_form_filled.png")

# Clear logcat
dev.sh("logcat", "-c")

# Submit
xml = dev.dump()
sub_btn = _find(xml, rid="submitvehiclebtn")
if sub_btn and sub_btn["cx"]:
    print("Tapping Submit for DIFFERENT manufacturer...")
    dev.tap(sub_btn["cx"], sub_btn["cy"])
    time.sleep(4)

dev.screenshot("05_different_manufacturer_submitted.png")

# Check logcat response
log_diff = dev.sh("logcat", "-d", "-v", "threadtime")
diff_api_lines = [l for l in log_diff.splitlines() if "InsertVehicleDetail" in l or "okhttp" in l or "toast" in l.lower()]
print(f"Different manufacturer API calls: {len(diff_api_lines)}")
for l in diff_api_lines[:25]:
    print("  " + l[:120])

# Dismiss dialog if still open
time.sleep(2)
xml = dev.dump()
close_btn = _find(xml, rid="closeDialog")
if close_btn and close_btn["cx"]:
    dev.tap(close_btn["cx"], close_btn["cy"])
    time.sleep(2)

print("\n=== STEP 4: Inspect My Vehicles Screen After Submissions ===")
xml_final = dev.dump()
dev.screenshot("06_my_vehicles_list_showing_duplicates.png")

vehs_final = _find_all(xml_final, rid="vehicle_number_val")
mans_final = _find_all(xml_final, rid="vehicle_manufacture_name_val")
mods_final = _find_all(xml_final, rid="vehicle_model_name_val")

print(f"\nTotal vehicle cards displayed: {len(vehs_final)}")
for i in range(len(vehs_final)):
    v_num = vehs_final[i]['text'] if i < len(vehs_final) else ""
    v_man = mans_final[i]['text'] if i < len(mans_final) else ""
    v_mod = mods_final[i]['text'] if i < len(mods_final) else ""
    print(f"  Card #{i+1}: Registration Number = '{v_num}' | Manufacturer = '{v_man}' | Model = '{v_mod}'")

# Save detailed logs
(OUTPUT_DIR / "logcat_same_manufacturer.txt").write_text(log_same, encoding="utf-8", errors="replace")
(OUTPUT_DIR / "logcat_diff_manufacturer.txt").write_text(log_diff, encoding="utf-8", errors="replace")
print("\nEvidence collection complete!")
