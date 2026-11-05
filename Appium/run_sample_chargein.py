import sys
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

print(f"Total Charge_IN Android tests: {len(CHARGEIN_ANDROID_TESTS)}")

# Pick tests across modules
selected_ids = ["LOG-001", "LOG-002", "HIST-001", "PRF-001", "CP-001"]
target = [t for t in CHARGEIN_ANDROID_TESTS if t["id"] in selected_ids]
print(f"Selected {len(target)} target tests: {[t['id'] for t in target]}")

def emit(msg):
    try:
        print(f"[RUNNER] {msg}")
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

execute_phase3(target, emit, run_state, otp_state={"waiting": False, "otp": None}, client="chargein_android")

print("\n--- Summary of Results ---")
for t in target:
    print(f"[{t.get('status')}] {t.get('id')}: {t.get('name')} -> {t.get('actual_result')}")
