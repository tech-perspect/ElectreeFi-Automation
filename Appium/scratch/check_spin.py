import subprocess
import time
import re

SERIAL = "10.158.61.9:5037"

print("Tapping modelSpinner at (619, 1911)...")
subprocess.run(['adb', '-s', SERIAL, 'shell', 'input', 'tap', '619', '1911'])
time.sleep(2)
subprocess.run(['adb', '-s', SERIAL, 'shell', 'uiautomator', 'dump', '/sdcard/dump_spin.xml'])
xml = subprocess.run(['adb', '-s', SERIAL, 'exec-out', 'cat', '/sdcard/dump_spin.xml'],
                     capture_output=True, text=True, encoding='utf-8', errors='replace').stdout

for n in re.findall(r'<node[^>]+>', xml):
    t_m = re.search(r'text="([^"]+)"', n)
    b_m = re.search(r'bounds="([^"]+)"', n)
    if t_m and b_m:
        print(f"  Option: '{t_m.group(1)}' | bounds={b_m.group(1)}")
