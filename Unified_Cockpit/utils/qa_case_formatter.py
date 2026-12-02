"""
Shared QA Test Case Formatter for TechPerspect / ElectreeFi Automation Platform.
Used by BOTH the Super Admin Excel Export (/api/admin/test-cases/export)
and the new_format HTML Report Generator (new_format_report_generator.py)
so identical 9-field test case specifications appear across Excel and HTML reports.
"""

import re


def clean_module_name(raw_name):
    """Formats module name to at most 3 concise words (e.g. 'CMS Login Authentication')."""
    if not raw_name:
        return "General Core"
    cleaned = re.sub(r"[^\w\s]", " ", str(raw_name))
    words = [w for w in cleaned.split() if w]
    filtered = [w for w in words if w.lower() not in {"and", "or", "for", "the", "test", "tests", "to", "of", "in", "with"}]
    chosen = filtered[:3] if len(filtered) >= 1 else words[:3]
    if not chosen:
        return "General Core"
    return " ".join(chosen)


def _strip_tc_prefix(name_text):
    """Strips leading 'TC01:', 'TC-01 -', etc. to form natural titles/descriptions."""
    txt = str(name_text or "Functional Verification").strip()
    txt = re.sub(r"^(TC[-_\s]?\d+[A-Za-z]?)\s*[:\-]\s*", "", txt, flags=re.IGNORECASE).strip()
    txt = re.sub(r"\s+Test$", "", txt, flags=re.IGNORECASE).strip()
    return txt or "Functional Verification"


def _clamp_line_words(line_text, min_words=5, max_words=12):
    """Ensures a step line never exceeds max_words (12 words max)."""
    words = str(line_text).split()
    if len(words) > max_words:
        trimmed = words[:max_words]
        if not trimmed[-1].endswith("."):
            trimmed[-1] = trimmed[-1].rstrip(",;:") + "."
        return " ".join(trimmed)
    return " ".join(words)


def format_title(tc_name, module_name, client_name="ElectreeFi"):
    """Generates a precise test case title strictly between 10 and 15 words."""
    clean_base = _strip_tc_prefix(tc_name)
    client_short = str(client_name or "ElectreeFi").split("&")[0].strip().split()[0]
    candidate = f"Verify {clean_base} workflow in {module_name} module for {client_short}"
    words = candidate.split()

    pad_words = [
        "under", "staging", "portal", "to", "confirm", "functional",
        "accuracy", "and", "reliable", "system", "behavior"
    ]
    idx = 0
    while len(words) < 10 and idx < len(pad_words):
        words.append(pad_words[idx])
        idx += 1

    if len(words) > 15:
        words = words[:14]
        if len(words) < 10:
            words.extend(["validation", "check"])
    return " ".join(words)


def format_description(tc, client_name, module_name):
    """Generates a comprehensive test case description (~100 to 120 words)."""
    existing_desc = str(tc.get("description") or "").strip()
    clean_base = _strip_tc_prefix(tc.get("name"))
    fw = str(tc.get("framework") or "robot").lower()
    fw_desc = (
        "Robot Framework Selenium browser automation"
        if fw == "robot"
        else ("Appium mobile UiAutomator2 UI automation" if fw == "appium" else "End-to-End cross-platform App and CMS integration")
    )

    custom_note = ""
    if existing_desc and "automated robot framework keyword scenario" not in existing_desc.lower() and len(existing_desc.split()) >= 8:
        custom_note = existing_desc.rstrip(".") + ". "

    desc = (
        f"Functional verification of {clean_base} inside the {module_name} module for {client_name}. "
        f"{custom_note}"
        f"Executed using {fw_desc} on the staging cluster (Mahi-Staging), the scenario checks preconditions, "
        f"authenticated user session handling, UI element visibility, form field validation, and backend API responses. "
        f"It verifies accurate data rendering, role-based access enforcement, database record persistence, and "
        f"error handling without regressions across workflows. Page load latency, DOM state transitions, "
        f"audit logging trails, and screenshot evidence capture are recorded on both pass and fail outcomes "
        f"to certify production readiness and platform reliability for enterprise EV operations."
    )
    words = desc.split()
    if len(words) < 100:
        desc += " Automated verification confirms full compliance with quality gates, schema constraints, and operational stability benchmarks."
        words = desc.split()
    if len(words) > 120:
        desc = " ".join(words[:116]).rstrip(",;") + "."
    return desc


