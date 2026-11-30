import os
import sys
import re
import json
import time
import subprocess
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.api_logger import ApiTelemetryCollector

TELEMETRY_DIR = BASE_DIR / "reports" / "telemetry"
SESSION_DIR = TELEMETRY_DIR / f"manual_session_{time.strftime('%Y%m%d_%H%M%S')}"
SESSION_DIR.mkdir(parents=True, exist_ok=True)

LOGCAT_FILE = SESSION_DIR / "android_logcat.txt"
SUMMARY_FILE = SESSION_DIR / "api_summary.json"

ADB_DEVICE = "a84e385b"

def run_monitor():
    print("=" * 70)
    print("  LIVE API & PIN FLOW MONITOR - ELECTREEFI STAGE APP")
    print(f"  Target Device: {ADB_DEVICE}")
    print(f"  Session Output: {SESSION_DIR}")
    print("=" * 70)
    print("\n[INFO] Initializing device logcat buffer (16MB)...")
    subprocess.run(["adb", "-s", ADB_DEVICE, "logcat", "-G", "16M"], check=False)
    subprocess.run(["adb", "-s", ADB_DEVICE, "logcat", "-c"], check=False)
    print("[READY] Logcat buffer cleared. Waiting for app interactions...\n")
    print(">>> You can now launch the app, log in, go to PIN, and change PIN.")
    print(">>> Press Ctrl+C at any time to finish and compile the report.\n")

    proc = subprocess.Popen(
        ["adb", "-s", ADB_DEVICE, "logcat", "-v", "threadtime"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        encoding="utf-8",
        errors="replace"
    )

    line_re = re.compile(r'^\S+\s+\S+\s+(\d+)\s+(\d+)\s+([VDIWEF])\s+([^:]+):\s*(.*)$')
    req_start_re = re.compile(r'^-->\s+(GET|POST|PUT|DELETE|PATCH)\s+(\S+)', re.IGNORECASE)
    resp_start_re = re.compile(r'^<--\s+(\d{3})(?:\s+[^h\s]+)*\s+(https?://\S+)\s+\((\d+)ms\)', re.IGNORECASE)

    pending_by_tid = {}
    captured_transactions = []
    log_lines = []

    try:
        collector = ApiTelemetryCollector("manual_pin_flow_audit", BASE_DIR, ADB_DEVICE)
        while True:
            line = proc.stdout.readline()
            if not line:
                break
            log_lines.append(line)

            m = line_re.match(line)
            if not m:
                continue
            pid, tid, level, tag, msg = m.groups()
            if "okhttp.okhttpclient" not in tag.lower():
                continue

            msg = msg.strip()

            req_m = req_start_re.match(msg)
            if req_m:
                method, url = req_m.groups()
                method = method.upper()

                query_params = {}
                try:
                    import urllib.parse
                    parsed_url = urllib.parse.urlparse(url)
                    if parsed_url.query:
                        query_params = dict(urllib.parse.parse_qsl(parsed_url.query))
                except Exception:
                    pass

                pending_by_tid[tid] = {
                    "method": method,
                    "url": url,
                    "query_params": query_params,
                    "request_headers": {},
                    "request_body_lines": [],
                    "state": "REQ_HEADERS",
                    "status_code": None,
                    "duration_ms": None,
                    "correlation_id": None,
                    "response_headers": {},
                    "response_body_lines": []
                }
                print(f"\n[HTTP REQUEST] {method} {url}")
                continue

            if tid not in pending_by_tid:
                continue

            tx = pending_by_tid[tid]
            state = tx["state"]

            if state == "REQ_HEADERS":
                if msg.startswith("--> END"):
                    tx["state"] = "WAIT_RESP"
                    if tx["request_body_lines"]:
                        print(f"  Payload: {' '.join(tx['request_body_lines'])[:120]}")
                elif ":" in msg and not (msg.startswith("{") or msg.startswith("[")):
                    hk, hv = msg.split(":", 1)
                    tx["request_headers"][hk.strip()] = hv.strip()
                elif msg:
                    tx["request_body_lines"].append(msg)

            elif state == "WAIT_RESP":
                resp_m = resp_start_re.match(msg)
                if resp_m:
                    st, rurl, dur = resp_m.groups()
                    tx["status_code"] = int(st)
                    tx["duration_ms"] = int(dur)
                    tx["state"] = "RESP_HEADERS"

            elif state == "RESP_HEADERS":
                if msg.startswith("<-- END HTTP") or msg.startswith("<-- HTTP FAILED"):
                    req_b = "\n".join(tx["request_body_lines"]).strip()
                    if req_b:
                        try:
                            tx["request_payload"] = json.loads(req_b)
                        except Exception:
                            tx["request_payload"] = req_b
                    else:
                        tx["request_payload"] = None

                    resp_b = "\n".join(tx["response_body_lines"]).strip()
                    if resp_b:
                        try:
                            tx["response_payload"] = json.loads(resp_b)
                        except Exception:
                            tx["response_payload"] = resp_b
                    else:
                        tx["response_payload"] = None

                    tx["curl_command"] = collector._build_curl_command(
                        tx["method"], tx["url"], tx["request_headers"], tx["request_payload"]
                    )

                    del tx["state"]
                    del tx["request_body_lines"]
                    del tx["response_body_lines"]

                    captured_transactions.append(tx)
                    del pending_by_tid[tid]

                    print(f"  Status: {tx['status_code']} OK | Latency: {tx['duration_ms']}ms")
                    if tx['response_payload']:
                        resp_str = json.dumps(tx['response_payload']) if isinstance(tx['response_payload'], (dict, list)) else str(tx['response_payload'])
                        print(f"  Response: {resp_str[:120]}...")
                    print(f"  [OK] Captured call #{len(captured_transactions)}")

                    # Auto save after every completed transaction
                    _save_summary(collector, captured_transactions, log_lines)

                elif ":" in msg and not (msg.startswith("{") or msg.startswith("[")) and len(tx["response_body_lines"]) == 0:
                    rhk, rhv = msg.split(":", 1)
                    rhk_clean = rhk.strip().lower()
                    tx["response_headers"][rhk_clean] = rhv.strip()
                    if rhk_clean in ["x-correlation-id", "x-request-id"]:
                        tx["correlation_id"] = rhv.strip()
                elif msg:
                    tx["response_body_lines"].append(msg)

    except KeyboardInterrupt:
        print("\n\n[INFO] Monitor stopped by user.")
    finally:
        proc.terminate()
        _save_summary(collector, captured_transactions, log_lines)
        print(f"\n[SUCCESS] Session completed. Captured {len(captured_transactions)} API transactions.")
        print(f"Saved to: {SESSION_DIR}")

def _save_summary(collector, transactions, log_lines):
    with open(LOGCAT_FILE, "w", encoding="utf-8", errors="replace") as f:
        f.writelines(log_lines)

    summary = {
        "test_case_id": "manual_pin_change_flow",
        "execution_id": SESSION_DIR.name,
        "test_status": "PASSED",
        "error_message": "",
        "execution_duration_sec": 0,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "device_id": ADB_DEVICE,
        "total_api_calls_captured": len(transactions),
        "api_transactions": transactions
    }
    sanitized = collector._sanitize_dict(summary)
    with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
        json.dump(sanitized, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    run_monitor()
