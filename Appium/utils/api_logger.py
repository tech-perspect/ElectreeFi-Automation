import os
import re
import json
import time
import subprocess
from pathlib import Path
from typing import Dict, Any, List

class ApiTelemetryCollector:
    """
    Automated API & System Telemetry Collector for Android.
    Captures isolated Logcat slices per test, extracts OkHttp & Retrofit API traffic,
    pairs requests and responses, redacts sensitive PII data, and outputs structured JSON summaries.
    """

    SENSITIVE_KEYS = [r"password", r"pin", r"mpin", r"otp", r"token", r"authorization", r"bearer"]

    def __init__(self, test_name: str, base_dir: Path, adb_device: str = "a84e385b"):
        self.test_name = test_name
        self.adb_device = adb_device
        self.timestamp = time.strftime("%Y%m%d_%H%M%S")
        self.run_id = f"{test_name}_{self.timestamp}"
        
        self.telemetry_dir = base_dir / "reports" / "telemetry" / self.run_id
        self.telemetry_dir.mkdir(parents=True, exist_ok=True)
        
        self.logcat_file = self.telemetry_dir / "android_logcat.txt"
        self.api_summary_file = self.telemetry_dir / "api_summary.json"
        self.start_time = 0.0

    def start_capture(self):
        """Pre-test hook: Expand buffer and flush previous logs."""
        self.start_time = time.time()
        try:
            subprocess.run(["adb", "-s", self.adb_device, "logcat", "-G", "16M"], capture_output=True, check=False)
            subprocess.run(["adb", "-s", self.adb_device, "logcat", "-c"], capture_output=True, check=False)
        except Exception as e:
            print(f"[Telemetry Warning] Logcat init error: {e}")

    def stop_capture(self, test_status: str = "PASSED", error_message: str = "") -> Path:
        """Post-test hook: Dump logcat slice, parse API transactions, and save JSON report."""
        duration_sec = round(time.time() - self.start_time, 2)

        # 1. Dump isolated Logcat slice
        logcat_text = ""
        try:
            proc = subprocess.run(
                ["adb", "-s", self.adb_device, "logcat", "-d", "-v", "threadtime"],
                capture_output=True, text=True, encoding="utf-8", errors="replace", check=False
            )
            logcat_text = proc.stdout
            with open(self.logcat_file, "w", encoding="utf-8") as f:
                f.write(logcat_text)
        except Exception as e:
            print(f"[Telemetry Warning] Error dumping logcat: {e}")

        # 2. Parse high-precision OkHttp / Retrofit API transactions
        api_transactions = self._parse_okhttp_transactions(logcat_text)

        # 3. Build structured telemetry summary
        summary = {
            "test_case_id": self.test_name,
            "execution_id": self.run_id,
            "test_status": test_status,
            "error_message": error_message,
            "execution_duration_sec": duration_sec,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(self.start_time)),
            "device_id": self.adb_device,
            "total_api_calls_captured": len(api_transactions),
            "api_transactions": api_transactions
        }

        # 4. Redact sensitive values
        sanitized_summary = self._sanitize_dict(summary)

        with open(self.api_summary_file, "w", encoding="utf-8") as f:
            json.dump(sanitized_summary, f, indent=2)

        return self.api_summary_file

    def _parse_okhttp_transactions(self, logcat_content: str) -> List[Dict[str, Any]]:
        """
        Parses OkHttpClient logcat blocks into structured request/response objects with thread isolation.
        Tracks requests and responses by Thread ID (TID) to prevent cross-thread interleaving issues.
        Handles JSON objects {}, JSON arrays [], plain text bodies, latency, status codes, and generates
        reproducible cURL commands for Postman testing.
        """
        transactions = []
        if not logcat_content:
            return transactions

        lines = logcat_content.splitlines()
        line_re = re.compile(r'^\S+\s+\S+\s+(\d+)\s+(\d+)\s+([VDIWEF])\s+([^:]+):\s*(.*)$')
        req_start_re = re.compile(r'^-->\s+(GET|POST|PUT|DELETE|PATCH)\s+(\S+)', re.IGNORECASE)
        resp_start_re = re.compile(r'^<--\s+(\d{3})(?:\s+[^h\s]+)*\s+(https?://\S+)\s+\((\d+)ms\)', re.IGNORECASE)

        pending_by_tid: Dict[str, Dict[str, Any]] = {}

        for line in lines:
            m = line_re.match(line)
            if not m:
                continue
            pid, tid, level, tag, msg = m.groups()
            if "okhttp.okhttpclient" not in tag.lower():
                continue

            msg = msg.strip()

            # 1. New request started on this thread
            req_m = req_start_re.match(msg)
            if req_m:
                method, url = req_m.groups()
                method = method.upper()

                # Extract query parameters for GET or other requests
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
                continue

            if tid not in pending_by_tid:
                continue

            tx = pending_by_tid[tid]
            state = tx["state"]

            # 2. Reading Request Headers & Request Body
            if state == "REQ_HEADERS":
                if msg.startswith("--> END"):
                    tx["state"] = "WAIT_RESP"
                elif ":" in msg and not (msg.startswith("{") or msg.startswith("[")):
                    hk, hv = msg.split(":", 1)
                    tx["request_headers"][hk.strip()] = hv.strip()
                elif msg:
                    tx["request_body_lines"].append(msg)

            # 3. Waiting for Response Header Line
            elif state == "WAIT_RESP":
                resp_m = resp_start_re.match(msg)
                if resp_m:
                    st, rurl, dur = resp_m.groups()
                    tx["status_code"] = int(st)
                    tx["duration_ms"] = int(dur)
                    tx["state"] = "RESP_HEADERS"

            # 4. Reading Response Headers & Response Body
            elif state == "RESP_HEADERS":
                if msg.startswith("<-- END HTTP") or msg.startswith("<-- HTTP FAILED"):
                    # Process request body
                    req_b = "\n".join(tx["request_body_lines"]).strip()
                    if req_b:
                        try:
                            tx["request_payload"] = json.loads(req_b)
                        except Exception:
                            tx["request_payload"] = req_b
                    else:
                        tx["request_payload"] = None

                    # Process response body
                    resp_b = "\n".join(tx["response_body_lines"]).strip()
                    if resp_b:
                        try:
                            tx["response_payload"] = json.loads(resp_b)
                        except Exception:
                            tx["response_payload"] = resp_b
                    else:
                        tx["response_payload"] = None

                    # Build reproducible cURL command for Postman
                    tx["curl_command"] = self._build_curl_command(
                        tx["method"], tx["url"], tx["request_headers"], tx["request_payload"]
                    )

                    # Clean internal parser tracking keys
                    del tx["state"]
                    del tx["request_body_lines"]
                    del tx["response_body_lines"]

                    transactions.append(tx)
                    del pending_by_tid[tid]

                elif ":" in msg and not (msg.startswith("{") or msg.startswith("[")) and len(tx["response_body_lines"]) == 0:
                    rhk, rhv = msg.split(":", 1)
                    rhk_clean = rhk.strip().lower()
                    tx["response_headers"][rhk_clean] = rhv.strip()
                    if rhk_clean in ["x-correlation-id", "x-request-id"]:
                        tx["correlation_id"] = rhv.strip()
                elif msg:
                    tx["response_body_lines"].append(msg)

        return transactions

    def _build_curl_command(self, method: str, url: str, headers: Dict[str, str], payload: Any) -> str:
        """Constructs an executable cURL command compatible with direct Postman import."""
        lines = [f"curl --location --request {method.upper()} '{url}'"]
        for k, v in headers.items():
            if k.lower() not in ["content-length"]:
                lines.append(f"--header '{k}: {v}'")
        if method.upper() in ["POST", "PUT", "PATCH"]:
            if not any(k.lower() == "content-type" for k in headers.keys()):
                lines.append("--header 'Content-Type: application/json'")
        lines.append("--header 'Accept: application/json'")

        if payload is not None and method.upper() in ["POST", "PUT", "PATCH"]:
            if isinstance(payload, (dict, list)):
                body_str = json.dumps(payload, ensure_ascii=False)
            else:
                body_str = str(payload)
            escaped_body = body_str.replace("'", "'\\''")
            lines.append(f"--data-raw '{escaped_body}'")

        return " \\\n  ".join(lines)

    def _sanitize_dict(self, data: Any) -> Any:
        """Recursively redact sensitive tokens, passwords, and PINs (preserving executable curl_command)."""
        if isinstance(data, dict):
            new_dict = {}
            for k, v in data.items():
                if k == "curl_command":
                    # Keep runnable curl command intact for direct Postman testing
                    new_dict[k] = v
                elif any(re.search(pat, k, re.IGNORECASE) for pat in self.SENSITIVE_KEYS):
                    new_dict[k] = "[REDACTED]"
                else:
                    new_dict[k] = self._sanitize_dict(v)
            return new_dict
        elif isinstance(data, list):
            return [self._sanitize_dict(item) for item in data]
        elif isinstance(data, str):
            sanitized = re.sub(r'Bearer\s+[A-Za-z0-9\-_=]+\.[A-Za-z0-9\-_=]+\.?[A-Za-z0-9\-_=]*', 'Bearer [REDACTED_JWT]', data)
            return sanitized
        return data
