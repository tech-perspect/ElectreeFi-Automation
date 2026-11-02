import subprocess
import time

SERIAL = "10.158.61.9:5037"

def sh(*args):
    return subprocess.run(["adb", "-s", SERIAL, "shell", *args], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

def test_mobile(num, label):
    print(f"\n--- Testing Mobile: {num} ({label}) ---")
    # Tap mobile field (567, 1413)
    sh("input", "tap", "567", "1413")
    time.sleep(1)
    # Clear field
    sh("input", "keyevent", "123") # Move to end
    for _ in range(15):
        sh("input", "keyevent", "67") # Backspace
    time.sleep(1)
    # Type num
    sh("input", "text", num)
    time.sleep(1)
    sh("input", "keyevent", "111") # dismiss keyboard
    time.sleep(1)
    
    sh("logcat", "-c")
    # Tap Search (1102, 1412)
    sh("input", "tap", "1102", "1412")
    time.sleep(3)
    
    subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", f"/sdcard/assign_{label}.png"])
    subprocess.run(["adb", "-s", SERIAL, "pull", f"/sdcard/assign_{label}.png", rf"D:\ElectreeFi\Bugs\scratch_regression\assign_{label}.png"])
    
    log = sh("logcat", "-d", "-v", "threadtime")
    print(f"Response for {label}:")
    for l in log.splitlines():
        if any(k in l.lower() for k in ["okhttp", "toast", "user", "assign"]):
            print("  " + l[:140])

test_mobile("12345", "short_number")
test_mobile("8824444866", "self_number")
test_mobile("9999999999", "nonexistent_number")
