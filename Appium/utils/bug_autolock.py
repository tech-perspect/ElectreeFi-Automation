"""
Auto-lock failed app tests as LOCAL bugs in the shared team store (D:\\ElectreeFi\\Bugs),
ready to log to SharePoint from the runner UI (or to discard if not genuine).

Called by the App Runner after a run: every FAILED test becomes a local 'draft' bug
(status 'draft' = ready to log). Re-running the same failing test updates the existing
open bug instead of piling up duplicates; a bug already logged or discarded is left alone.

The bug.json shape matches what Log-Bug.ps1 expects (same fields a hand-drafted app bug uses).
"""
import hashlib
import json
import os
import re
import shutil
import sys
import threading
from datetime import datetime
from pathlib import Path

BUGS_DIR = Path(os.environ.get("ELECTREEFI_BUGS_DIR", r"D:\ElectreeFi\Bugs"))
_AUTOMATION_BUG_LOGGER = Path(r"D:\ElectreeFi\automation\bug_logger")
_LOCK = threading.Lock()

# Per-product SharePoint field values (match the existing app bugs, e.g. BUG-010)
PRODUCT_SP = {
    "CHARGEIN":   {"client_platform": "ChargeIn",   "instance": "STAGING", "tested_on": "MAHI-STAGING"},
    "ELECTREEFI": {"client_platform": "ElectreeFi", "instance": "STAGING", "tested_on": "EVSP-STAGING"},
}
PRIORITY_MAP = {"P0": "Critical", "P1": "High", "P2": "Medium", "P3": "Low"}


def _bugtool():
    """Reuse the team's bugtool (atomic index writes, id normalisation); fall back if unavailable."""
    if str(_AUTOMATION_BUG_LOGGER) not in sys.path:
        sys.path.insert(0, str(_AUTOMATION_BUG_LOGGER))
    try:
        import bugtool  # noqa
        return bugtool
    except Exception:
        return None


def _load_index():
    bt = _bugtool()
    if bt:
        return bt.load_index()
    p = BUGS_DIR / "bugs_index.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def _save_index(index):
    bt = _bugtool()
    if bt:
        bt.save_index(index)
        return
    BUGS_DIR.mkdir(parents=True, exist_ok=True)
    tmp = BUGS_DIR / "bugs_index.json.tmp"
    tmp.write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, BUGS_DIR / "bugs_index.json")


def _next_bug_id(index):
    nums = [int(re.sub(r"\D", "", b.get("bug_id", "")) or 0) for b in index]
    return f"BUG-{(max(nums) + 1) if nums else 1:03d}"


def _assignee_default():
    try:
        cfg = json.loads((_AUTOMATION_BUG_LOGGER / "config.json").read_text(encoding="utf-8"))
        return cfg.get("defaults", {}).get("assigned_to", "")
    except Exception:
        return ""


def _fingerprint(client_key, test):
    raw = f"{client_key}|{test.get('id')}|{test.get('module')}|{test.get('name')}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]


