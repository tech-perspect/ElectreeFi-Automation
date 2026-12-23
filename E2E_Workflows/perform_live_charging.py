import sys
sys.path.append(r"D:\ElectreeFi\automation\RobotFramework\resources")
import desktop_helper
import subprocess
import time
import ctypes
from pywinauto import Application

desktop_helper.enable_interactive_process_spawning()

adb = r"D:\Android\Sdk\platform-tools\adb.exe"
device = "10.158.51.91:5037"

print("1. Launching OCPP Simulator...", flush=True)
cmd = [r"D:\OCPP_Simulator\TP.OCPP.Simulator.exe"]
proc = subprocess.Popen(cmd, cwd=r"D:\OCPP_Simulator")
time.sleep(3)

app = Application(backend="win32").connect(process=proc.pid)
win = app.window(title_re=".*OCPP 1.6 Charger Simulator.*")
w_rect = win.rectangle()

handles = {}
buttons = [
    "Connect Charger", "Disconnect Charger", "Boot Notification",
    "HeartBeat", "Send Status Notification", "Start Transaction",
    "Stop Transaction", "Run Simulation", "Meter Values", "Authorize"
]

for c in win.children():
    txt = c.window_text()
    if txt in buttons:
        handles[txt] = c.handle
    if c.friendly_class_name() == "Edit":
        r = c.rectangle()
        rel_l = r.left - w_rect.left
        rel_t = r.top - w_rect.top
        if 90 < rel_l < 120 and 45 < rel_t < 65:
            handles["ChargerID"] = c
        elif 340 < rel_l < 370 and 45 < rel_t < 65:
            handles["ConnectorID"] = c
        elif 90 < rel_l < 120 and 75 < rel_t < 95:
            handles["IDTag"] = c
        elif 570 < rel_l < 600 and 100 < rel_t < 125:
            handles["TxnID"] = c
    if c.friendly_class_name() == "ComboBox":
        handles["StatusCB"] = c

print(f"Mapped {len(handles)} controls: {list(handles.keys())}", flush=True)

user32 = ctypes.windll.user32
BM_CLICK = 0x00F5

# 1. Connect ASD12345
handles["ChargerID"].set_edit_text("ASD12345")
time.sleep(1)
print("Connecting Charger ASD12345...", flush=True)
user32.SendMessageW(handles["Connect Charger"], BM_CLICK, 0, 0)
time.sleep(4)

# 2. Boot Notification & Heartbeat
print("Sending Boot Notification...", flush=True)
user32.SendMessageW(handles["Boot Notification"], BM_CLICK, 0, 0)
time.sleep(2)

print("Sending Heartbeat...", flush=True)
user32.SendMessageW(handles["HeartBeat"], BM_CLICK, 0, 0)
time.sleep(2)

# 3. Connector 1 Available
handles["ConnectorID"].set_edit_text("1")
handles["StatusCB"].select("Available")
user32.SendMessageW(handles["Send Status Notification"], BM_CLICK, 0, 0)
time.sleep(2)

# 4. Connector 2 -> PREPARING (Simulate plug insertion)
print("Setting Connector 2 to 'Preparing' (Plug connected to vehicle)...", flush=True)
handles["ConnectorID"].set_edit_text("2")
handles["StatusCB"].select("Preparing")
time.sleep(1)
user32.SendMessageW(handles["Send Status Notification"], BM_CLICK, 0, 0)
time.sleep(3)

# 5. In Mobile App: Click 'Start Charge' on the plug-in dialog (x=966, y=1740)
print("Clicking 'Start Charge' button in mobile app...", flush=True)
subprocess.run([adb, "-s", device, "shell", "input", "tap", "966", "1740"])
time.sleep(4)

# 6. Simulator sends Start Transaction for Connector 2
print("Triggering Start Transaction on Connector 2 in simulator...", flush=True)
handles["ConnectorID"].set_edit_text("2")
if "IDTag" in handles:
    handles["IDTag"].set_edit_text("000001")
time.sleep(1)
if "Start Transaction" in handles:
    user32.SendMessageW(handles["Start Transaction"], BM_CLICK, 0, 0)
time.sleep(2)

# 7. Simulator sets status to 'Charging'
print("Setting Connector 2 to 'Charging'...", flush=True)
handles["ConnectorID"].set_edit_text("2")
handles["StatusCB"].select("Charging")
time.sleep(1)
user32.SendMessageW(handles["Send Status Notification"], BM_CLICK, 0, 0)
time.sleep(2)

# 8. Trigger Run Simulation to stream meter values (SoC, Power, Current)
if "Run Simulation" in handles:
    print("Enabling Run Simulation for live meter values...", flush=True)
    user32.SendMessageW(handles["Run Simulation"], BM_CLICK, 0, 0)
    time.sleep(2)

# Capture active charging screen
print("Capturing active charging screen on phone...", flush=True)
subprocess.run([adb, "-s", device, "exec-out", "screencap", "-p"], stdout=open(r"D:\ElectreeFi\live_charging_screen.png", "wb"))
subprocess.run([adb, "-s", device, "shell", "uiautomator", "dump", "/sdcard/ui_dump_live.xml"])
subprocess.run([adb, "-s", device, "pull", "/sdcard/ui_dump_live.xml", r"D:\ElectreeFi\ui_dump_live.xml"])

print("Live charging loop running. Sending Heartbeat and Meter Values...", flush=True)

tick = 0
while True:
    time.sleep(20)
    tick += 1
    user32.SendMessageW(handles["HeartBeat"], BM_CLICK, 0, 0)
    if "Meter Values" in handles and tick % 2 == 0:
        user32.SendMessageW(handles["Meter Values"], BM_CLICK, 0, 0)
        print(f"Tick {tick}: Heartbeat + MeterValues sent", flush=True)
