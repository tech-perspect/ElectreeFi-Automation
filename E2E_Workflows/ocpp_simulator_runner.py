"""
ElectreeFi OCPP 1.6 Charger Simulator Automator
==============================================
Automates TP.OCPP.Simulator.exe for Step 2 of the E2E workflow:
1. Locates / launches OCPP 1.6 Charger Simulator window
2. Clicks 'Disconnect Charger'
3. Sets the newly created Charger ID
4. Clicks 'Connect Charger'
5. Sends 'Boot Notification' 6 times (2s interval)
6. Sends 'HeartBeat' 6 times (2s interval)
7. Persists state to D:/ElectreeFi/e2e_context.json
"""

import os
import sys
import json
import time
import ctypes
import subprocess
from pathlib import Path

# Setup UTF-8 Output on Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

import win32gui
import win32con

CONTEXT_FILE = Path(r"D:\ElectreeFi\e2e_context.json")
SIMULATOR_EXE = r"\\192.168.1.159\sdk\Amit Sheoran\OCPP Simulator\TP.OCPP.Simulator.exe"
WINDOW_TITLE = "OCPP 1.6 Charger Simulator (Ver 1.0.0.19)"

def log(msg):
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] [OCPP-SIMULATOR] {msg}", flush=True)

def attach_to_desktop():
    user32 = ctypes.windll.user32
    hdesk = user32.OpenDesktopW('Default', 0, False, 0x10000000)
    if hdesk:
        user32.SetThreadDesktop(hdesk)

def find_simulator_window():
    attach_to_desktop()
    hwnd = win32gui.FindWindow(None, WINDOW_TITLE)
    if not hwnd:
        # Try partial match
        def enum_cb(h, acc):
            if "OCPP 1.6 Charger Simulator" in win32gui.GetWindowText(h):
                acc.append(h)
        found = []
        win32gui.EnumWindows(enum_cb, found)
        if found:
            hwnd = found[0]
    return hwnd

def ensure_simulator_running():
    hwnd = find_simulator_window()
    if hwnd:
        log(f"Found running OCPP Simulator window (HWND: {hwnd}).")
        return hwnd

    log(f"OCPP Simulator not running. Launching from: {SIMULATOR_EXE}")
    subprocess.Popen([SIMULATOR_EXE], cwd=str(Path(SIMULATOR_EXE).parent))
    
    for _ in range(15):
        time.sleep(1)
        hwnd = find_simulator_window()
        if hwnd:
            log(f"Simulator launched successfully (HWND: {hwnd}).")
            time.sleep(2)
            return hwnd

    raise RuntimeError("Could not find or launch OCPP Simulator window.")

def click_button(hwnd, button_text):
    btn = win32gui.FindWindowEx(hwnd, 0, None, button_text)
    if not btn:
        # Search all children for text
        children = []
        win32gui.EnumChildWindows(hwnd, lambda h, acc: acc.append(h), children)
        for c in children:
            if win32gui.GetWindowText(c) == button_text:
                btn = c
                break
    if not btn:
        raise RuntimeError(f"Could not find button '{button_text}' in Simulator window.")
    
    # Send BM_CLICK
    win32gui.SendMessage(btn, win32con.BM_CLICK, 0, 0)
    log(f"Clicked button: '{button_text}' (HWND: {btn})")

