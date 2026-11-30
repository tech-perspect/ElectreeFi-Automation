"""
Passive API security audit over already-captured telemetry (reports/telemetry/**/api_summary.json).
Read-only: analyses traffic the app itself made during earlier test runs. Sends nothing.
"""
import base64
import json
import re
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TEL = BASE / "reports" / "telemetry"

# Fields a client should NOT be trusted to supply for authz/scoping (BOLA / mass-assignment signals)
AUTHZ_FIELDS = re.compile(
    r"^(user_?id|created_?by|updated_?by|org(anization)?_?id|emp_?id|customer_?id|account_?id|"
    r"owner_?id|role_?id|master_?role_?id|company_?id|is\w*admin|app_?id)$", re.I)
PII_KEYS = re.compile(r"(mobile|phone|email|otp|pin|password|dob|aadhaar|pan|address|card|cvv|token|wallet|balance)", re.I)

summaries = sorted(TEL.glob("*/api_summary.json"))
endpoints = defaultdict(lambda: {"methods": set(), "count": 0, "statuses": set(),
                                 "authz_fields": set(), "sample": None, "hosts": set()})
tokens = {}                 # jwt -> first file it appeared in (plaintext leak check)
redaction_miss = []         # curl with live token while header was [REDACTED]
missing_sec_headers = defaultdict(set)
pii_in_response = []
hosts = set()
tls_hosts = set()
total_tx = 0

SEC_HEADERS = ["strict-transport-security", "x-content-type-options", "x-frame-options",
               "content-security-policy", "cache-control"]

def jwts_in(text):
    return re.findall(r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+", text or "")

def decode_jwt(tok):
    try:
        h, p, _ = tok.split(".")
        pad = lambda s: s + "=" * (-len(s) % 4)
        head = json.loads(base64.urlsafe_b64decode(pad(h)))
        body = json.loads(base64.urlsafe_b64decode(pad(p)))
        return head, body
    except Exception:
        return None, None

def walk_keys(obj, found):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if AUTHZ_FIELDS.match(str(k)):
                found.add(str(k))
            walk_keys(v, found)
    elif isinstance(obj, list):
        for v in obj:
            walk_keys(v, found)

for f in summaries:
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        continue
    for tx in data.get("api_transactions", []):
        total_tx += 1
        url = tx.get("url", "")
        host = re.sub(r"^https?://([^/]+).*", r"\1", url)
        path = re.sub(r"^https?://[^/]+", "", url).split("?")[0]
        hosts.add(host)
        if url.startswith("https://"):
            tls_hosts.add(host)
        key = f"{tx.get('method','?')} {host}{path}"
        e = endpoints[key]
        e["methods"].add(tx.get("method"))
        e["hosts"].add(host)
        e["count"] += 1
        if tx.get("status_code"):
            e["statuses"].add(tx["status_code"])

        found = set()
        walk_keys(tx.get("request_payload"), found)
        walk_keys(tx.get("query_params"), found)
        if found:
            e["authz_fields"] |= found
            if e["sample"] is None:
                e["sample"] = tx.get("request_payload")

        # token leak: header redacted but curl carries a real JWT
        hdr = json.dumps(tx.get("request_headers", {}))
        curl = tx.get("curl_command", "")
        for t in jwts_in(curl) + jwts_in(hdr if "[REDACTED]" not in hdr else ""):
            tokens.setdefault(t, f.relative_to(BASE).as_posix())
        if "[REDACTED]" in hdr and jwts_in(curl):
            redaction_miss.append(f.relative_to(BASE).as_posix())

        # security response headers
        rh = {k.lower(): v for k, v in tx.get("response_headers", {}).items()}
        for h in SEC_HEADERS:
            if h not in rh:
                missing_sec_headers[h].add(f"{host}{path}")

        # PII echoed in responses
        resp = json.dumps(tx.get("response_payload")) if tx.get("response_payload") else ""
        if resp and PII_KEYS.search(resp):
            pii_in_response.append(f"{tx.get('method')} {path}")

print("=" * 78)
print(f"  API SECURITY AUDIT  —  {len(summaries)} sessions, {total_tx} transactions")
print("=" * 78)

print(f"\nHOSTS ({len(hosts)}):")
for h in sorted(hosts):
    print(f"   {'TLS ' if h in tls_hosts else 'PLAIN!'} {h}")
plain = hosts - tls_hosts
if plain:
    print(f"   [!] cleartext HTTP hosts: {sorted(plain)}")

print(f"\nUNIQUE ENDPOINTS: {len(endpoints)}")
bola = {k: v for k, v in endpoints.items() if v["authz_fields"]}
print(f"\n[A01 BOLA / mass-assignment] endpoints taking client-supplied identity/scope fields: {len(bola)}")
for k in sorted(bola)[:40]:
    v = bola[k]
    print(f"   {k}")
    print(f"       fields: {sorted(v['authz_fields'])}  (seen x{v['count']}, status {sorted(v['statuses'])})")

print(f"\n[A02 token leakage] distinct live JWTs found in test artifacts: {len(tokens)}")
for t, where in list(tokens.items())[:3]:
    head, body = decode_jwt(t)
    if body:
        print(f"   alg={head.get('alg')}  EmpID={body.get('EmpID')} OrgID={body.get('OrgID')} "
              f"exp-nbf={body.get('exp',0)-body.get('nbf',0)}s iss={body.get('iss')}")
    print(f"   first seen: {where}")
if redaction_miss:
    print(f"   [!] sanitizer redacts Authorization header but leaves the token in curl_command "
          f"in {len(set(redaction_miss))} sessions")

print(f"\n[response security headers] missing across endpoints:")
for h in SEC_HEADERS:
    n = len(missing_sec_headers[h])
    tag = " (HTTPS transport security)" if h == "strict-transport-security" else ""
    print(f"   {h:32} missing on {n} endpoint-paths{tag}")

print(f"\n[PII in responses] transactions whose response body contains PII-like keys: {len(pii_in_response)}")
for p in sorted(set(pii_in_response))[:15]:
    print(f"   {p}")

# write machine-readable
out = {
    "sessions": len(summaries), "transactions": total_tx,
    "hosts": sorted(hosts), "cleartext_hosts": sorted(plain),
    "endpoints_total": len(endpoints),
    "bola_candidates": {k: {"fields": sorted(v["authz_fields"]), "count": v["count"],
                            "statuses": sorted(v["statuses"]), "sample": v["sample"]} for k, v in bola.items()},
    "live_tokens_in_artifacts": len(tokens),
    "redaction_miss_sessions": sorted(set(redaction_miss)),
    "missing_security_headers": {h: sorted(list(missing_sec_headers[h]))[:50] for h in SEC_HEADERS},
}
outf = BASE / "scratch" / "api_security_findings.json"
outf.write_text(json.dumps(out, indent=2), encoding="utf-8")
print(f"\nMachine-readable findings: {outf.relative_to(BASE).as_posix()}")
