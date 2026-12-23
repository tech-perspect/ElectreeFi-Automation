import sys
sys.path.append(r"D:\ElectreeFi\automation\RobotFramework\resources")
import desktop_helper
import subprocess
import time
from pywinauto import Application

desktop_helper.enable_interactive_process_spawning()

cmd = [r"D:\OCPP_Simulator\TP.OCPP.Simulator.exe"]
proc = subprocess.Popen(cmd, cwd=r"D:\OCPP_Simulator")
print(f"Launched PID: {proc.pid}")
time.sleep(2)

app = Application(backend="win32").connect(process=proc.pid)
main_dlg = app.top_window()

# Find Charger ID Edit control
charger_edit = None
for c in main_dlg.children(class_name='Edit'):
    if c.window_text() == 'PCS001':
        charger_edit = c
        break

if charger_edit:
    print(f"Found Charger ID edit at {charger_edit.rectangle()}")
    charger_edit.click_input()
    charger_edit.type_keys('^a{BACKSPACE}ASD12345')
    time.sleep(1)
    print(f"Text after typing: '{charger_edit.window_text()}'")

# Now click Connect Charger
for c in main_dlg.children():
    if c.window_text() == 'Connect Charger':
        print("Clicking Connect Charger")
        c.click_input()
        break

time.sleep(4)

for c in main_dlg.children():
    txt = c.window_text()
    if 'could not be' in txt or 'connected' in txt.lower():
        print(f"Status msg: [{c.friendly_class_name()}] '{txt}'")

proc.terminate()
