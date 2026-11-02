import subprocess
import re

subprocess.run(["adb", "-s", "10.158.61.9:5037", "shell", "uiautomator", "dump", "/sdcard/dump_assign.xml"], capture_output=True)
xml = subprocess.run(["adb", "-s", "10.158.61.9:5037", "exec-out", "cat", "/sdcard/dump_assign.xml"],
                     capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

print("--- Assign Dialog Nodes ---")
for n in re.findall(r'<node[^>]+>', xml):
    t = re.search(r'text="([^"]*)"', n)
    b = re.search(r'bounds="([^"]*)"', n)
    r = re.search(r'resource-id="([^"]*)"', n)
    c = re.search(r'class="([^"]*)"', n)
    if any(k in r.group(1) if r else "" for k in ["dialog", "mobile", "search", "close", "btn", "txt", "edt"]):
        print(f"{r.group(1)} [{b.group(1)}] class={c.group(1)} text='{t.group(1)}'")