def _collect_screenshots(test_id, reports_dir, dest_folder):
    """Copy this test's screenshots into the bug folder; return names (failure shot first)."""
    src = Path(reports_dir) / "screenshots"
    if not src.exists():
        return []
    shots = sorted(p for p in src.glob(f"{test_id}*") if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    names = []
    for p in shots:
        try:
            shutil.copy2(p, dest_folder / p.name)
            names.append(p.name)
        except Exception:
            pass
    names.sort(key=lambda n: (0 if ("fail" in n.lower() or "error" in n.lower()) else 1, n))
    return names


def _host_of(test):
    api = (test.get("associated_api") or "").strip()
    m = re.search(r"([a-z0-9.-]+\.[a-z]{2,})", api)
    return m.group(1) if m else api


def _build_bug_json(test, product, platform, attachments, assignee):
    sp = PRODUCT_SP.get(product, PRODUCT_SP["ELECTREEFI"])
    name = test.get("name") or test.get("id")
    title = f"[{test.get('module', 'App')}] {name}"[:110]
    desc = (test.get("description") or "").strip()
    steps = [s.strip() for s in re.split(r"(?<=[.;])\s+", desc) if s.strip()][:12] or [f"Execute {test.get('id')}: {name}"]
    return {
        "title": title,
        "summary": test.get("actual_result") or f"{test.get('id')} failed during automated execution.",
        "precondition": test.get("prerequisites") or [],
        "steps": steps,
        "test_data": {k: v for k, v in (("Test ID", test.get("id")), ("Module", test.get("module")),
                                        ("Priority", test.get("priority"))) if v},
        "actual_result": test.get("actual_result") or "Test failed; see screenshots and logs.",
        "expected_result": test.get("expected_result") or "The step completes without error.",
        "environment": {"url": _host_of(test), "browser": f"{platform} app",
                        "detected_at": datetime.now().strftime("%d %m %Y %H:%M")},
        "attachments": attachments,
        "automation_ref": {
            "suite_file": "App Runner (runner_app.py)",
            "test_name": f"{test.get('id')} - {name}",
            "failing_keyword": test.get("key") or test.get("id"),
            "failure_message": test.get("actual_result") or "Automated app test failed.",
        },
        "priority": PRIORITY_MAP.get((test.get("priority") or "").upper(), "Medium"),
        "client_platform": sp["client_platform"],
        "issue_with": platform,          # ANDROID / IOS
        "instance": sp["instance"],
        "tested_on": sp["tested_on"],
        "category": "Issue",
        "issue_status": "(1) Active",
        "assigned_to": assignee,
        "version_to_fix": "",
        "issue_area": None,
    }


def autolock_failed_tests(tests, client, reports_dir, emit_log=None, run_started=None):
    """
    For every FAILED test, create/refresh a local 'draft' bug. Returns a list of
    {bug_id, test_id, action} for the runner to log. client = CLIENTS[key] dict.
    """
    def log(msg):
        if emit_log:
            emit_log(msg)

    product = (client.get("product") or "ELECTREEFI").upper()
    platform = "IOS" if client.get("platform") == "ios" else "ANDROID"
    client_key = client.get("key") or product.lower()
    run_started = run_started or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    assignee = _assignee_default()
    failed = [t for t in tests if t.get("status") == "FAILED"]
    if not failed:
        return []

    results = []
    with _LOCK:
        index = _load_index()
        by_fp = {b.get("fingerprint"): b for b in index if b.get("fingerprint")}
        for test in failed:
            fp = _fingerprint(client_key, test)
            existing = by_fp.get(fp)
            if existing and existing.get("status") in ("logged", "discarded"):
                # already handled by a human - respect it
                results.append({"bug_id": existing["bug_id"], "test_id": test.get("id"),
                                "action": f"skipped ({existing['status']})"})
                continue

            if existing:
                bug_id = existing["bug_id"]
                folder = Path(existing["folder"])
                action = "updated"
            else:
                bug_id = _next_bug_id(index)
                mod = re.sub(r"[^A-Za-z0-9]+", "", test.get("module", "App"))
                folder = BUGS_DIR / f"{bug_id}_{mod}_{platform.title()}"
                action = "created"
            folder.mkdir(parents=True, exist_ok=True)

            attachments = _collect_screenshots(test.get("id"), reports_dir, folder)
            bug_json = _build_bug_json(test, product, platform, attachments, assignee)
            (folder / "bug.json").write_text(json.dumps(bug_json, indent=2, ensure_ascii=False), encoding="utf-8")
            (folder / "raw.json").write_text(json.dumps({
                "test": {"module": test.get("module"), "test_id": test.get("id"), "test_name": test.get("name")},
                "failure": {"message": test.get("actual_result")},
                "environment": {"app_host": _host_of(test), "client": client_key, "platform": platform,
                                "run_started": run_started},
                "evidence": {"attachments": attachments},
            }, indent=2, ensure_ascii=False), encoding="utf-8")

            entry = {
                "bug_id": bug_id, "status": "draft", "module": test.get("module"),
                "test_id": test.get("id"), "test_name": test.get("name"),
                "created_at": existing.get("created_at") if existing else datetime.now().isoformat(timespec="seconds"),
                "run_started": run_started, "folder": str(folder), "fingerprint": fp,
                "duplicate_of": None, "title": bug_json["title"], "client": client_key,
                "issue_with": platform, "client_platform": bug_json["client_platform"],
                "priority": bug_json["priority"], "sharepoint_item_id": None, "autolocked": True,
            }
            if existing:
                existing.update(entry)
            else:
                index.append(entry)
                by_fp[fp] = entry
            results.append({"bug_id": bug_id, "test_id": test.get("id"), "action": action})
            log(f"   🐞 [BUG {action.upper()}] {bug_id} · {test.get('id')} · {bug_json['title']}")

        _save_index(index)

    created = sum(1 for r in results if r["action"] in ("created", "updated"))
    log(f"🐞 [AUTO-LOCK] {created} local bug(s) ready in the runner UI. Review, then Log to SharePoint or Discard.")
    return results


def set_status(bug_id, status):
    """Set a bug's status (used by the runner's discard/restore routes). Returns the updated entry or None."""
    if status not in ("raw", "draft", "logged", "discarded"):
        raise ValueError(f"invalid status {status}")
    with _LOCK:
        index = _load_index()
        target = re.sub(r"\D", "", bug_id)
        for b in index:
            if re.sub(r"\D", "", b.get("bug_id", "")) == target:
                if b.get("status") == "logged":
                    return {"error": "already logged in SharePoint"}
                b["status"] = status
                folder = Path(b.get("folder", ""))
                bug_json_path = folder / "bug.json"
                if bug_json_path.exists():
                    try:
                        bd = json.loads(bug_json_path.read_text(encoding="utf-8"))
                        bd["status"] = status
                        bug_json_path.write_text(json.dumps(bd, indent=2, ensure_ascii=False), encoding="utf-8")
                    except Exception:
                        pass
                _save_index(index)
                return b
    return None
