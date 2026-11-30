import subprocess
import re

subprocess.run(["adb", "-s", "10.158.61.9:5037", "shell", "uiautomator", "dump", "/sdcard/dump_assign_res.xml"], capture_output=True)
xml = subprocess.run(["adb", "-s", "10.158.61.9:5037", "exec-out", "cat", "/sdcard/dump_assign_res.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

for n in re.findall(r'<node[^>]+>', xml):
    t = re.search(r'text="([^"]*)"', n)
    b = re.search(r'bounds="([^"]*)"', n)
    r = re.search(r'resource-id="([^"]*)"', n)
    if any(k in t.group(1).lower() if t else "" for k in ["assign", "amit"]):
        print(f"'{t.group(1)}' [{b.group(1)}] rid={r.group(1) if r else ''}")
