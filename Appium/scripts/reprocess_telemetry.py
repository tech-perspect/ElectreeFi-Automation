import os
import json
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.api_logger import ApiTelemetryCollector
TELEMETRY_DIR = BASE_DIR / "reports" / "telemetry"

def reprocess_all():
    print(f"Reprocessing telemetry in {TELEMETRY_DIR}...")
    count = 0
    total_calls = 0
    collector_proto = ApiTelemetryCollector("dummy", BASE_DIR)

    for folder in sorted(TELEMETRY_DIR.iterdir()):
        if not folder.is_dir():
            continue
        logcat_file = folder / "android_logcat.txt"
        summary_file = folder / "api_summary.json"
        if not logcat_file.exists():
            continue

        try:
            with open(logcat_file, "r", encoding="utf-8", errors="ignore") as f:
                logcat_text = f.read()

            transactions = collector_proto._parse_okhttp_transactions(logcat_text)

            existing_summary = {}
            if summary_file.exists():
                try:
                    with open(summary_file, "r", encoding="utf-8") as f:
                        existing_summary = json.load(f)
                except Exception:
                    pass

            test_name = existing_summary.get("test_case_id", folder.name.rsplit("_202", 1)[0])
            test_status = existing_summary.get("test_status", "PASSED")
            error_message = existing_summary.get("error_message", "")
            duration_sec = existing_summary.get("execution_duration_sec", 0.0)
            timestamp = existing_summary.get("timestamp", "")
            device_id = existing_summary.get("device_id", "a84e385b")

            updated_summary = {
                "test_case_id": test_name,
                "execution_id": folder.name,
                "test_status": test_status,
                "error_message": error_message,
                "execution_duration_sec": duration_sec,
                "timestamp": timestamp,
                "device_id": device_id,
                "total_api_calls_captured": len(transactions),
                "api_transactions": transactions
            }

            sanitized = collector_proto._sanitize_dict(updated_summary)

            with open(summary_file, "w", encoding="utf-8") as f:
                json.dump(sanitized, f, indent=2, ensure_ascii=False)

            count += 1
            total_calls += len(transactions)
        except Exception as e:
            print(f"Error processing {folder.name}: {e}")

    print(f"Successfully reprocessed {count} test telemetry directories with {total_calls} total API transactions!")

if __name__ == "__main__":
    reprocess_all()
