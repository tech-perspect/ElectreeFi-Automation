import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def screencap(path):
    subprocess.run(["adb", "-s", SERIAL, "exec-out", "screencap", "-p"],
                   stdout=open(path, "wb"))

out_dir = r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android"

# Clear logcat
sh("logcat", "-c")

# Screencap before submit
screencap(f"{out_dir}\\before_submit_hyundai.png")

# Tap Submit button (cx=619, cy=2314)
print("Tapping Submit button...")
sh("input", "tap", "619", "2314")
time.sleep(3)

# Screencap after submit
screencap(f"{out_dir}\\after_submit_hyundai.png")

# Get logcat
log = sh("logcat", "-d", "-v", "threadtime")
with open(f"{out_dir}\\logcat_hyundai_submit.txt", "w", encoding="utf-8") as f:
    f.write(log)

# Filter okhttp / insertvehicle lines
print("\n--- Relevant Logs ---")
for line in log.splitlines():
    if any(k in line.lower() for k in ["okhttp", "insertvehicle", "toast", "uservehicle"]):
        print(line[:160])
