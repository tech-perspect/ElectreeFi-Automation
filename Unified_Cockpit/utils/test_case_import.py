"""
Test Case Import (Excel)
========================
Lets an admin bring written test cases into the catalog from an Excel workbook:

    1. pick the client (project) and what the cases are for: CMS (web), App (Android / iOS) or E2E
    2. upload an .xlsx (one row per test case)
    3. every row is checked: Title, Steps and Expected Result are required
    4. rows that already exist for that client (same title, or same title as an existing case's spec)
       are skipped as duplicates, also duplicates inside the file itself
    5. new rows are converted to the catalog format: module (matched or created), unique code,
       9-column QA spec (test_cases.qa_spec) used by the Excel export and the HTML reports

Imported rows are stored with automation_status = 'manual' (written, not automated yet): they are
counted in the catalog and in "not automated" on Projects / Overview, and the Orchestrator and cron
never try to run them. All counts in the Cockpit are computed from the DB, so they update at once.

Endpoints (admin):
    GET  /api/admin/test-cases/import/sample?project_id=&test_type=cms|app|e2e  -> sample .xlsx (3 sheets)
    POST /api/admin/test-cases/import   multipart: project_id, test_type, file (.xlsx), dry_run=0|1
"""
import io
import json
import re
from datetime import datetime

from flask import Blueprint, request, jsonify, Response

try:
    import db_manager
    import auth_service
except Exception:  # pragma: no cover
    from utils import db_manager, auth_service

test_case_import_bp = Blueprint("test_case_import_bp", __name__)

# test type -> (framework stored in test_cases, catalog label, sheet name, code part)
TYPES = {
    "cms": ("robot", "CMS (Web)", "CMS", "CMS"),
    "app": ("appium", "App (Android / iOS)", "App", "APP"),
    "e2e": ("e2e", "E2E (CMS + App)", "E2E", "E2E"),
}
MAX_BYTES = 5 * 1024 * 1024
MAX_ROWS = 2000

# Accepted column headers (case / spacing / punctuation ignored) -> field
HEADER_ALIASES = {
    "tc_id": ["test case id", "testcase id", "tc id", "tcid", "id", "test id", "case id", "test case no", "tc no"],
    "module": ["module", "module name", "feature", "section", "screen", "page"],
    "title": ["title", "test case title", "test case name", "test case", "test scenario", "scenario", "summary",
              "test title", "name", "test name"],
    "description": ["description", "test description", "objective", "purpose"],
    "preconditions": ["precondition", "preconditions", "pre condition", "pre conditions", "pre-requisite",
                      "prerequisite", "prerequisites"],
    "steps": ["steps", "test steps", "steps to execute", "steps to reproduce", "procedure", "test procedure"],
    "expected": ["expected result", "expected results", "expected", "expected outcome", "expected behaviour",
                 "expected behavior"],
    "priority": ["priority", "severity", "importance"],
    "platform": ["platform", "device", "os"],
    "tags": ["tags", "tag", "labels", "type", "test type", "category"],
}
REQUIRED = ("title", "steps", "expected")
FIELD_LABEL = {"title": "Title", "steps": "Steps", "expected": "Expected Result"}

SAMPLE_HEADERS = ["Test Case ID", "Module Name", "Title", "Description", "Pre-conditions", "Steps",
                  "Expected Result", "Priority", "Platform", "Tags"]


def _now():
    return datetime.now().isoformat(timespec="seconds")


def _norm(s):
    return re.sub(r"[^a-z0-9]+", "", str(s or "").lower())


def _norm_title(s):
    """Title key for duplicate checks: case, punctuation and a leading 'Verify (that)' are ignored."""
    t = str(s or "").lower().strip()
    t = re.sub(r"^(to\s+)?(verify|validate|check|ensure|test)(\s+that|\s+whether|\s+if)?\s+", "", t)
    return _norm(t)


def _cell(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).replace("\r\n", "\n").replace("\r", "\n").strip()


