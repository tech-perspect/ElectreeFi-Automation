"""Pull concrete evidence examples from captured telemetry (read-only)."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
TEL = BASE / "reports" / "telemetry"

def find(path_sub, status=None, want_resp=False, limit=2):
    hits = []
    for f in sorted(TEL.glob("*/api_summary.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        for tx in data.get("api_transactions", []):
            if path_sub.lower() in tx.get("url", "").lower():
                if status and tx.get("status_code") != status:
                    continue
                hits.append((f.name, tx))
                if len(hits) >= limit:
                    return hits
    return hits

print("### GetUserInfoById — the 401 case vs a 200 case (is auth enforced?)")
for name, tx in find("GetUserInfoById", status=401, limit=1):
    print(f"[401] {name}  req={json.dumps(tx.get('request_payload'))}  resp={json.dumps(tx.get('response_payload'))[:200]}")
for name, tx in find("GetUserInfoById", status=200, limit=1):
    hdr = tx.get("request_headers", {})
    print(f"[200] {name}  req={json.dumps(tx.get('request_payload'))}")
    print(f"      auth header present: {'Authorization' in hdr}")

print("\n### GetOrganizationFromSecretKey (secret in body?)")
for name, tx in find("GetOrganizationFromSecretKey", limit=2):
    print(f"{name}  {tx.get('method')}  req={json.dumps(tx.get('request_payload'))}")
    r = tx.get('response_payload')
    print(f"   resp[:300]={json.dumps(r)[:300]}")

print("\n### AppLoginV2 — what the login returns (token/refresh/PII in body?)")
for name, tx in find("AppLoginV2", status=200, limit=1):
    r = tx.get("response_payload")
    keys = list(r.keys()) if isinstance(r, dict) else type(r).__name__
    print(f"{name}  response top-level keys: {keys}")
    if isinstance(r, dict):
        for k, v in r.items():
            sv = json.dumps(v)
            print(f"   {k}: {sv[:90]}")

print("\n### Does any request send Authorization over a NON-TLS / unusual header? + unauth endpoints")
# endpoints called WITHOUT an Authorization header (pre-login or broken-auth)
noauth = {}
for f in sorted(TEL.glob("*/api_summary.json")):
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        continue
    for tx in data.get("api_transactions", []):
        hdr = {k.lower(): v for k, v in tx.get("request_headers", {}).items()}
        path = re.sub(r"^https?://[^/]+", "", tx.get("url","")).split("?")[0]
        if "authorization" not in hdr:
            noauth.setdefault(f"{tx.get('method')} {path}", 0)
            noauth[f"{tx.get('method')} {path}"] += 1
print("endpoints seen WITHOUT Authorization header (expected for pre-login only):")
for k, n in sorted(noauth.items()):
    print(f"   x{n:<3} {k}")
