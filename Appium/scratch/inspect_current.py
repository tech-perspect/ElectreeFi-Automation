import subprocess
import re

out = subprocess.run(['adb', '-s', '10.158.61.9:5037', 'shell', 'uiautomator', 'dump', '/sdcard/dump_curr.xml'], capture_output=True, text=True).stdout
xml = subprocess.run(['adb', '-s', '10.158.61.9:5037', 'exec-out', 'cat', '/sdcard/dump_curr.xml'], capture_output=True, text=True, errors='replace').stdout

focus = subprocess.run(['adb', '-s', '10.158.61.9:5037', 'shell', 'dumpsys', 'window'], capture_output=True, text=True).stdout
m = re.search(r"mCurrentFocus=Window\{[^}]*\s+(\S+)\}", focus)
print(f"Current focus: {m.group(1) if m else 'Unknown'}")

nodes = re.findall(r'<node[^>]+>', xml)
print(f"Total nodes in current window: {len(nodes)}")
for n in nodes:
    t_m = re.search(r'text="([^"]*)"', n)
    id_m = re.search(r'resource-id="([^"]*)"', n)
    desc_m = re.search(r'content-desc="([^"]*)"', n)
    t = t_m.group(1) if t_m else ""
    rid = id_m.group(1).split('/')[-1] if id_m and id_m.group(1) else ""
    desc = desc_m.group(1) if desc_m else ""
    if t or rid or desc:
        print(f"  id={rid:<25} | text='{t}' | desc='{desc}'")