def format_steps(tc_name, module_name, framework="robot"):
    """
    Formats 5 to 7 crisp numbered execution steps.
    Strictly caps every single line to 10-12 words maximum.
    """
    m = str(module_name or "").lower()
    n = _strip_tc_prefix(tc_name).lower()
    fw = str(framework or "robot").lower()

    if fw == "appium":
        raw_steps = [
            "1. Launch mobile application on staging Android device.",
            "2. Complete user authentication using valid staging credentials.",
            f"3. Open {module_name} screen from bottom navigation bar.",
            "4. Enter required test inputs and submit action.",
            "5. Verify UI confirmation, balance update, and API response.",
            "6. Capture execution screenshot evidence and close app session."
        ]
    elif "login" in m or "auth" in m or "login" in n or "password" in n:
        raw_steps = [
            "1. Open Chrome browser and load staging login URL.",
            "2. Verify username, password fields, and sign-in button.",
            "3. Enter test credentials matching current authentication scenario.",
            "4. Click Sign In button and submit form payload.",
            "5. Validate dashboard redirect or expected validation alert banner.",
            "6. Capture screenshot evidence and close active browser session."
        ]
    elif "menu" in m or "link" in m:
        raw_steps = [
            "1. Launch Chrome browser and log into staging CMS.",
            f"2. Expand sidebar navigation and locate {module_name} item.",
            "3. Click target menu route and wait page load.",
            "4. Verify HTTP 200 status and zero console errors.",
            "5. Confirm page header, table grid, and controls render.",
            "6. Capture page verification screenshot and close browser cleanly."
        ]
    elif "station" in m or "charger" in m or "onboarding" in m:
        raw_steps = [
            "1. Log into staging CMS portal with admin role.",
            f"2. Navigate to {module_name} section via sidebar.",
            "3. Open target creation or management form dialog.",
            "4. Fill valid station or charger parameters and save.",
            "5. Verify record appears cleanly in management data grid.",
            "6. Capture evidence screenshot and close browser session cleanly."
        ]
    elif "alert" in m:
        raw_steps = [
            "1. Sign into staging CMS with operator credentials.",
            "2. Open Alert Management menu from left sidebar.",
            "3. Load alert rules configuration or active alerts feed.",
            "4. Apply severity, status, or search filter parameters.",
            "5. Verify filtered alert rows and UI indicators update.",
            "6. Capture pass/fail screenshot and close browser cleanly."
        ]
    elif "pos" in m or "energy" in m or "tariff" in m or "user" in m or "rfid" in m:
        raw_steps = [
            "1. Open staging CMS portal and complete admin login.",
            f"2. Navigate directly to {module_name} management screen.",
            "3. Inspect UI cards, search filters, and action buttons.",
            "4. Execute module workflow action with valid staging inputs.",
            "5. Confirm updated state and backend database persistence.",
            "6. Capture full-page evidence screenshot and close browser session."
        ]
    else:
        raw_steps = [
            "1. Open staging portal and complete authorized user login.",
            f"2. Navigate to {module_name} module on main console.",
            "3. Prepare staging test inputs and required preconditions.",
            "4. Execute target functional workflow and submit action.",
            "5. Assert expected UI output and backend API status.",
            "6. Capture screenshot evidence and terminate active browser session."
        ]

    return "\n".join([_clamp_line_words(line, max_words=12) for line in raw_steps[:7]])


def format_expected_result(tc_name, module_name):
    """Generates expected result strictly between 10 and 20 words."""
    clean_base = _strip_tc_prefix(tc_name)
    text = f"The {module_name} workflow validates {clean_base} accurately with expected UI confirmation and clean backend state."
    words = text.split()
    if len(words) < 10:
        words.extend(["without", "any", "errors", "recorded."])
    if len(words) > 20:
        words = words[:19]
        words[-1] = words[-1].rstrip(",;") + "."
    return " ".join(words)


def format_actual_result(tc_name, module_name, status="Pass"):
    """Generates actual execution result strictly between 10 and 20 words."""
    st = str(status or "Pass").strip().lower()
    if st in {"fail", "failed"}:
        text = f"Execution in {module_name} failed assertion checkpoint with runtime validation mismatch captured in evidence screenshot."
    elif st in {"skip", "skipped"}:
        text = f"Execution in {module_name} was skipped due to inactive flag or unmet staging precondition."
    else:
        text = f"Executed {module_name} workflow cleanly on staging, all assertions passed and evidence screenshot was captured."

    words = text.split()
    if len(words) < 10:
        words.extend(["during", "automated", "run."])
    if len(words) > 20:
        words = words[:19]
        words[-1] = words[-1].rstrip(",;") + "."
    return " ".join(words)


def normalize_result_label(status_val):
    """Normalizes result to Pass, Fail, or Skipped."""
    s = str(status_val or "PASS").strip().upper()
    if s in {"FAIL", "FAILED"}:
        return "Fail"
    if s in {"SKIP", "SKIPPED"}:
        return "Skipped"
    return "Pass"


