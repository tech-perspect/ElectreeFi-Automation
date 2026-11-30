import time
import ctypes
import win32gui
import win32con

def attach_to_desktop():
    user32 = ctypes.windll.user32
    hdesk = user32.OpenDesktopW('Default', 0, False, 0x10000000)
    if hdesk:
        user32.SetThreadDesktop(hdesk)

attach_to_desktop()

def find_sim():
    def cb(h, acc):
        t = win32gui.GetWindowText(h)
        if "OCPP 1.6 Charger Simulator" in t:
            acc.append(h)
    wins = []
    win32gui.EnumWindows(cb, wins)
    return wins[0] if wins else None

hwnd = find_sim()
if not hwnd:
    print("Simulator not found!")
    exit(1)

print(f"Using Simulator HWND: {hwnd}")

def get_controls():
    edits = {}
    buttons = {}
    def cb(c, _):
        cls = win32gui.GetClassName(c).upper()
        txt = win32gui.GetWindowText(c)
        r = win32gui.GetWindowRect(c)
        if "BUTTON" in cls:
            buttons[txt] = c
        elif "EDIT" in cls:
            edits[r] = c
    win32gui.EnumChildWindows(hwnd, cb, None)
    return buttons, edits

buttons, edits = get_controls()

# Disconnect first
if "Disconnect Charger" in buttons:
    win32gui.SendMessage(buttons["Disconnect Charger"], win32con.BM_CLICK, 0, 0)
    print("Clicked Disconnect Charger")
    time.sleep(1)

# Set Charger ID edit box (bounds around x=312..472, y=263..283)
charger_edit = None
for r, c in edits.items():
    if r[0] < 400 and r[1] < 300 and (r[2] - r[0]) > 100:
        charger_edit = c
        break

target_id = "ASD12345"
if charger_edit:
    print(f"Setting Charger ID to: '{target_id}'")
    win32gui.SendMessage(charger_edit, win32con.WM_SETTEXT, 0, target_id)
    time.sleep(0.5)

# Click Connect Charger
if "Connect Charger" in buttons:
    win32gui.SendMessage(buttons["Connect Charger"], win32con.BM_CLICK, 0, 0)
    print("Clicked Connect Charger")
    time.sleep(2)

# Click Boot Notification
if "Boot Notification" in buttons:
    win32gui.SendMessage(buttons["Boot Notification"], win32con.BM_CLICK, 0, 0)
    print("Clicked Boot Notification")
    time.sleep(2)

# Click HeartBeat
if "HeartBeat" in buttons:
    win32gui.SendMessage(buttons["HeartBeat"], win32con.BM_CLICK, 0, 0)
    print("Clicked HeartBeat")
    time.sleep(2)

# Read big log edit box (largest edit control)
big_log_edit = max(edits.items(), key=lambda item: (item[0][2]-item[0][0]) * (item[0][3]-item[0][1]))[1]
log_len = win32gui.SendMessage(big_log_edit, win32con.WM_GETTEXTLENGTH, 0, 0)
buf = ctypes.create_unicode_buffer(log_len + 1)
win32gui.SendMessage(big_log_edit, win32con.WM_GETTEXT, log_len + 1, buf)

print("\n--- Simulator Output Log ---")
print(buf.value[-800:])
