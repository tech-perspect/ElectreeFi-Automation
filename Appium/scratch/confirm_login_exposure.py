"""
Confirm finding #3 from LOCAL raw logcat (no network). Reads the un-redacted AppLoginV2
response and reports which credential/secret fields are POPULATED. Secret values are masked.
"""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
TEL = BASE / "reports" / "telemetry"

SENSITIVE = ["LoginPassword", "NewLoginPassword", "CnfLoginPassword", "DecryptPassword",
             "DecryptLoginId", "PIN", "LoginViaOTP", "OtpGeneratedOn", "Token", "RefreshToken",
             "LoginId", "LastPasswordChangedOn"]

def mask(v):
    if v is None: return "null"
    s = str(v)
    if s == "": return '""  (empty)'
    if len(s) <= 6: return f'"{s[0]}***{s[-1]}"  (len {len(s)})'
    return f'"{s[:3]}…{s[-2:]}"  (len {len(s)})'

def find_login_response():
    for f in sorted(TEL.glob("*/android_logcat.txt")):
        lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        armed = False
        for line in lines:
            if "<-- 200" in line and "AppLoginV2" in line:
                armed = True  # body appears a few lines later, after the response headers
                continue
            if armed and "{" in line and '"EmployeeId"' in line and '"Token"' in line:
                frag = line[line.index("{"):]
                try:
                    return f.parent.name, json.loads(frag)
                except Exception:
                    armed = False
    return None, None

sess, resp = find_login_response()
if not resp:
    raise SystemExit("No parseable AppLoginV2 response found in raw logcat.")

print(f"Source session (local file): {sess}")
print(f"Account: EmployeeId={resp.get('EmployeeId')} name={resp.get('EmployeeDisplayName')}\n")
print("Sensitive field            Populated?  Value (masked)")
print("-" * 64)
populated = []
for k in SENSITIVE:
    present = k in resp
    v = resp.get(k)
    has = present and v not in (None, "", 0)
    if has and k not in ("LoginId",):
        populated.append(k)
    flag = "YES" if has else ("empty" if present else "absent")
    print(f"  {k:24} {flag:10} {mask(v) if present else '-'}")

print("\nVERDICT:")
cred = [k for k in populated if k in ("LoginPassword","NewLoginPassword","CnfLoginPassword","DecryptPassword","DecryptLoginId","PIN")]
if cred:
    print(f"  CONFIRMED HIGH — login response carries populated credential field(s): {cred}")
    print("  The server returns password/PIN material to the client. If DecryptPassword is")
    print("  populated, stored passwords are reversible (not hashed).")
else:
    print("  Credential fields are present but EMPTY → downgrade to LOW (DTO hygiene).")
print(f"  (Token/RefreshToken populated: {('Token' in populated, 'RefreshToken' in populated)} — expected for login.)")