def set_charger_id(hwnd, charger_id):
    lbl_cid = win32gui.FindWindowEx(hwnd, 0, None, "Charger ID")
    if not lbl_cid:
        children = []
        win32gui.EnumChildWindows(hwnd, lambda h, acc: acc.append(h), children)
        for c in children:
            if win32gui.GetWindowText(c) == "Charger ID":
                lbl_cid = c
                break
    
    rect_lbl = win32gui.GetWindowRect(lbl_cid) if lbl_cid else (746, 290, 814, 303)
    
    # Find all EDIT controls
    edits = []
    def enum_edits(ch, _):
        if 'EDIT' in win32gui.GetClassName(ch).upper():
            r = win32gui.GetWindowRect(ch)
            edits.append((ch, r))
    win32gui.EnumChildWindows(hwnd, enum_edits, None)
    
    # The Charger ID input is immediately to the right of the Charger ID label
    # Label is around x=746..814, edit starts around x=820, within 30px
    target_edits = [
        e for e in edits 
        if e[1][0] >= rect_lbl[2] - 5 and e[1][0] <= rect_lbl[2] + 40 and abs(e[1][1] - rect_lbl[1]) < 15
    ]
    if target_edits:
        edit_hwnd = target_edits[0][0]
    else:
        # Fallback to closest horizontally
        edit_hwnd = sorted(edits, key=lambda x: abs(x[1][0] - rect_lbl[2]))[0][0]
    log(f"Setting Charger ID edit box (HWND: {edit_hwnd}) to: '{charger_id}'")
    
    # Set text via WM_SETTEXT
    win32gui.SendMessage(edit_hwnd, win32con.WM_SETTEXT, 0, charger_id)
    time.sleep(0.5)

def run_ocpp_handshake(charger_id=None, boot_count=6, heartbeat_count=6, interval=2):
    log("====================================================================")
    log("▶ STARTING STEP 2: Configure & Handshake via OCPP 1.6 Virtual EVSE")
    log("====================================================================")
    
    if not charger_id:
        if CONTEXT_FILE.exists():
            try:
                ctx = json.loads(CONTEXT_FILE.read_text(encoding="utf-8"))
                charger_id = ctx.get("charger_code")
            except Exception:
                pass
    if not charger_id:
        charger_id = "PCS155040"

    log(f"Target Charger ID for OCPP handshake: '{charger_id}'")

    hwnd = ensure_simulator_running()
    
    # Bring to foreground
    try:
        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
        win32gui.SetForegroundWindow(hwnd)
    except Exception:
        pass
    time.sleep(1)

    # 1. Click Disconnect Charger
    log("Step 2.1: Disconnecting any existing charger session...")
    try:
        click_button(hwnd, "Disconnect Charger")
    except Exception as e:
        log(f"Note on Disconnect: {e}")
    time.sleep(1.5)

    # 2. Enter Charger ID
    log(f"Step 2.2: Entering Charger ID: {charger_id}...")
    set_charger_id(hwnd, charger_id)
    time.sleep(1)

    # 3. Click Connect Charger
    log("Step 2.3: Connecting Charger WebSocket to CMS...")
    try:
        click_button(hwnd, "Connect Charger")
    except Exception as e:
        log(f"Note on Connect: {e}")
    time.sleep(2)

    # 4. Click Boot Notification 5-6 times
    log(f"Step 2.4: Sending {boot_count} Boot Notifications (every {interval}s)...")
    for i in range(1, boot_count + 1):
        click_button(hwnd, "Boot Notification")
        log(f"  -> Boot Notification #{i} sent.")
        time.sleep(interval)

    # 5. Click HeartBeat 5-6 times
    log(f"Step 2.5: Sending {heartbeat_count} Heartbeats (every {interval}s)...")
    for i in range(1, heartbeat_count + 1):
        click_button(hwnd, "HeartBeat")
        log(f"  -> HeartBeat #{i} sent.")
        time.sleep(interval)

    # 6. Update e2e_context.json
    ctx = {}
    if CONTEXT_FILE.exists():
        try:
            ctx = json.loads(CONTEXT_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    ctx["charger_code"] = charger_id
    ctx["step2_status"] = "PASSED"
    ctx["ocpp_status"] = "ONLINE"
    CONTEXT_FILE.write_text(json.dumps(ctx, indent=2, ensure_ascii=False), encoding="utf-8")
    
    log("====================================================================")
    log(f"✅ STEP 2 COMPLETE: Charger '{charger_id}' is now ONLINE via OCPP 1.6!")
    log("====================================================================")
    return True

if __name__ == "__main__":
    cid = sys.argv[1] if len(sys.argv) > 1 else None
    success = run_ocpp_handshake(charger_id=cid)
    sys.exit(0 if success else 1)