def _split_steps(text):
    """'1. Open  2. Click' or one step per line -> list of step texts (numbers removed)."""
    text = _cell(text)
    if not text:
        return []
    lines = [l.strip(" -•*\t") for l in text.split("\n") if l.strip(" -•*\t")]
    if len(lines) == 1:   # numbered steps written on one line
        parts = re.split(r"(?:^|\s)(?:step\s*)?\d+\s*[.):-]\s+", lines[0], flags=re.IGNORECASE)
        parts = [p.strip() for p in parts if p.strip()]
        if len(parts) > 1:
            return parts
    num = re.compile(r"^(?:step\s*)?\d+\s*[.):-]\s*", re.IGNORECASE)
    return [num.sub("", l).strip() for l in lines if num.sub("", l).strip()]


def _project(project_id):
    conn = db_manager.get_db_connection()
    try:
        row = conn.execute("SELECT id, key, name, client_name FROM projects WHERE id = ?", (project_id,)).fetchone()
    finally:
        conn.close()
    return dict(row) if row else None


# ------------------------------------------------------------------------------
# Reading the workbook
# ------------------------------------------------------------------------------
def _map_headers(row):
    """{field: column index} for a header row, or {} when it does not look like one."""
    alias = {_norm(a): f for f, names in HEADER_ALIASES.items() for a in names}
    found = {}
    for idx, v in enumerate(row):
        f = alias.get(_norm(_cell(v)))
        if f and f not in found:
            found[f] = idx
    return found if "title" in found and ("steps" in found or "expected" in found) else {}


def _pick_sheet(wb, test_type):
    """The sheet named for the chosen type (CMS / App / E2E) if there is one, else the first sheet
    that has a usable header row."""
    want = TYPES[test_type][2].lower()
    names = wb.sheetnames
    ordered = [n for n in names if _norm(n) == _norm(want)] + \
              [n for n in names if want in n.lower() and _norm(n) != _norm(want)] + names
    for name in ordered:
        ws = wb[name]
        for r_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=15, values_only=True), start=1):
            cols = _map_headers(row)
            if cols:
                return ws, r_idx, cols
    return None, None, None


def read_rows(file_bytes, test_type):
    """Returns (sheet_name, rows, problems). rows: dicts with the HEADER_ALIASES fields + 'row'."""
    import openpyxl
    try:
        wb = openpyxl.load_workbook(io.BytesIO(file_bytes), read_only=True, data_only=True)
    except Exception:
        return None, [], ["The file could not be read as an Excel workbook (.xlsx). Save it as .xlsx and try again."]
    ws, header_row, cols = _pick_sheet(wb, test_type)
    if not ws:
        return None, [], ["No header row found. The sheet needs at least the columns Title, Steps and Expected Result "
                          "(download the sample to see the format)."]
    rows = []
    for r_idx, row in enumerate(ws.iter_rows(min_row=header_row + 1, values_only=True), start=header_row + 1):
        rec = {f: _cell(row[i]) if i < len(row) else "" for f, i in cols.items()}
        if not any(rec.values()):
            continue
        rec["row"] = r_idx
        rows.append(rec)
        if len(rows) > MAX_ROWS:
            return ws.title, [], [f"The sheet has more than {MAX_ROWS} test cases. Split it into smaller files."]
    return ws.title, rows, []


# ------------------------------------------------------------------------------
# Checking and converting
# ------------------------------------------------------------------------------
def _existing_titles(conn, project_id, framework):
    keys = {}
    for r in conn.execute("SELECT code, name, qa_spec FROM test_cases WHERE project_id = ? "
                          "AND LOWER(COALESCE(framework, 'robot')) = ? AND is_active = 1", (project_id, framework)):
        keys.setdefault(_norm_title(r["name"]), r["code"])
        try:
            spec = json.loads(r["qa_spec"] or "{}")
            if spec.get("title"):
                keys.setdefault(_norm_title(spec["title"]), r["code"])
        except Exception:
            pass
    return keys


