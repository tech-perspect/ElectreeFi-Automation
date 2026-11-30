import time
import win32gui
import win32con
import subprocess
from pathlib import Path

SIMULATOR_EXE = r"\\192.168.1.159\sdk\Amit Sheoran\OCPP Simulator\TP.OCPP.Simulator.exe"
WINDOW_TITLE = "OCPP 1.6 Charger Simulator"

def enum_cb(h, acc):
    t = win32gui.GetWindowText(h)
    if "OCPP" in t or "Simulator" in t:
        acc.append((h, t))

windows = []
win32gui.EnumWindows(enum_cb, windows)
if windows:
    print("Found existing simulator windows:", windows)
else:
    print("Launching simulator...")
    p = subprocess.Popen([SIMULATOR_EXE], cwd=str(Path(SIMULATOR_EXE).parent))
    time.sleep(3)
    windows = []
    win32gui.EnumWindows(enum_cb, windows)
    print("Windows after launch:", windows)

if windows:
    hwnd = windows[0][0]
    print(f"Simulator HWND: {hwnd}, Title: '{windows[0][1]}'")
    
    # List child controls
    children = []
    def enum_children(c, _):
        text = win32gui.GetWindowText(c)
        cls = win32gui.GetClassName(c)
        rect = win32gui.GetWindowRect(c)
        if text or "EDIT" in cls.upper() or "BUTTON" in cls.upper():
            children.append((c, cls, text, rect))
    win32gui.EnumChildWindows(hwnd, enum_children, None)
    
    print("Child controls count:", len(children))
    for c, cls, txt, r in children:
        if any(k in txt.lower() for k in ["charger", "connect", "boot", "heart", "status", "id", "url"]):
            print(f"  [{cls}] '{txt}' @ {r}")
        elif "EDIT" in cls.upper():
            print(f"  [EDIT] '{txt}' @ {r}")
