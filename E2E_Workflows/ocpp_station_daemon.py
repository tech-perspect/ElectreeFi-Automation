import sys
sys.path.append(r"D:\ElectreeFi\automation\RobotFramework\resources")
import desktop_helper
import subprocess
import time
import ctypes
from pywinauto import Application

desktop_helper.enable_interactive_process_spawning()

print("Launching OCPP Simulator process...", flush=True)
cmd = [r"D:\OCPP_Simulator\TP.OCPP.Simulator.exe"]
proc = subprocess.Popen(cmd, cwd=r"D:\OCPP_Simulator")
print(f"Simulator process running with PID: {proc.pid}", flush=True)
time.sleep(3)

app = Application(backend="win32").connect(process=proc.pid)
main_win = app.window(title_re=".*OCPP 1.6 Charger Simulator.*")
w_rect = main_win.rectangle()

handles = {}
for c in main_win.children():
    txt = c.window_text()
    if txt in ["Connect Charger", "Disconnect Charger", "Boot Notification", "HeartBeat", "Send Status Notification"]:
        handles[txt] = c.handle
    if c.friendly_class_name() == "Edit":
        r = c.rectangle()
        rel_l = r.left - w_rect.left
        rel_t = r.top - w_rect.top
        if 90 < rel_l < 120 and 45 < rel_t < 65:
            handles["ChargerID"] = c
        elif 340 < rel_l < 370 and 45 < rel_t < 65:
            handles["ConnectorID"] = c
    if c.friendly_class_name() == "ComboBox":
        handles["StatusCB"] = c

print(f"Mapped {len(handles)} controls successfully: {list(handles.keys())}", flush=True)

user32 = ctypes.windll.user32
BM_CLICK = 0x00F5

# 1. Set Charger ID to ASD12345
handles["ChargerID"].set_edit_text("ASD12345")
print("Set Charger ID to ASD12345", flush=True)
time.sleep(1)

# 2. Click Connect Charger
print("Connecting Charger ASD12345...", flush=True)
user32.SendMessageW(handles["Connect Charger"], BM_CLICK, 0, 0)
time.sleep(4)

# 3. Boot Notification
print("Sending Boot Notification...", flush=True)
user32.SendMessageW(handles["Boot Notification"], BM_CLICK, 0, 0)
time.sleep(2)

# 4. HeartBeat
print("Sending Initial Heartbeat...", flush=True)
user32.SendMessageW(handles["HeartBeat"], BM_CLICK, 0, 0)
time.sleep(2)

# 5. Send Status Notification for Connector 2 (CHAdeMO / GUN B)
print("Setting Connector 2 to Available...", flush=True)
handles["StatusCB"].select("Available")
handles["ConnectorID"].set_edit_text("2")
time.sleep(1)
user32.SendMessageW(handles["Send Status Notification"], BM_CLICK, 0, 0)
time.sleep(2)

# 6. Send Status Notification for Connector 1
print("Setting Connector 1 to Available...", flush=True)
handles["ConnectorID"].set_edit_text("1")
time.sleep(1)
user32.SendMessageW(handles["Send Status Notification"], BM_CLICK, 0, 0)
time.sleep(2)

print("Station ASD12345 is now ONLINE and AVAILABLE", flush=True)
print("Entering continuous Heartbeat loop...", flush=True)

tick = 0
while True:
    time.sleep(25)
    tick += 1
    user32.SendMessageW(handles["HeartBeat"], BM_CLICK, 0, 0)
    if tick % 4 == 0:
        handles["ConnectorID"].set_edit_text("2")
        handles["StatusCB"].select("Available")
        user32.SendMessageW(handles["Send Status Notification"], BM_CLICK, 0, 0)
        print(f"Heartbeat tick {tick}: Connector 2 Available refreshed", flush=True)
