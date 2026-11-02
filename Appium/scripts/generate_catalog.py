"""
Generate utils/electreefi_catalog.py (ALL phases) from Documents\\ElectreeFi_TestCases.xlsx.

Usage: venv\\Scripts\\python.exe scripts\\generate_catalog.py <xlsx> [<extra sys.path for openpyxl>]
Phase rules live in PHASE_BY_SHEET / PHASE_OVERRIDES below - edit there and regenerate.
"""
import pprint
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

if len(sys.argv) > 2:
    sys.path.insert(0, sys.argv[2])
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
XLSX = sys.argv[1]
OUT = Path(__file__).resolve().parent.parent / "utils" / "electreefi_catalog.py"

# sheet -> (phase, module label, id prefix)
PHASE_BY_SHEET = OrderedDict([
    ("SignUP", (1, "Sign Up", "")),
    ("Login", (1, "Login", "")),
    ("CoorporateLogin", (1, "Corporate Login", "")),
    ("EditProfileTest", (1, "Edit Profile", "")),
    ("ChangePIN", (1, "Change PIN", "")),
    ("ForgotPIN", (1, "Forgot PIN", "")),
    ("ManageVehicles", (1, "Manage Vehicles", "")),
    ("RoutePlanner", (1, "Route Planner", "")),
    ("Complaint", (1, "Complaint", "")),
    ("ChargerPageMisllenousTest", (1, "Station Page", "CPM-")),
    ("WalletRecharge", (3, "Wallet", "")),
    ("ManageSubscriptions", (3, "Subscriptions", "")),
    ("ScheduledBooking", (4, "Scheduled Booking", "SB-")),
    ("Invoice", (4, "Invoice", "")),
    ("Station Based Charging", (4, "Station Charging", "STN-")),
    ("MapBasedCharging", (4, "Map Charging", "MAP-")),
    ("Search And Charge OCPP", (4, "Search & Charge OCPP", "SOCPP-")),
    ("Search and Charge OCPI", (4, "Search & Charge OCPI", "SOCPI-")),
    ("Search and ChargeThirdParty", (4, "Search & Charge 3rd Party", "S3P-")),
    ("Search and Charge Captive", (4, "Search & Charge Captive", "SCAP-")),
    ("ScanQR_OCPP", (4, "Scan QR OCPP", "QOCPP-")),
    ("ScanQROCPP_CorporateUser", (4, "Scan QR OCPP Corporate", "QOCPPC-")),
    ("ScanQROCPP_NewUser", (4, "Scan QR OCPP New User", "QOCPPN-")),
    ("ScanQRThirdParty", (4, "Scan QR 3rd Party", "Q3P-")),
    ("ScanQRThirdPartyCorporateUser", (4, "Scan QR 3rd Party Corporate", "Q3PC-")),
    ("ScanQR_Captive", (4, "Scan QR Captive", "QCAP-")),
    ("ScanQR_PostPayment", (4, "Scan QR Post-Payment", "QPOST-")),
    ("ScanQR&ChargeWithSubscriptionTe", (4, "Scan QR Subscription", "QSUB-")),
    ("ScanQR-OCPI-EndUser", (4, "Scan QR OCPI", "QOCPI-")),
    ("ScanQR-OCPI-CoporateUser", (4, "Scan QR OCPI Corporate", "QOCPIC-")),
    ("ScanQR-OCPI-NewUser", (4, "Scan QR OCPI New User", "QOCPIN-")),
    ("Map_OCPI_EndUser", (4, "Map OCPI", "MOCPI-")),
    ("Map_OCPI_CorporateUser", (4, "Map OCPI Corporate", "MOCPIC-")),
    ("Map_OCPI_New User", (4, "Map OCPI New User", "MOCPIN-")),
    ("Map-OCPP-ENDUsers", (4, "Map OCPP", "MOCPP-")),
    ("Map-OCPP-Corporate", (4, "Map OCPP Corporate", "MOCPPC-")),
    ("Map-OCPP-New User", (4, "Map OCPP New User", "MOCPPN-")),
    ("Map-ThirdParty-EndUser", (4, "Map 3rd Party", "M3P-")),
    ("Map-ThirdParty-CorUse", (4, "Map 3rd Party Corporate", "M3PC-")),
    ("Map-WithSubscriptionEndUser", (4, "Map Subscription", "MSUB-")),
    ("Map_Captive_Charging_TestCases", (4, "Map Captive", "MCAP-")),
    ("3rdPartywith3rdpaymentgateway", (4, "3rd Party Payment Gateway", "3PPG-")),
    ("Plug and charge", (4, "Plug & Charge", "PNC-")),
    ("RFID based charging", (4, "RFID Charging", "RFID-")),
])
# (sheet, original id, name-prefix or None) -> phase
PHASE_OVERRIDES = {
    ("SignUP", "TCSU003"): 2,
    ("SignUP", "TCSU006"): 2,
    ("ChargerPageMisllenousTest", "TCMBC05"): 4,
    ("WalletRecharge", "TCAMW04"): 4,
}

ID_RX = re.compile(r"^\s*(TC[A-Z_]*\d+[A-Z]?)", re.I)


def split_steps(text):
    if not text:
        return []
    parts = re.split(r"\n+|(?<=[^\d\s])\s*(?=\d{1,2}\.\s?[A-Za-z])", str(text))
    return [re.sub(r"^\d{1,2}\.\s*", "", p).strip(" /") for p in parts if p and p.strip(" /")]


