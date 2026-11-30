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

    def back(self):
        print("  Keyevent 4 (Back)")
        self.sh("input", "keyevent", "4")

    def focus(self):
        out = subprocess.run(["adb", "-s", self.serial, "shell", "dumpsys", "window"],
                             capture_output=True, text=True, timeout=10, check=False).stdout
        m = re.search(r"mCurrentFocus=Window\{[^}]*\s+(\S+)\}", out)
        return m.group(1) if m else ""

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

# Clear logcat to capture API calls during vehicle addition
dev.sh("logcat", "-c")

print("=== 1. Inspecting current screen ===")
xml = dev.dump()
foc = dev.focus()
print(f"Focus: {foc}")

# If Add vehicle dialog is open, close or use it
reg_field = _find(xml, rid="addregistrationnumbertxt")
if not reg_field:
    print("Add vehicle dialog not open, navigating to Manage Vehicles...")
    # Go to Manage Vehicles
    dev.sh("am", "start", "-n", f"{PKG}/com.example.electreefidemoapp.code.manageVehicle.UserVehicleListActivity")
    time.sleep(3)
    xml = dev.dump()
    dev.screenshot("01_my_vehicles_existing_duplicates.png")
    
    # Tap Add Vehicle button
    add_btn = _find(xml, rid="add_vehicle_btn")
    if add_btn and add_btn["cx"]:
        print(f"Tapping Add Vehicle (+) FAB at ({add_btn['cx']}, {add_btn['cy']})...")
        dev.tap(add_btn["cx"], add_btn["cy"])
        time.sleep(2)
        xml = dev.dump()
else:
    print("Add vehicle dialog is currently open.")

dev.screenshot("02_add_vehicle_dialog_empty.png")

# Now on Add Vehicle dialog
# 1. Tap Vehicle Number field
reg_field = _find(xml, rid="addregistrationnumbertxt")
if reg_field and reg_field["cx"]:
    print(f"Tapping Vehicle Number field at ({reg_field['cx']}, {reg_field['cy']})...")
    dev.tap(reg_field["cx"], reg_field["cy"])
    time.sleep(1)
    # Type duplicate registration number: HR88A9216
    print("Entering registration number: HR88A9216")
    dev.text("HR88A9216")
    time.sleep(1)

# Hide keyboard
dev.sh("input", "keyevent", "111") # ESC or back to hide keyboard
time.sleep(1)

xml = dev.dump()
# 2. Select Manufacturer
m_spin = _find(xml, rid="manufacturerSpinner")
if m_spin and m_spin["cx"]:
    print(f"Tapping Manufacturer spinner at ({m_spin['cx']}, {m_spin['cy']})...")
    dev.tap(m_spin["cx"], m_spin["cy"])
    time.sleep(2)
    # Dump spinner list
    spin_xml = dev.dump()
    dev.screenshot("03_manufacturer_dropdown.png")
    # Find MAHINDRA
    m_opt = _find(spin_xml, text="MAHINDRA")
    if m_opt and m_opt["cx"]:
        print(f"Selecting MAHINDRA at ({m_opt['cx']}, {m_opt['cy']})...")
        dev.tap(m_opt["cx"], m_opt["cy"])
        time.sleep(2)
    else:
        print("MAHINDRA not found in spinner! Selecting second option...")
        # Tap first available item
        opts = [nd for nd in _nodes(spin_xml) if nd["text"] and nd["text"] != "Select manufacturer"]
        if opts:
            print(f"Tapping option: {opts[0]['text']}")
            dev.tap(opts[0]["cx"], opts[0]["cy"])
            time.sleep(2)

xml = dev.dump()
# 3. Select Model
mod_spin = _find(xml, rid="modelSpinner")
if mod_spin and mod_spin["cx"]:
    print(f"Tapping Model spinner at ({mod_spin['cx']}, {mod_spin['cy']})...")
    dev.tap(mod_spin["cx"], mod_spin["cy"])
    time.sleep(2)
    mod_xml = dev.dump()
    dev.screenshot("04_model_dropdown.png")
    # Find model option (e.g. XUV400 or first available)
    m_opt = _find(mod_xml, text="XUV400") or _find(mod_xml, text="XUV")
    if m_opt and m_opt["cx"]:
        print(f"Selecting {m_opt['text']} at ({m_opt['cx']}, {m_opt['cy']})...")
        dev.tap(m_opt["cx"], m_opt["cy"])
        time.sleep(2)
    else:
        opts = [nd for nd in _nodes(mod_xml) if nd["text"] and nd["text"] != "Select model"]
        if opts:
            print(f"Tapping option: {opts[0]['text']}")
            dev.tap(opts[0]["cx"], opts[0]["cy"])
            time.sleep(2)

xml = dev.dump()
dev.screenshot("05_add_duplicate_vehicle_form_filled.png")
print("Form filled screenshot saved: 05_add_duplicate_vehicle_form_filled.png")

# 4. Tap Submit button
submit_btn = _find(xml, rid="submitvehiclebtn")
if submit_btn and submit_btn["cx"]:
    print(f"Tapping Submit button at ({submit_btn['cx']}, {submit_btn['cy']})...")
    dev.tap(submit_btn["cx"], submit_btn["cy"])
    time.sleep(4)
else:
    print("submitvehiclebtn not found!")

# Take screenshot immediately after submit (checking for toast or list update)
xml_after = dev.dump()
dev.screenshot("06_after_submit_duplicate_vehicle.png")
print("Screenshot saved after submit: 06_after_submit_duplicate_vehicle.png")

# Check My Vehicles list
vehs_after = _find_all(xml_after, rid="vehicle_number_val")
print(f"\n=== RESULT: Vehicles listed after submitting duplicate ===")
print(f"Total vehicle cards: {len(vehs_after)}")
duplicate_count = 0
for v in vehs_after:
    print(f"  Vehicle card: '{v['text']}'")
    if "HR88A9216" in v["text"]:
        duplicate_count += 1

print(f"\n>>> Total cards with registration number 'HR88A9216': {duplicate_count} <<<")
if duplicate_count > 1:
    print("BUG CONFIRMED: The app allows duplicate vehicle registration numbers without any validation check!")
else:
    print(f"Notice: duplicate_count is {duplicate_count}")

# Extract OkHttp logs
logcat = dev.sh("logcat", "-d", "-v", "threadtime")
logcat_file = OUTPUT_DIR / "logcat_vehicle_add.txt"
logcat_file.write_text(logcat, encoding="utf-8", errors="replace")
print(f"Saved logcat to {logcat_file}")

# Parse OkHttp API calls
api_calls = []
for line in logcat.splitlines():
    if "okhttp.OkHttpClient" in line:
        api_calls.append(line.strip())

api_log_file = OUTPUT_DIR / "okhttp_api_calls.txt"
api_log_file.write_text("\n".join(api_calls), encoding="utf-8")
print(f"Captured {len(api_calls)} OkHttp log lines in {api_log_file}")
