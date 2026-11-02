import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def tap(x, y):
    print(f"Tap ({x}, {y})")
    sh("input", "tap", str(x), str(y))

def dump():
    sh("uiautomator", "dump", "/sdcard/dump_t.xml")
    return subprocess.run(["adb", "-s", SERIAL, "exec-out", "cat", "/sdcard/dump_t.xml"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

# Open Add Vehicle dialog
tap(1107, 2485)
time.sleep(2)

# Select TATA
tap(619, 1421) # manufacturer spinner
time.sleep(2)
xml = dump()
m_opt = re.search(r'text="TATA"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml)
if m_opt:
    tap((int(m_opt.group(1)) + int(m_opt.group(3))) // 2, (int(m_opt.group(2)) + int(m_opt.group(4))) // 2)
    time.sleep(2)

# Open model spinner
tap(619, 1707) # model spinner
time.sleep(2)
xml = dump()
for n in re.findall(r'<node[^>]+>', xml):
    t = re.search(r'text="([^"]+)"', n)
    b = re.search(r'bounds="([^"]+)"', n)
    if t and b:
        print(f"Model opt: '{t.group(1)}' at {b.group(1)}")
