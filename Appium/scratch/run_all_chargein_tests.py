import sys
import time
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = Path(r"D:\ElectreeFi\Automation\Appium")
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))
if str(BASE_DIR / "utils") not in sys.path:
    sys.path.insert(0, str(BASE_DIR / "utils"))

from utils.chargein_android_catalog import CHARGEIN_ANDROID_TESTS
from utils.chargein_phase3_runner import execute_phase3

print(f"Loaded {len(CHARGEIN_ANDROID_TESTS)} Charge_IN Android test scenarios.")

def emit(msg):
    try:
        print(f"{msg}", flush=True)
    except Exception:
        pass

run_state = {
    "is_running": True,
    "current_test": "",
    "current_test_id": "",
    "completed": 0,
    "passed": 0,
    "failed": 0,
    "test_results": {}
}

start_time = time.time()
execute_phase3(CHARGEIN_ANDROID_TESTS, emit, run_state, otp_state={"waiting": False, "otp": None}, client="chargein_android")
elapsed = round(time.time() - start_time, 2)

print("\n" + "="*80)
print(f"CHARGE_IN ANDROID AUTOMATION EXECUTION SUMMARY ({elapsed}s)")
print("="*80)

passed = [t for t in CHARGEIN_ANDROID_TESTS if t.get("status") == "PASSED"]
failed = [t for t in CHARGEIN_ANDROID_TESTS if t.get("status") == "FAILED"]
blocked = [t for t in CHARGEIN_ANDROID_TESTS if t.get("status") == "BLOCKED"]

print(f"Total Scenarios: {len(CHARGEIN_ANDROID_TESTS)}")
print(f"Passed: {len(passed)}")
print(f"Failed: {len(failed)}")
print(f"Blocked: {len(blocked)}")

if failed:
    print("\n--- FAILED TEST SCENARIOS (BUGS & ISSUES DETECTED) ---")
    for f in failed:
        print(f"[{f.get('id')}] {f.get('name')} ({f.get('module', 'General')})")
        print(f"    Failure Reason: {f.get('actual_result')}\n")

if blocked:
    print("\n--- BLOCKED / ENVIRONMENT RESTRICTED SCENARIOS ---")
    for b in blocked:
        print(f"[{b.get('id')}] {b.get('name')} ({b.get('module', 'General')})")
        print(f"    Reason: {b.get('actual_result')}\n")

print("="*80)