def header_index(header, *names):
    for n in names:
        for i, h in enumerate(header):
            if h.startswith(n):
                return i
    return None


catalog, seen_ids, seen_rows = [], set(), set()
wb = openpyxl.load_workbook(XLSX, data_only=True)
for ws in wb.worksheets:
    sheet = ws.title.strip()
    if sheet not in PHASE_BY_SHEET:
        print(f"!! sheet '{sheet}' has no phase mapping - skipped")
        continue
    phase, module, prefix = PHASE_BY_SHEET[sheet]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h or "").strip().lower() for h in rows[0]]
    c_id = header_index(header, "test case id", "tc_id", "testcaseid")
    c_name = header_index(header, "test case name", "test case title", "test scenario", "scenario", "testcasename")
    c_pre = header_index(header, "precondition")
    c_steps = header_index(header, "test steps", "test step", "steps")
    c_exp = header_index(header, "expected", "expectedresult")
    c_stepno = header_index(header, "step no")
    current = None
    for r in rows[1:]:
        raw_id = str(r[c_id] or "").strip() if c_id is not None else ""
        m = ID_RX.match(raw_id)
        if not m:
            if current is not None and c_stepno is not None and c_steps is not None and r[c_steps]:
                current["steps"].append(str(r[c_steps]).strip())       # step-per-row layout
                if c_exp is not None and r[c_exp] and not current["expected_result"]:
                    current["expected_result"] = str(r[c_exp]).strip()
            continue
        orig = m.group(1).upper()
        name = str(r[c_name] or "").strip() if c_name is not None else ""
        if not name or (sheet, orig, name) in seen_rows:
            current = None
            continue
        seen_rows.add((sheet, orig, name))
        tid = prefix + orig
        while tid in seen_ids:
            tid += "-B" if not tid.endswith("-B") else "B"
        seen_ids.add(tid)
        pre = []
        if c_pre is not None and r[c_pre]:
            pre = [p.strip(" /") for p in re.split(r"\n|,|;", str(r[c_pre])) if p.strip(" /")]
        steps = split_steps(r[c_steps]) if c_steps is not None else []
        current = {
            "id": tid, "source_id": orig, "sheet": sheet, "phase": PHASE_OVERRIDES.get((sheet, orig), phase),
            "name": name, "module": module, "priority": "P1",
            "associated_api": "Captured live from device logs",
            "steps": steps, "prerequisites": pre or ["App installed", "Internet ON"],
            "expected_result": str(r[c_exp] or "").strip() if c_exp is not None else "",
            "actual_result": "Not executed yet.", "status": "READY", "duration": "--",
        }
        catalog.append(current)

# Runner-only cases that are not in the workbook (added at the top of Phase 1)
EXTRA_CASES = [{
    "id": "TCAPP001", "source_id": "TCAPP001", "sheet": "(runner)", "phase": 1, "name": "App launch stability - no crash / ANR",
    "module": "App Stability", "priority": "P0", "associated_api": "Captured live from device logs",
    "steps": ["Force-stop the app", "Cold-start the app", "Wait for Login or Home screen (max 25s)",
              "Check logcat for FATAL EXCEPTION / ANR of the app", "Repeat 3 times"],
    "prerequisites": ["App installed", "Device connected"],
    "expected_result": "App reaches Login/Home on every cold start; no crash, ANR or 'keeps stopping' dialog.",
    "actual_result": "Not executed yet.", "status": "READY", "duration": "--",
}]
catalog[:0] = EXTRA_CASES

# Basic sanity: fast, non-destructive checks of the core screens (no OTP, no data changes). Marked P0.
SANITY = {
    "TCAPP001",
    "TCLP001", "TCLP002", "TCLP004", "TCLP005", "TCLP009",
    "TCSU009", "TCSU014", "TCSU023", "TCSU025", "TCSU026", "TCSU027", "TCSU029", "TCSU033",
    "TCCP002", "TCCP004", "TCCP005", "TCCP008",
    "TCEP002", "CPM-TCMBC03", "TCMV002",
}
for t in catalog:
    t["description"] = " -> ".join(t["steps"])
    t["module"] = f"Phase {t['phase']} · {t['module']}"
    t["sanity"] = t["id"] in SANITY
    if t["sanity"]:
        t["priority"] = "P0"
missing = SANITY - {t["id"] for t in catalog}
if missing:
    raise SystemExit(f"Sanity ids not in workbook: {missing}")
catalog.sort(key=lambda t: t["phase"])   # stable: keeps workbook order inside a phase

OUT.write_text(
    'r"""ElectreeFi test catalog (all phases) - GENERATED by scripts\\generate_catalog.py from\n'
    'Documents\\ElectreeFi_TestCases.xlsx. Do not hand-edit; change the workbook or the generator and regenerate.\n'
    'Phase 1 = app only, 2 = CMS web, 3 = payment gateway, 4 = charger simulator / charging."""\n\n'
    "ALL_TESTS = " + pprint.pformat(catalog, indent=1, width=140, sort_dicts=False) + "\n\n"
    "def tests_for_phase(*phases):\n    return [t for t in ALL_TESTS if t['phase'] in phases]\n",
    encoding="utf-8")
print(len(catalog), "cases ->", OUT)
for p, n in sorted(Counter(t["phase"] for t in catalog).items()):
    print(f"  Phase {p}: {n}")
