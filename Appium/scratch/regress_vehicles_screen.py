import subprocess
import time
import re
from pathlib import Path

SERIAL = "10.158.61.9:5037"
out_dir = Path(r"D:\ElectreeFi\Bugs\scratch_regression")
out_dir.mkdir(exist_ok=True)

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def tap(x, y):
    print(f"Tap ({x}, {y})")
    sh("input", "tap", str(x), str(y))

def dump():
    sh("uiautomator", "dump", "/sdcard/dump_reg.xml")
    return subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_reg.xml"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def screencap(name):
    p = out_dir / name
    subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", f"/sdcard/{name}"], check=True)
    subprocess.run(["adb", "-s", SERIAL, "pull", f"/sdcard/{name}", str(p)], check=True)
    print(f"Saved screenshot: {p}")

def get_nodes(xml, rid=None, text_val=None):
    results = []
    for n in re.findall(r'<node[^>]+>', xml):
        r_match = True if not rid else (f'resource-id="{rid}"' in n)
        t_match = True if not text_val else (f'text="{text_val}"' in n)
        if r_match and t_match:
            b_m = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n)
            t_m = re.search(r'text="([^"]*)"', n)
            r_m = re.search(r'resource-id="([^"]*)"', n)
            if b_m:
                cx = (int(b_m.group(1)) + int(b_m.group(3))) // 2
                cy = (int(b_m.group(2)) + int(b_m.group(4))) // 2
                results.append({
                    "cx": cx, "cy": cy,
                    "bounds": b_m.group(0),
                    "text": t_m.group(1) if t_m else "",
                    "rid": r_m.group(1) if r_m else "",
                    "raw": n
                })
    return results

print("=== Navigating to Manage Vehicles ===")
# Tap More tab (1116, 2515)
tap(1116, 2515)
time.sleep(2)

# Tap Manage vehicles (500, 1120)
tap(500, 1120)
time.sleep(3)

screencap("01_manage_vehicles_screen.png")
xml = dump()

print("\n--- Testing ASSIGNED VEHICLES Tab ---")
assign_tab = get_nodes(xml, rid="com.mahendra.chargin:id/assign_vehicle")
if assign_tab:
    tap(assign_tab[0]["cx"], assign_tab[0]["cy"])
    time.sleep(2)
    screencap("02_assigned_vehicles_tab.png")
    xml_assigned = dump()
    # Check what is displayed
    for n in get_nodes(xml_assigned):
        if any(k in n["rid"] for k in ["recycler", "no_data", "empty", "add_vehicle", "header"]):
            print("  Assigned tab node:", n["rid"], "text=", n["text"])

# Switch back to MY VEHICLE(S)
my_tab = get_nodes(dump(), rid="com.mahendra.chargin:id/my_vehicle")
if my_tab:
    tap(my_tab[0]["cx"], my_tab[0]["cy"])
    time.sleep(2)

print("\n--- Testing Vehicle Menu (Three Dots) ---")
xml = dump()
menus = get_nodes(xml, rid="com.mahendra.chargin:id/vehicle_menu_img")
print(f"Found {len(menus)} vehicle menu icons")
if menus:
    tap(menus[0]["cx"], menus[0]["cy"])
    time.sleep(2)
    screencap("03_vehicle_menu_opened.png")
    xml_menu = dump()
    for n in get_nodes(xml_menu):
        if n["text"] and not any(x in n["text"] for x in ["Manage", "MY VEHICLE", "ASSIGNED"]):
            print("  Menu item:", n["text"], "bounds=", n["bounds"])

# Close menu if open by tapping elsewhere
sh("input", "keyevent", "4")
time.sleep(1)

print("\n--- Testing Allocated Users Button ---")
xml = dump()
alloc_btns = get_nodes(xml, rid="com.mahendra.chargin:id/allocated_user")
print(f"Found {len(alloc_btns)} allocated_user buttons")
if alloc_btns:
    tap(alloc_btns[0]["cx"], alloc_btns[0]["cy"])
    time.sleep(2)
    screencap("04_allocated_users_tapped.png")
    xml_alloc = dump()
    for n in get_nodes(xml_alloc):
        if any(k in n["rid"] for k in ["dialog", "title", "text", "user"]):
            print("  Allocated user node:", n["rid"], "text=", n["text"])
    sh("input", "keyevent", "4")
    time.sleep(1)

print("\nDone initial screen checks.")