def _module_for(conn, project, framework, type_label, name, cache, created):
    """Existing module of this client with the same name (that holds tests of the same type, or none),
    else a new one. Returns module id."""
    name = re.sub(r"\s+", " ", name or "").strip()[:80] or "General"
    key = _norm(name)
    if key in cache:
        return cache[key]
    for m in conn.execute("SELECT id, name FROM test_modules WHERE project_id = ?", (project["id"],)).fetchall():
        if _norm(m["name"]) == key or _norm(m["name"]) == _norm(f"{name} ({type_label})"):
            fws = {r[0] for r in conn.execute("SELECT DISTINCT LOWER(COALESCE(framework, 'robot')) FROM test_cases "
                                               "WHERE module_id = ? AND is_active = 1", (m["id"],))}
            if not fws or fws == {framework}:
                cache[key] = m["id"]
                return m["id"]
    taken = {_norm(r["name"]) for r in conn.execute("SELECT name FROM test_modules WHERE project_id = ?", (project["id"],))}
    disp = name if key not in taken else f"{name} ({type_label})"
    # app modules keep the mob_ prefix: the Orchestrator files modules under Android by that prefix
    prefix = {"appium": "mob_imp", "robot": "imp_cms", "e2e": "imp_e2e"}.get(framework, "imp")
    base = f"{prefix}_{re.sub(r'[^a-z0-9]+', '_', name.lower()).strip('_')[:40] or 'general'}"
    code, n = base, 2
    while conn.execute("SELECT 1 FROM test_modules WHERE project_id = ? AND code = ?", (project["id"], code)).fetchone():
        code, n = f"{base}_{n}", n + 1
    cur = conn.execute("INSERT INTO test_modules (project_id, code, name, icon, description, created_at) "
                       "VALUES (?, ?, ?, ?, ?, ?)",
                       (project["id"], code, disp, "📥", f"Imported from Excel ({type_label})", _now()))
    cache[key] = cur.lastrowid
    created.append(disp)
    return cur.lastrowid


def _unique_code(conn, project, wanted, code_part, module_name, used):
    def free(c):
        return c.lower() not in used and not conn.execute(
            "SELECT 1 FROM test_cases WHERE project_id = ? AND LOWER(code) = LOWER(?)", (project["id"], c)).fetchone()
    wanted = re.sub(r"[^A-Za-z0-9_.\-]", "_", wanted or "").strip("_")[:40]
    if wanted and free(wanted):
        used.add(wanted.lower())
        return wanted
    mod = re.sub(r"[^A-Z0-9]+", "_", (module_name or "GEN").upper()).strip("_")[:12] or "GEN"
    prefix = f"{re.sub(r'[^A-Z0-9]+', '', project['key'].upper())}_{code_part}_{mod}"
    n = 1
    while not free(f"{prefix}_{n:03d}"):
        n += 1
    code = f"{prefix}_{n:03d}"
    used.add(code.lower())
    return code


def _tags(rec, test_type):
    out = []
    pr = rec.get("priority", "").strip()
    if pr:
        p = pr.upper().replace(" ", "")
        out.append({"HIGH": "P1", "MEDIUM": "P2", "LOW": "P3", "BLOCKER": "P0"}.get(p, pr if len(pr) <= 12 else ""))
        if p in ("P0", "CRITICAL", "BLOCKER"):
            out.append("Critical")
    for t in re.split(r"[,;]", rec.get("tags", "")):
        t = t.strip()
        if t and len(t) <= 30:
            out.append(t)
    out.append("Imported")
    seen, tags = set(), []
    for t in out:
        if t and t.lower() not in seen:
            seen.add(t.lower())
            tags.append(t)
    return ", ".join(tags)


def _app_platform(rec):
    p = rec.get("platform", "").lower()
    if "ios" in p or "iphone" in p:
        return "ios"
    return "android"


