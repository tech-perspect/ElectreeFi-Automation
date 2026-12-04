"""
Appium catalog sync: makes the Cockpit test catalog match the REAL pytest code.

Collects `Appium/tests/android/staging` (Android) and `Appium/tests/ios` (iOS) with
`Appium/tools/collect_catalog.py`, then upserts one test_cases row per pytest node id
(project `chargein`, framework `appium`). Rows are matched by `pytest_nodeid`; older Appium
rows that no longer match any runnable test are deactivated (is_active = 0), never deleted.
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

try:
    import db_manager
except Exception:  # pragma: no cover
    from utils import db_manager

SYNC_SCOPES = {"tests/android/device_checks": "android", "tests/android/staging": "android", "tests/ios": "ios"}
PROJECT_KEY = "chargein"


def _appium_dir():
    here = Path(__file__).resolve().parent.parent.parent      # repo root (automation / Robo_and_Appium)
    for cand in (here / "Appium", here.parent / "Appium"):
        if (cand / "tests").exists():
            return cand
    raise FileNotFoundError("Appium/ folder not found next to Unified_Cockpit")


def _appium_python(appium_dir: Path):
    env_py = os.getenv("APPIUM_PYTHON")
    if env_py:
        return env_py
    for cand in (appium_dir / "venv" / "Scripts" / "python.exe", appium_dir / "venv" / "bin" / "python3",
                 appium_dir.parent / "venv" / "Scripts" / "python.exe", appium_dir.parent / "venv" / "bin" / "python3"):
        if cand.exists():
            return str(cand)
    return sys.executable


def collect():
    appium_dir = _appium_dir()
    cmd = [_appium_python(appium_dir), str(appium_dir / "tools" / "collect_catalog.py"), *SYNC_SCOPES]
    proc = subprocess.run(cmd, cwd=str(appium_dir), capture_output=True, text=True, timeout=300,
                          encoding="utf-8", errors="replace")
    last = (proc.stdout or "").strip().splitlines()[-1:] or [""]
    try:
        data = json.loads(last[0])
    except Exception:
        raise RuntimeError(f"pytest collection failed (rc={proc.returncode}): {(proc.stdout + proc.stderr)[-1500:]}")
    if data.get("rc") not in (0, 5) and not data.get("items"):
        raise RuntimeError(f"pytest collection returned rc={data.get('rc')}: {(proc.stdout + proc.stderr)[-1500:]}")
    return data["items"]


def _humanize(func_name):
    base = re.sub(r"^test_?", "", func_name)
    base = re.sub(r"_TC[A-Z]*\d+[A-Z]?$", "", base, flags=re.IGNORECASE)
    base = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", base).replace("_", " ")
    return re.sub(r"\s+", " ", base).strip().title() or func_name


def _code_from_name(func_name):
    m = re.search(r"_(TC[A-Z]*\d+[A-Z]?)$", func_name, flags=re.IGNORECASE)
    return m.group(1).upper() if m else None


# --------------------------------------------------------------------------- Charge_IN focus modules
# One module per app feature: the hand-written device checks and the converted Java (staging) tests of
# the same feature live together. Codes start with mob_ so the Orchestrator treats them as Android.
FOCUS_MODULES = {
    "login": ("mob_app_login", "Login"),
    "signup": ("mob_app_signup", "Sign Up"),
    "vehicles": ("mob_app_vehicles", "Manage Vehicles"),
    "legal": ("mob_app_legal", "Legal Documents"),
    "change_pin": ("mob_app_change_pin", "Change PIN"),
    "contact": ("mob_app_contact", "Contact Us"),
    "faq": ("mob_app_faq", "FAQ's"),
    "complaint": ("mob_app_complaint", "Complaint or Grievance"),
    "support_ticket": ("mob_app_support_ticket", "Support Ticket"),
    # Homepage feature modules (cases written 2026-12-03, not automated yet: reported as Skipped)
    "home_search": ("mob_app_home_search", "Homepage - Search Location"),
    "home_filter": ("mob_app_home_filter", "Homepage - Filter"),
    "home_notifications": ("mob_app_home_notifications", "Homepage - Notifications"),
    "home_available": ("mob_app_home_available", "Homepage - Available"),
    "home_nearby": ("mob_app_home_nearby", "Homepage - Nearby Stations (20 Km)"),
    "home_legend": ("mob_app_home_legend", "Homepage - Legend"),
    "home_favourite": ("mob_app_home_favourite", "Homepage - Favourite"),
    "home_saved_route": ("mob_app_home_saved_route", "Homepage - Saved Route"),
    "home_charging_stations": ("mob_app_home_stations", "Homepage - Charging Stations"),
    "home_refresh": ("mob_app_home_refresh", "Homepage - Refresh"),
    "home_location": ("mob_app_home_location", "Homepage - Location Icon"),
    "charging_pay": ("mob_charging_payments", "Mobile - Charging (Payment Gateway & Wallet)"),
    # Merged 2026-12-04: one module per feature instead of several overlapping ones
    "profile": ("mob_app_edit_profile", "Edit Profile"),
    "settings": ("mob_app_settings", "Settings"),
    "branding": ("mob_app_branding", "App Branding"),
    "subscriptions": ("mob_app_subscriptions", "Mobile - Subscriptions"),
}
_DEVICE_PREFIX = {"LOG": "login", "SGN": "signup", "MV": "vehicles", "LD": "legal", "CP": "change_pin",
                  "CU": "contact", "FAQ": "faq", "CG": "complaint", "ST": "support_ticket",
                  "HSL": "home_search", "HFL": "home_filter", "HNT": "home_notifications", "HAV": "home_available",
                  "HNS": "home_nearby", "HLG": "home_legend", "HFV": "home_favourite", "HSR": "home_saved_route",
                  "HCS": "home_charging_stations", "HRF": "home_refresh", "HLI": "home_location",
                  # merged 2026-12-04
                  "SR": "home_saved_route", "PRF": "profile", "EP": "profile", "DP": "profile"}
# Hidden from the UI on the user's request (2026-12-04): rows are kept in the DB (never deleted) with
# is_active = 0, so the catalog, counts, Orchestrator and exports skip them. Remove a code to show it again.
HIDDEN_MODULES = {"mob_map_station_charging", "mob_scan_qr_charging", "mob_charging_payments", "ios_ios_sanity",
                  "mob_rfid_plug_charge", "mob_wallet_payments", "mob_bookings_routes", "mob_miscellaneous",
                  "mob_app_subscriptions", "mob_static_pages"}
# Phase 3 device checks split into the Homepage feature they test (by check number)
_P3_MODULE = [(range(1, 10), "branding"), (range(10, 22), "home_filter"), (range(22, 24), "home_nearby"),
              (range(24, 30), "home_filter"), (range(30, 40), "home_charging_stations"),
              (range(40, 42), "home_legend"), (range(42, 50), "home_available")]
# Staging test classes that are a second copy of another class in the same file (key "file_stem::Class")
SUPERSEDED_CLASSES = {
    "test_profile_settings::TestEditProfileTest2": "duplicate of TestEditProfileTest (same TCEP001-TCEP07)",
}
# Staging test -> feature module, for the files whose tests belong to different features
_STAGING_FOCUS = {
    "test_miscellaneous::test_FindChargingStationFilter": "home_filter",
    "test_miscellaneous::test_ConnectorFilters": "home_filter",
    "test_miscellaneous::test_LoginFilterTest_TCF001": "home_filter",
    "test_miscellaneous::test_FindFavoriteChargingStationFilter": "home_favourite",
    "test_miscellaneous::test_FindFrequentlyVisitedChargingStationFilter": "home_filter",
    "test_static_pages::test_SettingsPage_TCSP10": "settings",
}

# Converted staging tests already covered by a real device check: left out of the sync, so they are
# deactivated (is_active = 0, never deleted). Key "file_stem::function" -> covering device check id.
SUPERSEDED = {
    # Change PIN
    "test_pin_auth::test_LoginForChangePin_TCCP001": "CP-001",
    "test_pin_auth::test_ValidateUIOfChangePin_TCCP02": "CP-001",
    "test_pin_auth::test_VerifyBackButton_TCCP03": "CP-013",
    "test_pin_auth::test_VerifyPageTitle_TCCP04": "CP-001",
    "test_pin_auth::test_BlankPINS_TCCP06": "CP-003",
    "test_pin_auth::test_WrongCurrentPIN_TCCP07": "CP-010",
    "test_pin_auth::test_Digit5CurrentPIN_TCCP07": "CP-012",
    "test_pin_auth::test_BlankNewPIN_TCCP08": "CP-005",
    "test_pin_auth::test_DifferentNewAndConfirmPIN_TCCP10": "CP-008",
    "test_pin_auth::test_BlankConfirmPIN_TCCP11": "CP-007",
    "test_pin_auth::test_VerifyMaskingFunctionalityPIN_TCCP13": "CP-011",
    "test_pin_auth::test_ClearButtonPIN_TCCP14": "CP-002",
    # Legal Documents
    "test_static_pages::test_privacypolicypage_TCSP03": "LD-002",
    "test_static_pages::test_RefundAndCancelpolicypage_TCSP04": "LD-003",
    "test_static_pages::test_TermsandConditionspage_TCSP06": "LD-004",
    "test_static_pages::test_AboutUsPage_TCSP07": "LD-005",
    # Contact Us / FAQ's / Complaint or Grievance / Support Ticket (device checks, 2026-12-03)
    "test_static_pages::test_contactuspage_TCSP02": "CU-001",
    "test_static_pages::test_FAQPage_TCSP08": "FAQ-001",
    "test_static_pages::test_ComplaintsPage_TCSP09": "CG-001",
    "test_subscriptions_complaints::test_loginforComplaintTest_TCCT01": "CG-001",
    "test_subscriptions_complaints::test_CreateTicket_TCCT02": "ST-001",
    "test_subscriptions_complaints::test_BackbuttonAfterCreateTicket_TCCT03": "CG-006",
    # Manage Vehicles
    "test_vehicles::test_AddnewVehicleLogin_TCMV001": "MV-001",
    "test_vehicles::test_editmenu_TCMV02": "MV-012",
    "test_vehicles::test_VehiclemanufaturerList_TCMV002": "MV-002",
    "test_vehicles::test_verifySubmitWithoutData_TCMV003": "MV-003",
    "test_vehicles::test_addvehicle_TCMV004": "MV-013",
    "test_login_auth::test_AddnewVehicleLogin_TCMV001": "MV-001",
    # Login
    "test_login_auth::test_Login": "LOG-001",
    "test_login_auth::test_loginfunctionality": "LOG-001",
    "test_login_auth::test_LoginWithValidCredentials_TCLP001": "LOG-001",
    "test_login_auth::test_BlankMobileLogin_TCLP002": "LOG-002",
    # Sign Up: fields that do not exist on the Charge_IN Registration screen (removed from the suite)
    "test_signup::test_SignupBlankName_TCSU14": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignupShortName_TCSU15": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignupLongName_TCSU16": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignupNumericName_TCSU17": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignupAlphaNumericName_TCSU18": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignuSpaceinBetweenName_TCSU19": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignuSpaceStartingName_TCSU20": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignuSpaceInLastName_TCSU21": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_SignuSpaceInLastandFirstName_TCSU22": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_NameFieldPlaceHolderText_TCSU25": "removed: Charge_IN Registration has no Name field",
    "test_signup::test_AlreadyusedEmailforDontSetPINNOW_TCSU34": "removed: Charge_IN Registration has no Email field",
    "test_signup::test_AlreadyusedEmailforsetPINnow_TCSU35": "removed: Charge_IN Registration has no Email field",
    "test_signup::test_corporateuserregistrion_TCSU34": "removed: Charge_IN has no Corporate account type",
    # Same test as test_signup::test_userdelete_TCSU003 (copy inside the login file)
    "test_login_auth::test_userdelete_TCSU003": "SGN-003",
    # Sign Up: every converted test is now a real device check (or a skipped OTP / CMS case)
    "test_signup::test_SignupWithOtpAndPin_TCSU001": "SGN-001 / SGN-038",
    "test_signup::test_userLoginwithpin_TCSU002": "SGN-002 / SGN-039",
    "test_signup::test_userdelete_TCSU003": "SGN-003 / SGN-040",
    "test_signup::test_SignupWithDontSetPinNow_TCSU004": "SGN-004",
    "test_signup::test_userloginwithotp_TCSU005": "SGN-005",
    "test_signup::test_userdelete_TCSU006": "SGN-006",
    "test_signup::test_SignupWithshortmobilenumber_TCSU07": "SGN-007",
    "test_signup::test_SignupWithLongmobilenumber_TCSU08": "SGN-008",
    "test_signup::test_SignupBlankNumber_TCSU09": "SGN-009",
    "test_signup::test_SignupWithAlphamobilenumber_TCSU10": "SGN-010",
    "test_signup::test_SignupWithSpaceinmobilenumber_TCSU11": "SGN-011",
    "test_signup::test_SignupWithSpaceinmobilenumberLast_TCSU12": "SGN-012",
    "test_signup::test_SignupWithSpaceinmobilenumberINStart_TCSU13": "SGN-013",
    "test_signup::test_SignUpWithoutclickingagreecheckbox_TCSU23": "SGN-023",
    "test_signup::test_ClickingmultipleTimeonRegisterButton_TCSU24": "SGN-024",
    "test_signup::test_MobileFieldPlaceHolderText_TCSU26": "SGN-026",
    "test_signup::test_RegistrationBtnPlaceHolderText_TCSU27": "SGN-027",
    "test_signup::test_AgreeTextValidation_TCSU28": "SGN-028",
    "test_signup::test_PageTitle_TCSU29": "SGN-029",
    "test_signup::test_PrivacyPolicy_TCSU30": "SGN-030",
    "test_signup::test_TermsAndConditionLink_TCSU31": "SGN-031",
    "test_signup::test_PrivacyPolicyLink_TCSU32": "SGN-032",
    "test_signup::test_Backbutton_TCSU33": "SGN-033",
    "test_signup::test_SignupWithSetPinbutOtpNotentered_TCSU36": "SGN-036",
    # Login: replaced by device checks, or removed because Charge_IN has no such feature
    "test_login_auth::test_Loginpermissionnotallowed_TCLPNA001": "LOG-030",
    "test_login_auth::test_Loginpermissiondontallow_TCLP001": "LOG-030",
    "test_login_auth::test_Loginpermissiondontallow_TCLP003": "LOG-030",
    "test_login_auth::test_browserloginTest": "removed: Charge_IN Login has no guest / skip-login link",
    "test_login_auth::test_LoginWithValidCredentials_TCCLP001": "removed: Charge_IN has no corporate login",
    "test_login_auth::test_Corporateloginwithotp_TCSU005": "removed: Charge_IN has no corporate login",
    "test_login_auth::test_LoginSecuritywithwrongpin1_TCLPS01": "LOG-031",
    "test_login_auth::test_LoginSecuritywithwrongpin2_TCLPS02": "LOG-031",
    "test_login_auth::test_LoginSecuritywithwrongpin3_TCLPS03": "LOG-031",
    "test_login_auth::test_LoginSecuritywithwrongpin4_TCLPS04": "LOG-031",
    "test_login_auth::test_LoginSecuritywithwrongpin5_TCLPS05": "LOG-031",
    "test_login_auth::test_LoginSecuritywithwrongpin6_TCLPS06": "LOG-031",
    "test_login_auth::test_Loginunregistereduser_TCLP004": "LOG-040",
    "test_login_auth::test_Loginwithwrongpin1_TCLP005": "LOG-004",
    "test_login_auth::test_Loginwithwrongpin2_TCLP006": "LOG-004",
    "test_login_auth::test_Loginwithwrongpin3_TCLP007": "LOG-004",
    "test_login_auth::test_Loginwithwrongpin4_TCLP008": "LOG-004",
    "test_login_auth::test_LoginunregistereduserForKuwait_TCLP09": "removed: Charge_IN login is India-only (+91 fixed)",
    "test_login_auth::test_LoginunregistereduserForUAE_TCLP10": "removed: Charge_IN login is India-only (+91 fixed)",
    "test_login_auth::test_Loginwithblankpin_TCLP011": "LOG-047",
    "test_pin_auth::test_ForgotPIN_TCFP01": "LOG-005",
    "test_pin_auth::test_VerifyLoginWIthNewPIN_TCFP02": "LOG-052",
    "test_pin_auth::test_ForgotPINWrongotp_TCFP03": "LOG-053",
    # Edit Profile merge (2026-12-04): covered by the Profile device checks
    "test_profile_settings::test_LoginEditProfile_TCEP001": "PRF-002",
    "test_profile_settings::test_VerifyPreFilledData_TCEP02": "PRF-003",
    "test_profile_settings::test_EmailTextFieldValidation_TCEP05_variant": "duplicate of TCEP05",
    # Miscellaneous cleanup: practice / scratch code from the Java project, not real test cases
    "test_miscellaneous::test_setup": "removed: scratch code, not a test case",
    "test_miscellaneous::test_SimulatorTest": "removed: scratch code, not a test case",
    "test_miscellaneous::test_simu": "removed: scratch code, not a test case",
    "test_miscellaneous::test_loginTest": "removed: TestNG groups demo, not a test case",
    "test_miscellaneous::test_bookingTest": "removed: TestNG groups demo, not a test case",
    "test_miscellaneous::test_login": "removed: TestNG groups demo, not a test case",
    "test_miscellaneous::test_login_variant": "removed: TestNG groups demo, not a test case",
    "test_miscellaneous::test_testSomething": "removed: TestNG groups demo, not a test case",
    "test_miscellaneous::test_createBooking": "removed: TestNG groups demo, not a test case",
    "test_miscellaneous::test_verifyTransactionDetails": "removed: soft-assertion demo, not a test case",
    # Miscellaneous: copies of tests that live in their own module
    "test_miscellaneous::test_LoginWithValidCredentials_TCLP001": "LOG-001",
    "test_miscellaneous::test_BookingInvoice_TCBD002": "duplicate of Wallet Payments TCBD002",
    "test_miscellaneous::test_AmountBasedChargingWithPaymentgateway_TCCWPGU03": "duplicate of Charging TCCWPGU03",
}
_LEGAL_STATIC = {"test_privacypolicypage_TCSP03", "test_RefundAndCancelpolicypage_TCSP04",
                 "test_TermsandConditionspage_TCSP06", "test_AboutUsPage_TCSP07"}


def _staging_key(item):
    return f"{Path(item['file']).stem}::{item['function']}"


def _class_of(item):
    parts = item["nodeid"].split("::")
    return parts[1] if len(parts) > 2 else ""


def _focus_key(item):
    """Feature module for a Charge_IN Android test, or None to keep the default per-file module."""
    if item["platform"] != "android":
        return None
    stem, func, cls = Path(item["file"]).stem, item["function"], _class_of(item)
    if "device_checks" in item["file"]:
        m = re.search(r"\[([A-Z0-9]+)-(\d+)", item["name"])
        if m and m.group(1) == "P3":
            n = int(m.group(2))
            return next((k for r, k in _P3_MODULE if n in r), None)
        return _DEVICE_PREFIX.get(m.group(1)) if m else None
    if f"{stem}::{func}" in _STAGING_FOCUS:
        return _STAGING_FOCUS[f"{stem}::{func}"]
    if stem == "test_profile_settings":
        return "settings" if cls == "TestSettingTest" else "profile"
    if stem == "test_subscriptions_complaints" and not func.endswith(("_TCCT01", "_TCCT02", "_TCCT03")):
        return "subscriptions"
    if stem == "test_signup":
        return "signup"
    if stem == "test_vehicles":
        return "vehicles"
    if stem == "test_pin_auth":
        return "login" if cls == "TestForgotPINTest" else "change_pin"
    if stem == "test_static_pages":
        if func in _LEGAL_STATIC:
            return "legal"
        return {"test_contactuspage_TCSP02": "contact", "test_FAQPage_TCSP08": "faq",
                "test_ComplaintsPage_TCSP09": "complaint"}.get(func)
    if stem == "test_subscriptions_complaints" and func.endswith(("_TCCT01", "_TCCT02", "_TCCT03")):
        return "support_ticket" if func.endswith("_TCCT02") else "complaint"
    if stem == "test_login_auth":
        if cls in ("TestLoginAndChargeWithPaymentGateway", "TestLoginAndChargeWithWallet"):
            return "charging_pay"
        if func == "test_userdelete_TCSU003":
            return "signup"
        if func == "test_AddnewVehicleLogin_TCMV001":
            return "vehicles"
        return "login"
    return None


def _module_for(item):
    platform = item["platform"]
    focus = _focus_key(item)
    if focus:
        return FOCUS_MODULES[focus]
    if item.get("module_name"):                       # explicit module (hand-written device checks)
        slug = re.sub(r"[^a-z0-9]+", "_", item["module_name"].lower()).strip("_")[:40]
        label = "iOS" if platform == "ios" else "Android"
        return f"{'ios' if platform == 'ios' else 'mob'}_chk_{slug}", f"{label} - {item['module_name']}"
    stem = Path(item["file"]).stem.replace("test_", "", 1)
    prefix = "ios" if platform == "ios" else "mob"
    label = "iOS" if platform == "ios" else "Mobile"
    return f"{prefix}_{stem}", f"{label} - {stem.replace('_', ' ').title()}"


def sync(dry_run=False, actor="system"):
    items = collect()
    for it in items:
        scope = next((s for s in SYNC_SCOPES if it["file"].startswith(f"{s}/") or it["file"].startswith(s)), None)
        it["platform"] = SYNC_SCOPES.get(scope, "android")
    collected = len(items)
    superseded = [it for it in items if "staging" in it["file"] and (
        _staging_key(it) in SUPERSEDED or f"{Path(it['file']).stem}::{_class_of(it)}" in SUPERSEDED_CLASSES)]
    items = [it for it in items if it not in superseded]      # deactivated below: a device check covers them

    summary = {"collected": collected, "superseded": len(superseded), "created": 0, "updated": 0, "deactivated": 0,
               "modules_created": 0, "modules_removed": 0, "by_platform": {}, "dry_run": dry_run}
    for it in items:
        summary["by_platform"][it["platform"]] = summary["by_platform"].get(it["platform"], 0) + 1
    if dry_run:
        summary["sample"] = items[:10]
        return summary

    now = datetime.now().isoformat()
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    try:
        prow = c.execute("SELECT id FROM projects WHERE key = ?", (PROJECT_KEY,)).fetchone()
        if not prow:
            raise RuntimeError(f"Project '{PROJECT_KEY}' not found")
        pid = prow["id"]

        modules = {r["code"]: r["id"] for r in c.execute("SELECT id, code FROM test_modules WHERE project_id = ?", (pid,))}
        by_nodeid = {r["pytest_nodeid"]: dict(r) for r in c.execute(
            "SELECT id, code, pytest_nodeid FROM test_cases WHERE project_id = ? AND pytest_nodeid IS NOT NULL", (pid,))}
        used_codes = {r["code"]: r["pytest_nodeid"] for r in c.execute(
            "SELECT code, pytest_nodeid FROM test_cases WHERE project_id = ?", (pid,))}
        per_module_seq = {}
        seen_nodeids = set()

        for it in items:
            m_code, m_name = _module_for(it)
            if m_code not in modules:
                c.execute("INSERT INTO test_modules (project_id, code, name, icon, description, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                          (pid, m_code, m_name, "🍎" if it["platform"] == "ios" else "📱",
                           f"Auto-synced from {it['file']}", now))
                modules[m_code] = c.lastrowid
                summary["modules_created"] += 1
            module_id = modules[m_code]

            title = _humanize(it["function"])
            if it["name"] != it["function"]:                        # parametrized: keep the param id
                title = f"{title} {it['name'][len(it['function']):]}".strip()
            if it.get("title"):
                title = it["title"]
            qa = it.get("qa") if isinstance(it.get("qa"), dict) else None
            qa_json = json.dumps(qa, ensure_ascii=False) if qa else None
            desc = (qa or {}).get("description") or it["doc"] or f"{title}. Automated Appium {it['platform']} scenario from {it['file']}."
            tags = ",".join(m for m in it["markers"] if m not in ("android", "ios")) or None
            active = 0 if m_code in HIDDEN_MODULES else 1
            if active:
                seen_nodeids.add(it["nodeid"])
            else:
                summary["hidden"] = summary.get("hidden", 0) + 1

            existing = by_nodeid.get(it["nodeid"])
            if existing:
                c.execute("""UPDATE test_cases SET module_id = ?, name = ?, description = ?, framework = 'appium',
                             platform = ?, suite_file = ?, target_tags = ?, is_active = ?, updated_at = ?, qa_spec = ? WHERE id = ?""",
                          (module_id, title, desc, it["platform"], it["file"], tags, active, now, qa_json, existing["id"]))
                summary["updated"] += 1
                continue

            per_module_seq[m_code] = per_module_seq.get(m_code, 0) + 1
            code = _code_from_name(it["function"]) or f"{m_code.upper()}-{per_module_seq[m_code]:03d}"
            base, n = code, 2
            while code in used_codes and used_codes[code] != it["nodeid"]:
                code = f"{base}-{n}"
                n += 1
            used_codes[code] = it["nodeid"]
            c.execute("""INSERT INTO test_cases (project_id, module_id, code, name, description, framework, suite_file,
                         target_tags, is_active, created_at, updated_at, pytest_nodeid, platform, qa_spec)
                         VALUES (?, ?, ?, ?, ?, 'appium', ?, ?, ?, ?, ?, ?, ?, ?)""",
                      (pid, module_id, code, title, desc, it["file"], tags, active, now, now, it["nodeid"], it["platform"], qa_json))
            summary["created"] += 1

        # Superseded staging rows: inactive, but filed under the feature module they belong to
        for it in superseded:
            m_code, m_name = _module_for(it)
            if m_code not in modules:
                c.execute("INSERT INTO test_modules (project_id, code, name, icon, description, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                          (pid, m_code, m_name, "📱", f"Auto-synced from {it['file']}", now))
                modules[m_code] = c.lastrowid
                summary["modules_created"] += 1
            c.execute("UPDATE test_cases SET module_id = ?, is_active = 0, updated_at = ? WHERE project_id = ? AND pytest_nodeid = ?",
                      (modules[m_code], now, pid, it["nodeid"]))

        # Deactivate Appium rows that are not runnable any more (incl. the legacy un-mapped catalog)
        for r in c.execute("SELECT id, pytest_nodeid FROM test_cases WHERE project_id = ? AND LOWER(framework) = 'appium' AND is_active = 1",
                           (pid,)).fetchall():
            if not r["pytest_nodeid"] or r["pytest_nodeid"] not in seen_nodeids:
                c.execute("UPDATE test_cases SET is_active = 0, updated_at = ? WHERE id = ?", (now, r["id"]))
                summary["deactivated"] += 1

        # Remove synced Appium modules left with no test cases at all (e.g. after a merge); never one a cron job uses
        for r in c.execute("""SELECT id FROM test_modules m WHERE m.project_id = ?
                              AND (m.code LIKE 'mob\\_%' ESCAPE '\\' OR m.code LIKE 'ios\\_%' ESCAPE '\\')
                              AND NOT EXISTS (SELECT 1 FROM test_cases tc WHERE tc.module_id = m.id)
                              AND NOT EXISTS (SELECT 1 FROM cron_jobs cj WHERE cj.module_id = m.id)""", (pid,)).fetchall():
            c.execute("DELETE FROM test_modules WHERE id = ?", (r["id"],))
            summary["modules_removed"] += 1
        conn.commit()
    finally:
        conn.close()

    db_manager.log_audit("APPIUM_CATALOG_SYNCED", user={"id": None, "name": actor, "email": actor},
                         entity_type="test_cases", project_name="Charge_IN (Mahindra)",
                         details=json.dumps({k: v for k, v in summary.items() if k != "sample"}))
    return summary
