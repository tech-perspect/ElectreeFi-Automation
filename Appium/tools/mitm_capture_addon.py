"""mitmdump addon: append every app API call to a JSONL file (path from CAPTURE_FILE env var)."""
import json
import os
import time

CAPTURE_FILE = os.environ.get("CAPTURE_FILE", "api_capture.jsonl")
HOST_FILTER = [h.strip() for h in os.environ.get("CAPTURE_HOSTS", "").split(",") if h.strip()]
MAX_BODY = 20000


def _text(content):
    if not content:
        return ""
    try:
        s = content.decode("utf-8")
    except UnicodeDecodeError:
        return f"<{len(content)} bytes binary>"
    return s if len(s) <= MAX_BODY else s[:MAX_BODY] + "...<truncated>"


def response(flow):
    host = flow.request.pretty_host
    if HOST_FILTER and not any(h in host for h in HOST_FILTER):
        return
    rec = {
        "ts": time.strftime("%Y-%m-%d %H:%M:%S"),
        "method": flow.request.method,
        "url": flow.request.pretty_url,
        "host": host,
        "path": flow.request.path,
        "status": flow.response.status_code,
        "duration_ms": int((flow.response.timestamp_end - flow.request.timestamp_start) * 1000),
        "request_headers": dict(flow.request.headers),
        "request_body": _text(flow.request.raw_content),
        "response_headers": dict(flow.response.headers),
        "response_body": _text(flow.response.raw_content),
    }
    with open(CAPTURE_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
