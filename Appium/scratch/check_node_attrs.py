import subprocess
import re

subprocess.run(["adb", "-s", "10.158.61.9:5037", "shell", "uiautomator", "dump", "/sdcard/dump_curr.xml"], capture_output=True)
xml = subprocess.run(["adb", "-s", "10.158.61.9:5037", "exec-out", "cat", "/sdcard/dump_curr.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

for n in re.findall(r'<node[^>]+>', xml):
    if any(k in n for k in ["allocated_user", "mark_prefered", "vehicle_menu_img"]):
        rid = re.search(r'resource-id="([^"]+)"', n).group(1)
        clickable = re.search(r'clickable="([^"]+)"', n).group(1)
        enabled = re.search(r'enabled="([^"]+)"', n).group(1)
        bounds = re.search(r'bounds="([^"]+)"', n).group(1)
        text = re.search(r'text="([^"]*)"', n).group(1)
        print(f"{rid} [clickable={clickable}, enabled={enabled}, bounds={bounds}] => '{text}'")