def import_rows(project, test_type, rows, user, dry_run=False):
    framework, _label, type_label, code_part = TYPES[test_type]   # short label (CMS / App / E2E) for module names
    result = {"added": [], "duplicates": [], "invalid": [], "modules_created": []}
    conn = db_manager.get_db_connection()
    try:
        existing = _existing_titles(conn, project["id"], framework)
        seen_in_file = {}
        mod_cache, used_codes = {}, set()
        for rec in rows:
            missing = [FIELD_LABEL[f] for f in REQUIRED if not rec.get(f)]
            steps = _split_steps(rec.get("steps"))
            if not missing and not steps:
                missing.append("Steps")
            if missing:
                result["invalid"].append({"row": rec["row"], "title": rec.get("title", "")[:120],
                                          "reason": f"Missing {', '.join(missing)}"})
                continue
            key = _norm_title(rec["title"])
            if key in existing:
                result["duplicates"].append({"row": rec["row"], "title": rec["title"][:120],
                                             "reason": f"Already in the catalog as {existing[key]}"})
                continue
            if key in seen_in_file:
                result["duplicates"].append({"row": rec["row"], "title": rec["title"][:120],
                                             "reason": f"Same title as row {seen_in_file[key]} of this file"})
                continue
            seen_in_file[key] = rec["row"]
            title = re.sub(r"\s+", " ", rec["title"]).strip()[:250]
            module_name = rec.get("module") or "General"
            if dry_run:
                result["added"].append({"row": rec["row"], "title": title, "module": module_name})
                continue
            module_id = _module_for(conn, project, framework, type_label, module_name, mod_cache,
                                    result["modules_created"])
            code = _unique_code(conn, project, rec.get("tc_id"), code_part, module_name, used_codes)
            desc = rec.get("description") or title
            if rec.get("preconditions"):
                desc = f"{desc}\nPre-conditions: {rec['preconditions']}"
            spec = {"tc_id": rec.get("tc_id") or code, "title": title, "module": module_name,
                    "description": desc, "steps": steps, "expected_result": rec["expected"],
                    "preconditions": rec.get("preconditions", ""), "source": "excel_import"}
            platform = {"cms": "web", "app": _app_platform(rec), "e2e": "e2e"}[test_type]
            now = _now()
            conn.execute("""INSERT INTO test_cases (project_id, module_id, code, name, description, framework, suite_file,
                                target_tags, is_active, created_at, updated_at, platform, qa_spec, automation_status)
                            VALUES (?, ?, ?, ?, ?, ?, '', ?, 1, ?, ?, ?, ?, 'manual')""",
                         (project["id"], module_id, code, title, desc, framework, _tags(rec, test_type),
                          now, now, platform, json.dumps(spec)))
            existing[key] = code
            result["added"].append({"row": rec["row"], "code": code, "title": title, "module": module_name})
        if not dry_run:
            conn.commit()
    finally:
        conn.close()
    return result


