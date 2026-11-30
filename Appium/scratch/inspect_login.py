"""Inspect AuthenticationModeGetByNumber + AppLoginV2 request shape (read-only, from captures)."""
import json
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
TEL = BASE / "reports" / "telemetry"
seen_login = seen_mode = 0
for f in sorted(TEL.glob("*/api_summary.json")):
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        continue
    for tx in data.get("api_transactions", []):
        u = tx.get("url", "")
        if "AuthenticationModeGetByNumber" in u and seen_mode < 1:
            seen_mode += 1
            print("=== AuthenticationModeGetByNumber ===")
            print("req:", json.dumps(tx.get("request_payload")))
            print("resp:", json.dumps(tx.get("response_payload"))[:400])
        if "AppLoginV2" in u and seen_login < 1:
            seen_login += 1
            print("\n=== AppLoginV2 request keys (what the client sends to log in) ===")
            rp = tx.get("request_payload")
            if isinstance(rp, dict):
                for k, v in rp.items():
                    print(f"   {k}: {json.dumps(v)[:60]}")
    if seen_login and seen_mode:
        break
