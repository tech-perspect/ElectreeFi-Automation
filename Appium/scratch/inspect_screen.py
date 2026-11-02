import subprocess
import re

SERIAL = "10.158.61.9:5037"
subprocess.run(["adb", "-s", SERIAL, "shell", "uiautomator", "dump", "/sdcard/dump_curr.xml"], capture_output=True)
xml = subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_curr.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

for n in re.findall(r'<node[^>]+>', xml):
    t = re.search(r'text="([^"]+)"', n)
    rid = re.search(r'resource-id="([^"]+)"', n)
    bounds = re.search(r'bounds="([^"]+)"', n)
    t_val = t.group(1) if t else ""
    r_val = rid.group(1) if rid else ""
    b_val = bounds.group(1) if bounds else ""
    if t_val or ("com.mahendra.chargin" in r_val and not any(x in r_val for x in ["decor_content", "action_bar"])):
        print(f"{r_val} [{b_val}] => {t_val}")
