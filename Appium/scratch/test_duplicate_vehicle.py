import os
import re
import sys
import time
import subprocess
from pathlib import Path

SERIAL = "10.158.61.9:5037"
PKG = "com.mahendra.chargin"
OUTPUT_DIR = Path(r"D:\ElectreeFi\Bugs\scratch_duplicate_vehicle")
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
        self.sh("uiautomator", "dump", "/sdcard/ui.xml")
        try:
            return subprocess.run(["adb", "-s", self.serial, "exec-out", "cat", "/sdcard/ui.xml"],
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
                print(f"  Saved screenshot: {p}")
                return str(p)
        except Exception as e:
            print(f"Screenshot error: {e}")
        return None

    def launch(self):
        print("  Launching Charge_IN...")
        self.sh("monkey", "-p", PKG, "-c", "android.intent.category.LAUNCHER", "1")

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

print("=== STEP 0: Checking device connection and login ===")
dev.launch()
time.sleep(3)

foc = dev.focus()
print(f"Current focus: {foc}")

# Login check
xml = dev.dump()
if "LoginActivity" in foc or _find(xml, rid="loginID_edtxt"):
    print("Logging in with 8824444866...")
    nd = _find(xml, rid="loginID_edtxt")
    if nd and nd["cx"]:
        dev.tap(nd["cx"], nd["cy"])
        time.sleep(1)
        dev.text("8824444866")
        time.sleep(1)
        b = _find(dev.dump(), rid="login_btn")
        if b and b["cx"]:
            dev.tap(b["cx"], b["cy"])
            time.sleep(3)

xml = dev.dump()
foc = dev.focus()
if "PinActivity" in foc or _find(xml, rid="edt_1Txt"):
    print("Entering PIN 1234...")
    nd = _find(xml, rid="edt_1Txt")
    if nd and nd["cx"]:
        dev.tap(nd["cx"], nd["cy"])
        time.sleep(1)
        dev.text("1234")
        time.sleep(1)
        v = _find(dev.dump(), rid="verify")
        if v and v["cx"]:
            dev.tap(v["cx"], v["cy"])
            time.sleep(4)

print("=== STEP 1: Navigate to More -> Manage Vehicles ===")
# Tapping more tab
time.sleep(2)
xml = dev.dump()
more_tab = _find(xml, rid="menu")
if more_tab and more_tab["cx"]:
    print("Tapping More tab...")
    dev.tap(more_tab["cx"], more_tab["cy"])
    time.sleep(2)
else:
    # Try finding text 'More'
    m_txt = _find(xml, text="More")
    if m_txt and m_txt["cx"]:
        dev.tap(m_txt["cx"], m_txt["cy"])
        time.sleep(2)

xml = dev.dump()
dev.screenshot("01_more_menu.png")

# Find 'Manage vehicles'
mv = _find(xml, text="Manage vehicles") or _find(xml, rid="manageVehicle") or _find(xml, text="Manage Vehicles")
if mv and mv["cx"]:
    print(f"Tapping Manage vehicles at ({mv['cx']}, {mv['cy']})...")
    dev.tap(mv["cx"], mv["cy"])
    time.sleep(3)
else:
    print("Manage vehicles not found in More menu! Looking at available items:")
    for nd in _nodes(xml):
        if nd["text"]:
            print(f"  {nd['text']} (id={nd['id']})")

xml = dev.dump()
foc = dev.focus()
print(f"Focus after tapping Manage Vehicles: {foc}")
dev.screenshot("02_manage_vehicles_screen.png")

# Check existing vehicles
existing_vehs = _find_all(xml, rid="vehicle_number_val")
print(f"Existing vehicles found: {len(existing_vehs)}")
for v in existing_vehs:
    print(f"  Existing vehicle number: {v['text']}")

print("\n=== STEP 2: Tapping Add Vehicle (+) FAB ===")
add_btn = _find(xml, rid="add_vehicle_btn") or _find(xml, desc="Add Vehicle") or _find(xml, text="Add Vehicle")
if add_btn and add_btn["cx"]:
    print(f"Tapping Add Vehicle button at ({add_btn['cx']}, {add_btn['cy']})...")
    dev.tap(add_btn["cx"], add_btn["cy"])
    time.sleep(2)
else:
    print("add_vehicle_btn not found!")

xml = dev.dump()
dev.screenshot("03_add_vehicle_dialog.png")
print("Add vehicle dialog nodes:")
for nd in _nodes(xml):
    if nd["text"] or nd["id"]:
        print(f"  id={nd['id']} text='{nd['text']}' cls={nd['cls']}")