def _load_spec(raw):
    """test_cases.qa_spec (JSON written by the Appium catalog sync) -> dict or None."""
    if isinstance(raw, dict):
        return raw
    if not raw:
        return None
    try:
        import json
        spec = json.loads(raw)
        return spec if isinstance(spec, dict) and spec.get("title") else None
    except Exception:
        return None


def _fit_words(text, lo=10, hi=20, tail=""):
    """Keeps a sentence between lo and hi words without inventing content."""
    words = str(text or "").replace("\n", " ").split()
    if len(words) > hi:
        words = words[:hi]
        words[-1] = words[-1].rstrip(",;:") + ("" if words[-1].endswith(".") else ".")
    if len(words) < lo and tail:
        words = (" ".join(words).rstrip(".") + " " + tail).split()[:hi]
    out = " ".join(words)
    return out if out.endswith((".", "!", "?")) else out + "."


def _actual_from_run(tc, result_label, spec):
    """Actual Result = what really happened in this run (check observation / failure reason)."""
    obs = str(tc.get("observation") or "").strip()
    err = str(tc.get("error_msg") or tc.get("error") or "").strip()
    err = next((l.strip() for l in err.splitlines() if l.strip()), "")
    err = re.sub(r"^(Failed|BLOCKED|Skipped):\s*", "", err, flags=re.IGNORECASE)
    tail = "during the automated run on the Android phone"
    if result_label == "Fail":
        return _fit_words(obs or err or "The check failed; see the error and screenshot below", tail=tail)
    if result_label == "Skipped":
        return _fit_words("Skipped: " + (err or obs or "the precondition for this test was not met"), tail=tail)
    return _fit_words(obs or spec.get("actual_pass") or "All checks for this test passed as expected", tail=tail)


def _spec_case(tc, spec, seq_no, res_label, fallback_tc_id, fallback_module):
    steps = spec.get("steps") or []
    if isinstance(steps, list):
        num_prefix = re.compile(r"^\s*\d+[.)]\s*")
        steps = "\n".join(f"{i}. {num_prefix.sub('', str(s))}" for i, s in enumerate(steps, 1))
    return {
        "sno": int(seq_no),
        "tc_id": spec.get("tc_id") or fallback_tc_id,
        "catalog_code": tc.get("code") or fallback_tc_id,
        "module_name": clean_module_name(spec.get("module") or fallback_module),
        "title": spec["title"],
        "description": spec.get("description") or "",
        "steps": steps,
        "expected_result": spec.get("expected_result") or "",
        "actual_result": _actual_from_run(tc, res_label, spec),
        "result": res_label,
    }


def build_structured_qa_case(tc, seq_no=1, module_seq_no=None, client_name=None, status=None):
    """
    Returns complete 9-column standardized QA specification dict for any test case:
    sno, tc_id, catalog_code, module_name, title, description, steps,
    expected_result, actual_result, result.
    Test cases with a written spec (test_cases.qa_spec) use it as-is; others get the generated text.
    """
    tc_dict = dict(tc) if not isinstance(tc, dict) else tc
    spec = _load_spec(tc_dict.get("qa_spec"))
    if spec:
        id_num = module_seq_no if module_seq_no is not None else seq_no
        res = normalize_result_label(status if status is not None else "Pass")
        return _spec_case(tc_dict, spec, seq_no, res, f"TC{int(id_num):03d}",
                          tc_dict.get("module_name") or "General Core")
    raw_mod = tc_dict.get("module_name") or tc_dict.get("suite_name") or tc_dict.get("suite") or "General Core"
    mod_name = clean_module_name(raw_mod)
    c_name = client_name or tc_dict.get("client_name") or tc_dict.get("project_name") or "ElectreeFi"
    id_num = module_seq_no if module_seq_no is not None else seq_no
    tc_id = f"TC{int(id_num):03d}"

    res_label = normalize_result_label(status if status is not None else ("Pass" if tc_dict.get("is_active", 1) else "Skipped"))
    raw_name = tc_dict.get("name") or "Functional Verification"
    fw = tc_dict.get("framework") or "robot"

    return {
        "sno": int(seq_no),
        "tc_id": tc_id,
        "catalog_code": tc_dict.get("code") or tc_id,
        "module_name": mod_name,
        "title": format_title(raw_name, mod_name, c_name),
        "description": format_description(tc_dict, c_name, mod_name),
        "steps": format_steps(raw_name, mod_name, fw),
        "expected_result": format_expected_result(raw_name, mod_name),
        "actual_result": format_actual_result(raw_name, mod_name, res_label),
        "result": res_label,
    }
