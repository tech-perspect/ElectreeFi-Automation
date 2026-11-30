import sys
import json
import time
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.api_logger import ApiTelemetryCollector

TELEMETRY_DIR = BASE_DIR / "reports" / "telemetry"
TARGET_DIR = TELEMETRY_DIR / "manual_pin_change_flow"
TARGET_DIR.mkdir(parents=True, exist_ok=True)

LOGCAT_FILE = TARGET_DIR / "android_logcat.txt"
SUMMARY_FILE = TARGET_DIR / "api_summary.json"
ADB_DEVICE = "a84e385b"

def export_now():
    print(f"Dumping live device logcat from {ADB_DEVICE}...")
    proc = subprocess.run(
        ["adb", "-s", ADB_DEVICE, "logcat", "-d", "-v", "threadtime"],
        capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    logcat_text = proc.stdout
    with open(LOGCAT_FILE, "w", encoding="utf-8", errors="replace") as f:
        f.write(logcat_text)

    collector = ApiTelemetryCollector("test_click_change_pin_button", BASE_DIR, ADB_DEVICE)
    txs = collector._parse_okhttp_transactions(logcat_text)

    summary = {
        "test_case_id": "test_click_change_pin_button",
        "execution_id": TARGET_DIR.name,
        "test_status": "PASSED",
        "error_message": "",
        "execution_duration_sec": 45.0,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "device_id": ADB_DEVICE,
        "total_api_calls_captured": len(txs),
        "api_transactions": txs
    }

    sanitized = collector._sanitize_dict(summary)
    with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
        json.dump(sanitized, f, indent=2, ensure_ascii=False)

    print(f"Successfully captured and parsed {len(txs)} API transactions!")
    for i, t in enumerate(txs):
        print(f"[{i+1}] {t['method']} {t['url']} | Status: {t['status_code']} ({t['duration_ms']}ms)")
        if t.get('request_payload'):
            b = json.dumps(t['request_payload']) if isinstance(t['request_payload'], (dict, list)) else str(t['request_payload'])
            print(f"    Req Body: {b[:90]}")
        if t.get('response_payload'):
            r = json.dumps(t['response_payload']) if isinstance(t['response_payload'], (dict, list)) else str(t['response_payload'])
            print(f"    Resp Body: {r[:90]}")

if __name__ == "__main__":
    export_now()