# ------------------------------------------------------------------------------
# Sample workbook
# ------------------------------------------------------------------------------
def _sample_rows(client, key):
    k = re.sub(r"[^A-Z0-9]+", "", key.upper())
    cms = [
        ("CMS Login", "Login with valid credentials", "Check that a CMS user can sign in with a valid User ID and password.",
         "User account exists and is active.", "1. Open the CMS login page\n2. Enter a valid User ID\n3. Enter the correct password\n4. Click Login",
         "The dashboard opens and the user's name is shown in the header.", "P1", "Web", "Smoke"),
        ("CMS Login", "Login fails with a wrong password", "Check that a wrong password is rejected with a clear message.",
         "User account exists.", "1. Open the CMS login page\n2. Enter a valid User ID\n3. Enter a wrong password\n4. Click Login",
         "Login is refused and 'Invalid User ID or password' is shown; the user stays on the login page.", "P1", "Web", "Negative"),
        ("CMS Login", "Login fields are mandatory", "Check the validation when the form is submitted empty.",
         "None.", "1. Open the CMS login page\n2. Leave User ID and password empty\n3. Click Login",
         "A required-field message appears under both fields and no request is sent.", "P2", "Web", "Validation"),
        ("Charging Station", "Create a charging station with all mandatory fields", "Check that a new station can be created.",
         f"Logged in as a {client} CMS admin.", "1. Open Charging Station > Add\n2. Fill Station Name, CPO, City and Address\n3. Click Save",
         "A success message appears and the station is listed in the grid with status Active.", "P1", "Web", "Critical"),
        ("Charging Station", "Duplicate station name is not allowed", "Check that two stations cannot share the same name.",
         "A station named 'Auto Test Station' exists.", "1. Open Charging Station > Add\n2. Enter the existing name 'Auto Test Station'\n3. Fill the other fields\n4. Click Save",
         "The station is not saved and 'Station name already exists' is shown.", "P2", "Web", "Negative"),
        ("Push Notification", "Create notification form shows mandatory errors", "Check validation on an empty push notification form.",
         "Logged in with notification rights.", "1. Open Push Notification > Create\n2. Leave all fields empty\n3. Click Submit",
         "'<field> is Mandatory.' appears under every required field and nothing is sent.", "P2", "Web", "Validation"),
        ("Support Ticket", "Search a customer by mobile number", "Check that support staff can find a customer.",
         "A customer with a known mobile number exists.", "1. Open Support Ticket\n2. Enter the customer's mobile number\n3. Click Search",
         "The customer's name, mobile number and past tickets are shown.", "P2", "Web", ""),
        ("Support Ticket", "Change ticket status to Resolved", "Check that an open ticket can be resolved from the CMS.",
         "An open test ticket exists.", "1. Open the ticket\n2. Change Status to Resolved\n3. Add a remark\n4. Click Update",
         "The status shows Resolved, the remark is saved and the resolved time is recorded.", "P1", "Web", ""),
    ]
    app = [
        ("Login", "Login with registered mobile number and PIN", "Check app login for a registered user.",
         "App installed; user registered.", "1. Open the app\n2. Enter the registered mobile number\n3. Enter the 4-digit PIN\n4. Tap Login",
         "The Home screen with the map opens.", "P1", "Android", "Smoke"),
        ("Login", "Wrong PIN is rejected", "Check the message for an incorrect PIN.",
         "User registered.", "1. Open the app\n2. Enter the registered mobile number\n3. Enter a wrong PIN\n4. Tap Login",
         "'Incorrect PIN' is shown and the user stays on the login screen.", "P1", "Android", "Negative"),
        ("Sign Up", "Sign up needs a 10-digit mobile number", "Check mobile number validation on sign up.",
         "App installed.", "1. Open Sign Up\n2. Enter a 9-digit number\n3. Tap Continue",
         "'Enter a valid 10-digit mobile number' is shown and OTP is not sent.", "P2", "Both", "Validation"),
        ("Manage Vehicles", "Add a vehicle", "Check that a user can add a vehicle.",
         "Logged in; fewer than the maximum vehicles added.", "1. Open Menu > Manage Vehicles\n2. Tap Add Vehicle\n3. Select make and model, enter the number\n4. Tap Save",
         "The vehicle appears in the list with the entered number.", "P2", "Android", ""),
        ("Home / Map", "Available filter shows only free chargers", "Check the Available toggle on the map.",
         "Logged in; stations with free and busy chargers exist.", "1. Open Home\n2. Turn the Available toggle ON",
         "Only stations with at least one free charger are shown on the map.", "P2", "Both", ""),
        ("Support", "Raise a support ticket from the app", "Check ticket creation from the app.",
         "Logged in.", "1. Open Menu > Support\n2. Select a category and sub-category\n3. Enter a description\n4. Tap Submit",
         "A ticket number is shown and the ticket appears under My Tickets with status Open.", "P1", "iOS", ""),
    ]
    e2e = [
        ("Support Ticket E2E", "Ticket raised in the app appears in the CMS", "Check the ticket flows from app to CMS.",
         "Same customer account in app and CMS.", "1. Raise a ticket in the app\n2. Note the ticket number\n3. In the CMS open Support Ticket and search the number",
         "The CMS shows the ticket with the same category, description and status Open.", "P1", "", "Critical"),
        ("Support Ticket E2E", "Status changed in the CMS is shown in the app", "Check the CMS status update reaches the app.",
         "An open ticket raised from the app.", "1. In the CMS change the ticket status to In Progress\n2. In the app open My Tickets",
         "The app shows the ticket status In Progress.", "P1", "", ""),
        ("Charging Station E2E", "Station created in the CMS is visible on the app map", "Check that a new station shows in the app.",
         "A station is created and published in the CMS.", "1. Create and publish a station in the CMS\n2. In the app search the station name",
         "The station appears on the map with the correct address and chargers.", "P2", "", ""),
        ("Push Notification E2E", "Notification sent from the CMS reaches the app", "Check push delivery to a test account.",
         "Test CPO and test user only (never real customers).", "1. In the CMS create a notification for the test CPO\n2. Submit\n3. Check the test phone",
         "The notification with the same title and text arrives on the test phone.", "P2", "", ""),
        ("User Management E2E", "User blocked in the CMS cannot log in to the app", "Check that blocking takes effect in the app.",
         "A dedicated test user.", "1. Block the test user in the CMS\n2. Try to log in to the app with that user",
         "The app refuses the login and shows that the account is blocked.", "P2", "", "Negative"),
    ]
    out = {}
    for name, rows, part in (("CMS", cms, "CMS"), ("App", app, "APP"), ("E2E", e2e, "E2E")):
        out[name] = [[f"{k}_{part}_{i:03d}", *r] for i, r in enumerate(rows, 1)]
    return out


