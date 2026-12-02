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


def _module_for(item):
    platform = item["platform"]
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

    summary = {"collected": len(items), "created": 0, "updated": 0, "deactivated": 0, "modules_created": 0,
               "by_platform": {}, "dry_run": dry_run}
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
            seen_nodeids.add(it["nodeid"])

            existing = by_nodeid.get(it["nodeid"])
            if existing:
                c.execute("""UPDATE test_cases SET module_id = ?, name = ?, description = ?, framework = 'appium',
                             platform = ?, suite_file = ?, target_tags = ?, is_active = 1, updated_at = ?, qa_spec = ? WHERE id = ?""",
                          (module_id, title, desc, it["platform"], it["file"], tags, now, qa_json, existing["id"]))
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
                         VALUES (?, ?, ?, ?, ?, 'appium', ?, ?, 1, ?, ?, ?, ?, ?)""",
                      (pid, module_id, code, title, desc, it["file"], tags, now, now, it["nodeid"], it["platform"], qa_json))
            summary["created"] += 1

        # Deactivate Appium rows that are not runnable any more (incl. the legacy un-mapped catalog)
        for r in c.execute("SELECT id, pytest_nodeid FROM test_cases WHERE project_id = ? AND LOWER(framework) = 'appium' AND is_active = 1",
                           (pid,)).fetchall():
            if not r["pytest_nodeid"] or r["pytest_nodeid"] not in seen_nodeids:
                c.execute("UPDATE test_cases SET is_active = 0, updated_at = ? WHERE id = ?", (now, r["id"]))
                summary["deactivated"] += 1
        conn.commit()
    finally:
        conn.close()

    db_manager.log_audit("APPIUM_CATALOG_SYNCED", user={"id": None, "name": actor, "email": actor},
                         entity_type="test_cases", project_name="Charge_IN (Mahindra)",
                         details=json.dumps({k: v for k, v in summary.items() if k != "sample"}))
    return summary