def build_sample(project, first_type):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    sheets = _sample_rows(project.get("client_name") or project["name"], project["key"])
    order = [TYPES[first_type][2]] + [n for n in ("CMS", "App", "E2E") if n != TYPES[first_type][2]]
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    head_fill = PatternFill(start_color="1E1B4B", end_color="1E1B4B", fill_type="solid")
    req_fill = PatternFill(start_color="7C2D12", end_color="7C2D12", fill_type="solid")
    thin = Side(style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    widths = [18, 22, 44, 44, 32, 60, 52, 10, 11, 16]
    for name in order:
        ws = wb.create_sheet(name)
        ws.append(SAMPLE_HEADERS)
        for i, h in enumerate(SAMPLE_HEADERS, 1):
            c = ws.cell(row=1, column=i)
            c.font = Font(name="Arial", bold=True, color="FFFFFF", size=10)
            c.fill = req_fill if h in ("Title", "Steps", "Expected Result") else head_fill
            c.alignment = Alignment(vertical="center", wrap_text=True)
            c.border = border
            ws.column_dimensions[c.column_letter].width = widths[i - 1]
        for row in sheets[name]:
            ws.append(row)
            for i in range(1, len(SAMPLE_HEADERS) + 1):
                c = ws.cell(row=ws.max_row, column=i)
                c.font = Font(name="Arial", size=10)
                c.alignment = Alignment(vertical="top", wrap_text=True)
                c.border = border
        ws.freeze_panes = "A2"
        ws.row_dimensions[1].height = 24
    wb.active = 0
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


# ------------------------------------------------------------------------------
# API
# ------------------------------------------------------------------------------
def _args(src):
    try:
        project_id = int(src.get("project_id", ""))
    except (TypeError, ValueError):
        return None, None, "Select a client."
    test_type = str(src.get("test_type", "")).lower()
    if test_type not in TYPES:
        return None, None, "Select what the test cases are for: CMS, App or E2E."
    project = _project(project_id)
    if not project:
        return None, None, "Client not found."
    return project, test_type, None


@test_case_import_bp.route("/api/admin/test-cases/import/sample", methods=["GET"])
@auth_service.super_admin_required
def api_import_sample():
    project, test_type, err = _args(request.args)
    if err:
        return jsonify({"success": False, "error": err}), 400
    data = build_sample(project, test_type)
    slug = re.sub(r"[^\w]+", "_", project["name"]).strip("_")
    fname = f"Sample_Test_Cases_{slug}_{TYPES[test_type][2]}.xlsx"
    return Response(data, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": f'attachment; filename="{fname}"', "Cache-Control": "no-store"})


@test_case_import_bp.route("/api/admin/test-cases/import", methods=["POST"])
@auth_service.super_admin_required
def api_import_test_cases():
    project, test_type, err = _args(request.form)
    if err:
        return jsonify({"success": False, "error": err}), 400
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"success": False, "error": "Choose an Excel file (.xlsx) to import."}), 400
    if not f.filename.lower().endswith((".xlsx", ".xlsm")):
        return jsonify({"success": False, "error": "Only Excel .xlsx files are accepted. Save the file as .xlsx and try again."}), 400
    data = f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        return jsonify({"success": False, "error": "The file is larger than 5 MB."}), 400
    sheet, rows, problems = read_rows(data, test_type)
    if problems:
        return jsonify({"success": False, "error": problems[0]}), 400
    if not rows:
        return jsonify({"success": False, "error": f"Sheet '{sheet}' has no test case rows under the header."}), 400
    dry_run = str(request.form.get("dry_run", "")).lower() in ("1", "true", "yes")
    user = auth_service.get_current_user()
    result = import_rows(project, test_type, rows, user, dry_run=dry_run)
    if not dry_run:
        db_manager.log_audit("TEST_CASES_IMPORTED", user=user, project_name=project["name"], entity_type="TestCase",
                             details=f"Excel '{f.filename[:80]}' sheet '{sheet}' ({TYPES[test_type][1]}): "
                                     f"{len(result['added'])} added, {len(result['duplicates'])} duplicates, "
                                     f"{len(result['invalid'])} invalid", ip_address=request.remote_addr)
    return jsonify({"success": True, "dry_run": dry_run, "sheet": sheet, "rows": len(rows),
                    "client": project["name"], "type_label": TYPES[test_type][1], **result})
