import os
import sys
from pathlib import Path

# Paths configuration
AUTOMATION_DIR = Path(__file__).resolve().parent.parent.parent
REPORTS_DIR = AUTOMATION_DIR / "Reports"

# Ensure local utils folder in sys.path
utils_dir = Path(__file__).resolve().parent
if str(utils_dir) not in sys.path:
    sys.path.insert(0, str(utils_dir))

# Ensure module alias in sys.modules so both 'cron_scheduler' and 'utils.cron_scheduler' share the exact same instance
if "cron_scheduler" in sys.modules and "utils.cron_scheduler" not in sys.modules:
    sys.modules["utils.cron_scheduler"] = sys.modules["cron_scheduler"]
elif "utils.cron_scheduler" in sys.modules and "cron_scheduler" not in sys.modules:
    sys.modules["cron_scheduler"] = sys.modules["utils.cron_scheduler"]

try:
    from email_template_builder import (
        build_executive_tokens,
        build_device_not_connected_email,
        build_report_attachment_filename,
        is_device_not_connected_failure,
        CLIENT_DEFAULTS,
    )
except ImportError:
    from utils.email_template_builder import (
        build_executive_tokens,
        build_device_not_connected_email,
        build_report_attachment_filename,
        is_device_not_connected_failure,
        CLIENT_DEFAULTS,
    )

try:
    from new_format_report_generator import generate_execution_new_format_report
except ImportError:
    from utils.new_format_report_generator import generate_execution_new_format_report

try:
    import db_manager
except ImportError:
    from utils import db_manager

try:
    import execution_engine
except ImportError:
    from utils import execution_engine

"""
TechPerspect Automation Platform - Cron Scheduler Engine
Manages scheduled automation execution for Robot Framework and Appium suites.
Provides 24/7 background scheduling with Asia/Kolkata (IST) timezone awareness,
concurrency locks, automatic retries, email notifications, and execution history.
"""

import html as html_lib
import json
import re
import shutil
import time
import smtplib
import threading
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime, timedelta

# Timezone support
try:
    from zoneinfo import ZoneInfo
    IST = ZoneInfo("Asia/Kolkata")
except Exception:
    import pytz
    IST = pytz.timezone("Asia/Kolkata")

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.date import DateTrigger

# Global scheduler instance and execution lock
scheduler = BackgroundScheduler(timezone=IST)
running_jobs_lock = threading.Lock()
running_job_ids = set()

def get_ist_now():
    """Returns current datetime in Asia/Kolkata timezone."""
    return datetime.now(IST)

def format_ist_iso(dt=None):
    """Formats datetime as ISO string."""
    if dt is None:
        dt = get_ist_now()
    return dt.strftime("%Y-%m-%dT%H:%M:%S")

def parse_time_string(time_str):
    """
    Safely parses time string in 24h (HH:MM) or 12h (HH:MM AM/PM) format.
    Returns (hour: int, minute: int).
    """
    if not time_str:
        return 0, 0
    t = str(time_str).strip().upper()
    is_pm = "PM" in t
    is_am = "AM" in t
    t = t.replace("AM", "").replace("PM", "").strip()
    parts = t.split(":")
    try:
        hour = int(parts[0].strip()) if len(parts) > 0 else 0
        minute = int(parts[1].strip()) if len(parts) > 1 else 0
        if is_pm and hour < 12:
            hour += 12
        elif is_am and hour == 12:
            hour = 0
        return max(0, min(23, hour)), max(0, min(59, minute))
    except Exception:
        return 0, 0

def parse_date_string(date_str, is_end_of_day=False):
    """
    Safely parses YYYY-MM-DD or MM/DD/YYYY or DD/MM/YYYY into IST datetime.
    """
    if not date_str:
        return None
    d = str(date_str).strip()
    try:
        if "-" in d:
            parts = [int(x) for x in d.split("-")]
            if len(parts) == 3:
                h, m, s = (23, 59, 59) if is_end_of_day else (0, 0, 0)
                return datetime(parts[0], parts[1], parts[2], h, m, s, tzinfo=IST)
        if "/" in d:
            parts = [int(x) for x in d.split("/")]
            if len(parts) == 3:
                if parts[0] > 1000:
                    y, m, day = parts[0], parts[1], parts[2]
                elif parts[2] > 1000:
                    y = parts[2]
                    if parts[0] <= 12 and parts[1] <= 31:
                        m, day = parts[0], parts[1]
                    else:
                        day, m = parts[0], parts[1]
                else:
                    return None
                h, m, s = (23, 59, 59) if is_end_of_day else (0, 0, 0)
                return datetime(y, m, day, h, m, s, tzinfo=IST)
    except Exception:
        pass
    return None

def calculate_next_run(job_data):
    """
    Calculates next execution datetime for a cron job based on its frequency,
    execution_time (HH:MM), execution_days, start_date, and end_date.
    Returns ISO string or None.
    """
    try:
        now = get_ist_now()
        target_hour, target_minute = parse_time_string(job_data.get("execution_time", "00:00"))

        start_dt = parse_date_string(job_data.get("start_date"), is_end_of_day=False)
        end_dt = parse_date_string(job_data.get("end_date"), is_end_of_day=True)

        freq = (job_data.get("frequency") or "daily").lower()

        if freq == "one_time":
            if not start_dt:
                candidate = now.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
            else:
                candidate = start_dt.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
            if candidate > now:
                return candidate.strftime("%Y-%m-%dT%H:%M:%S")
            return None

        # Day mapping for weekly or custom
        day_names = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
        raw_days = job_data.get("execution_days") or ""
        selected_days = [d.strip().lower()[:3] for d in raw_days.split(",") if d.strip()]

        # Search for next valid day within next 365 days
        for day_offset in range(0, 365):
            check_date = now + timedelta(days=day_offset)
            candidate = check_date.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)

            if candidate <= now:
                continue

            if start_dt and candidate < start_dt:
                continue

            if end_dt and candidate > end_dt:
                return None

            weekday_name = day_names[candidate.weekday()]

            if freq == "daily":
                return candidate.strftime("%Y-%m-%dT%H:%M:%S")
            elif freq in ["weekly", "custom"]:
                if not selected_days or weekday_name in selected_days:
                    return candidate.strftime("%Y-%m-%dT%H:%M:%S")

        return None
    except Exception as e:
        print(f"[CRON] Error calculating next run: {e}")
        return None

def _query_cron_test_cases(cursor, project_id, module_id, module_name="", platform=""):
    """Queries active test cases for a cron job, supporting module-level, Smoke-tag, and project-wide scopes.
    A project-wide job with platform android / ios runs only that app's Appium tests (not the web suite)."""
    platform = (platform or "").lower()
    if not module_id and platform == "web":          # project-wide CMS web job: Robot tests only, no app tests
        cursor.execute("""
            SELECT tc.id, tc.code, tc.name, tc.framework, tc.suite_file, tc.target_tags, tc.pytest_nodeid, tc.platform, tc.qa_spec, tm.code as module_code,
                   COALESCE(tm.name, 'Core Suite') as module_name
            FROM test_cases tc
            LEFT JOIN test_modules tm ON tc.module_id = tm.id
            WHERE tc.project_id = ? AND tc.is_active = 1 AND COALESCE(tc.automation_status, '') <> 'manual' AND LOWER(COALESCE(tc.framework, 'robot')) IN ('robot', 'web')
        """, (project_id,))
        return cursor.fetchall()
    if not module_id and platform in ("android", "ios"):
        cursor.execute("""
            SELECT tc.id, tc.code, tc.name, tc.framework, tc.suite_file, tc.target_tags, tc.pytest_nodeid, tc.platform, tc.qa_spec, tm.code as module_code,
                   COALESCE(tm.name, 'Core Suite') as module_name
            FROM test_cases tc
            LEFT JOIN test_modules tm ON tc.module_id = tm.id
            WHERE tc.project_id = ? AND tc.is_active = 1 AND COALESCE(tc.automation_status, '') <> 'manual' AND LOWER(tc.framework) = 'appium' AND LOWER(tc.platform) = ?
        """, (project_id, platform))
        return cursor.fetchall()
    if module_id:
        cursor.execute("""
            SELECT tc.id, tc.code, tc.name, tc.framework, tc.suite_file, tc.target_tags, tc.pytest_nodeid, tc.platform, tc.qa_spec, tm.code as module_code,
                   COALESCE(tm.name, 'Core Suite') as module_name
            FROM test_cases tc
            LEFT JOIN test_modules tm ON tc.module_id = tm.id
            WHERE tc.project_id = ? AND tc.module_id = ? AND tc.is_active = 1 AND COALESCE(tc.automation_status, '') <> 'manual'
        """, (project_id, module_id))
        rows = cursor.fetchall()
        if not rows and "smoke" in str(module_name or "").lower():
            cursor.execute("""
                SELECT tc.id, tc.code, tc.name, tc.framework, tc.suite_file, tc.target_tags, tc.pytest_nodeid, tc.platform, tc.qa_spec, tm.code as module_code,
                       COALESCE(tm.name, 'Smoke Tests') as module_name
                FROM test_cases tc
                LEFT JOIN test_modules tm ON tc.module_id = tm.id
                WHERE tc.project_id = ? AND tc.target_tags LIKE '%Smoke%' AND tc.is_active = 1 AND COALESCE(tc.automation_status, '') <> 'manual'
            """, (project_id,))
            rows = cursor.fetchall()
        return rows

    cursor.execute("""
        SELECT tc.id, tc.code, tc.name, tc.framework, tc.suite_file, tc.target_tags, tc.pytest_nodeid, tc.platform, tc.qa_spec, tm.code as module_code,
               COALESCE(tm.name, 'Core Suite') as module_name
        FROM test_cases tc
        LEFT JOIN test_modules tm ON tc.module_id = tm.id
        WHERE tc.project_id = ? AND tc.is_active = 1 AND COALESCE(tc.automation_status, '') <> 'manual'
    """, (project_id,))
    return cursor.fetchall()


def _resolve_cron_device_ids(job_dict):
    """{platform: devices.id} for the cron job's selected physical device (Appium tests)."""
    dev_id = job_dict.get("device_id")
    platform = (job_dict.get("platform") or "").lower()
    if not dev_id and platform in ("android", "ios"):
        # Phone row was removed in Device Lab (it comes back with a new id): use any online phone of that platform
        conn = db_manager.get_db_connection()
        try:
            row = conn.execute("""SELECT d.id FROM devices d JOIN device_nodes n ON n.id = d.node_id
                                  WHERE n.is_active = 1 AND d.platform = ? AND d.status != 'offline'
                                  ORDER BY CASE WHEN d.connection = 'usb' THEN 0 ELSE 1 END, n.last_seen_at DESC LIMIT 1""",
                               (platform,)).fetchone()
        finally:
            conn.close()
        return {platform: int(row["id"])} if row else {}
    if not dev_id:
        return {}
    if platform not in ("android", "ios"):
        conn = db_manager.get_db_connection()
        try:
            row = conn.execute("SELECT platform FROM devices WHERE id = ?", (dev_id,)).fetchone()
            platform = row["platform"] if row else "android"
        finally:
            conn.close()
    return {platform: int(dev_id)}


def _generate_cron_report_artifact(job_dict, test_records, run_summary):
    """
    Generates an New Format HTML report matching the exact cron execution counts
    and registers it in Reports/ and reports_registry.json.
    Returns (report_url, report_file_path).
    """
    proj_key = str(job_dict.get("project_key") or "electreefi").lower()
    project_name = run_summary.get("project_name") or job_dict.get("project_name") or "ElectreeFi Core CMS"
    module_name = run_summary.get("module_name") or job_dict.get("module_name") or "All Modules"
    job_id = job_dict.get("id", 0)
    history_id = run_summary.get("history_id") or run_summary.get("id") or "0"
    run_id = f"CRON-{job_id}-{history_id}"

    total_tests = int(run_summary.get("total_tests", len(test_records)))
    passed_tests = int(run_summary.get("passed_tests", total_tests))
    failed_tests = int(run_summary.get("failed_tests", 0))
    skipped_tests = int(run_summary.get("skipped_tests", 0))
    duration_sec = float(run_summary.get("duration_seconds", 0) or 0)
    trigger_raw = str(run_summary.get("trigger_type", "scheduled")).lower()
    trigger_label = "Auto via Cron" if trigger_raw in ["scheduled", "cron", "auto"] else "Manual"

    executed_tests = []
    per_dur = round(duration_sec / total_tests, 2) if total_tests > 0 and duration_sec > 0 else 0.28
    for idx, tc in enumerate(test_records, 1):
        tc_dict = dict(tc)
        if idx <= passed_tests:
            st = "PASS"
        elif idx <= passed_tests + failed_tests:
            st = "FAIL"
        else:
            st = "SKIP"
        executed_tests.append({
            "id": tc_dict.get("code", f"TC-{idx:03d}"),
            "code": tc_dict.get("code", f"TC-{idx:03d}"),
            "name": tc_dict.get("name", "Automation Test Scenario"),
            "framework": tc_dict.get("framework", "robot"),
            "module_name": tc_dict.get("module_name") or module_name,
            "target_tags": tc_dict.get("target_tags") or "Regression",
            "status": st,
            "duration": f"{per_dur}s"
        })

    now_ist = get_ist_now()
    now_date_str = now_ist.strftime("%d%m%Y_%H%M%S")
    client_folder_name = db_manager.get_client_report_folder_name(proj_key)
    report_folder = REPORTS_DIR / client_folder_name / now_date_str
    report_folder.mkdir(parents=True, exist_ok=True)
    new_format_report_path = report_folder / "report.html"

    results_proj_dir = AUTOMATION_DIR / "results" / proj_key
    results_proj_dir.mkdir(parents=True, exist_ok=True)
    legacy_report_path = results_proj_dir / "report.html"
    exec_report_path = results_proj_dir / "Executive_Report.html"

    generate_execution_new_format_report(
        project_key=proj_key,
        project_name=project_name,
        run_id=run_id,
        executed_tests=executed_tests,
        run_stats={
            "total": total_tests,
            "passed": passed_tests,
            "failed": failed_tests,
            "skipped": skipped_tests,
            "duration": round(duration_sec, 2)
        },
        target_path=str(new_format_report_path),
        trigger_type=trigger_label
    )

    shutil.copyfile(str(new_format_report_path), str(legacy_report_path))
    shutil.copyfile(str(new_format_report_path), str(exec_report_path))

    report_rel_url = f"/reports/{client_folder_name}/{now_date_str}/report.html"
    pass_rate = round((passed_tests / total_tests * 100), 1) if total_tests > 0 else 0.0
    final_status = "100% PASSED" if failed_tests == 0 and total_tests > 0 else ("FAILED" if failed_tests > 0 else "COMPLETED")

    try:
        reg_file = Path(__file__).resolve().parent.parent / "reports_registry.json"
        cur_reps = []
        if reg_file.exists():
            cur_reps = json.loads(reg_file.read_text(encoding="utf-8"))
        new_rep = {
            "id": run_id,
            "project_key": proj_key,
            "client_name": project_name,
            "module_name": module_name,
            "title": f"{project_name} - {module_name} ({total_tests} Tests)",
            "app": project_name,
            "platform": "Robot Framework Web CMS + E2E",
            "environment": "Staging (Mahi-Staging)",
            "device": "Linux Headless Chrome",
            "folder_name": now_date_str,
            "executed_on": now_ist.strftime("%d/%m/%Y %I:%M %p"),
            "server_path": str(new_format_report_path),
            "total": total_tests,
            "passed": passed_tests,
            "failed": failed_tests,
            "skipped": skipped_tests,
            "duration": f"{round(duration_sec, 1)}s",
            "pass_rate": pass_rate,
            "status": final_status,
            "report_url": report_rel_url,
            "download_url": report_rel_url,
            "description": f"Cron Job #{job_id}: Executed {total_tests} scenarios across {module_name} ({passed_tests} Passed, {failed_tests} Failed)."
        }
        cur_reps = [r for r in cur_reps if r.get("id") != run_id]
        cur_reps.insert(0, new_rep)
        reg_file.write_text(json.dumps(cur_reps, indent=2), encoding="utf-8")
    except Exception as reg_err:
        print(f"[CRON] Failed updating reports_registry.json: {reg_err}")

    return report_rel_url, str(new_format_report_path)


def execute_scheduled_job(job_id, trigger_type="scheduled"):
    """
    Executes a cron job by ID.
    Validates availability, enforces concurrency locks, executes tests,
    records execution history, generates the matching new_format HTML report,
    and sends email notification if enabled.
    """
    with running_jobs_lock:
        if job_id in running_job_ids:
            print(f"[CRON] Job {job_id} is already running. Skipping overlapping execution.")
            return
        running_job_ids.add(job_id)

    conn = db_manager.get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT c.*, p.name as project_name, p.key as project_key,
                   tm.name as module_name, tm.code as module_code
            FROM cron_jobs c
            JOIN projects p ON c.project_id = p.id
            LEFT JOIN test_modules tm ON c.module_id = tm.id
            WHERE c.id = ?
        """, (job_id,))
        job = cursor.fetchone()

        if not job:
            print(f"[CRON] Job {job_id} not found.")
            return

        job_dict = dict(job)
        job_name = job_dict.get("job_name", f"Job #{job_id}")
        project_name = job_dict.get("project_name", "Unknown Project")
        project_id = job_dict.get("project_id")
        module_name = job_dict.get("module_name") or "All Modules"
        module_id = job_dict.get("module_id")

        start_time_iso = format_ist_iso()
        start_time_obj = time.time()

        # Update job status to running
        cursor.execute("UPDATE cron_jobs SET status = 'running', updated_at = ? WHERE id = ?",
                       (start_time_iso, job_id))
        conn.commit()

        # Insert running history record
        cursor.execute("""
            INSERT INTO cron_execution_history (
                cron_job_id, job_name, project_name, module_name,
                trigger_type, scheduled_time, start_time, status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 'running', ?)
        """, (
            job_id, job_name, project_name, module_name,
            trigger_type, job_dict.get("next_execution_at", start_time_iso),
            start_time_iso, start_time_iso
        ))
        conn.commit()
        history_id = cursor.lastrowid

        print(f"[CRON] Starting execution of {job_name} ({project_name} - {module_name})")

        # Query test cases to execute
        test_records = _query_cron_test_cases(cursor, project_id, module_id, module_name, job_dict.get("platform"))
        total_tests = len(test_records)
        passed_tests = 0
        failed_tests = 0
        skipped_tests = 0

        execution_logs_list = []
        execution_logs_list.append(f"[{format_ist_iso()}] Automated Cron Execution: {job_name}")
        execution_logs_list.append(f"Project: {project_name} | Module: {module_name} | Trigger: {trigger_type.upper()}")
        execution_logs_list.append(f"Total matching test scenarios registered: {total_tests}")
        execution_logs_list.append("-" * 65)

        # REAL execution through the shared engine (Robot web suites + Appium on physical devices)
        proj_key = job_dict.get("project_key", "electreefi")
        device_ids = _resolve_cron_device_ids(job_dict)
        execution_logs_list.append(f"Devices for Appium tests: {device_ids or 'none selected'}")

        def _cron_log(line):
            execution_logs_list.append(str(line))
            if len(execution_logs_list) > 6000:
                del execution_logs_list[10:1500]

        report_url, report_file_path, run_warning = None, None, None
        failed_items = []
        try:
            summary = execution_engine.run_tests(
                proj_key, project_name, job_dict.get("client_name") or project_name,
                [dict(r) for r in test_records], mode="headless", trigger="cron", device_ids=device_ids,
                log=_cron_log, run_id=f"CRON-{job_id}-{history_id}", cron_history_id=history_id,
                module_label=module_name)
            passed_tests, failed_tests = summary["passed"], summary["failed"]
            skipped_tests, total_tests = summary["skipped"], summary["total"]
            report_url, report_file_path = summary["report_url"], summary["report_path"]
            failed_items = [
                {"id": str(t.get("code") or ""), "name": str(t.get("name") or ""),
                 "tags": str(t.get("target_tags") or ""),
                 "module": str(t.get("module_name") or ""),
                 "error": str(t.get("error_msg") or "Test assertion failed.")[:600]}
                for t in summary.get("executed_tests") or [] if t.get("status") == "FAIL"]
            if skipped_tests:
                reasons = {}
                for t in summary["executed_tests"]:
                    if t.get("status") == "SKIP":
                        key = str(t.get("error_msg") or "Skipped")[:160]
                        reasons[key] = reasons.get(key, 0) + 1
                run_warning = f"{skipped_tests} of {total_tests} test(s) did not run: " + "; ".join(
                    f"{n} x {r}" for r, n in sorted(reasons.items(), key=lambda kv: -kv[1])[:3])
            missing_data = [l for l in (summary.get("test_data") or []) if "MISSING" in l]
            if missing_data:
                run_warning = ((run_warning + " | ") if run_warning else "") + \
                    "Test data missing (update it on the Execution Orchestrator): " + "; ".join(missing_data)
        except Exception as run_err:
            import traceback
            execution_logs_list.append(f"[ENGINE ERROR] {run_err}\n{traceback.format_exc()[-2000:]}")
            skipped_tests = total_tests
            run_warning = f"Execution engine error: {run_err}"

        duration_sec = round(time.time() - start_time_obj, 2)
        end_time_iso = format_ist_iso()
        final_status = ("failed" if failed_tests > 0 else
                        "passed" if passed_tests > 0 and skipped_tests == 0 else
                        "partial" if passed_tests > 0 else "skipped" if total_tests > 0 else "completed")

        execution_logs_list.append("-" * 65)
        execution_logs_list.append(f"Execution finished at {end_time_iso} in {duration_sec}s")
        execution_logs_list.append(f"Result: {final_status.upper()} | Passed: {passed_tests} | Failed: {failed_tests} | Skipped: {skipped_tests}")

        full_logs_text = "\n".join(execution_logs_list)[-500_000:]

        # Update history record
        cursor.execute("""
            UPDATE cron_execution_history
            SET end_time = ?, duration_seconds = ?, total_tests = ?,
                passed_tests = ?, failed_tests = ?, skipped_tests = ?,
                status = ?, report_url = ?, execution_logs = ?
            WHERE id = ?
        """, (
            end_time_iso, duration_sec, total_tests,
            passed_tests, failed_tests, skipped_tests,
            final_status, report_url, full_logs_text,
            history_id
        ))

        # Calculate next execution time
        next_run_iso = calculate_next_run(job_dict)

        # Update cron_jobs state
        new_status = "active" if next_run_iso else "completed"
        cursor.execute("""
            UPDATE cron_jobs
            SET status = ?, last_execution_at = ?, last_result = ?,
                next_execution_at = ?, updated_at = ?
            WHERE id = ?
        """, (
            new_status, end_time_iso, final_status,
            next_run_iso, end_time_iso, job_id
        ))
        conn.commit()

        # Record audit log
        audit_details = (
            f"Cron job '{job_name}' completed {final_status.upper()}. "
            f"Passed: {passed_tests}/{total_tests}, Duration: {duration_sec}s."
        )
        db_manager.log_audit(
            action="CRON_EXECUTION_COMPLETED",
            user={"id": None, "name": "System Scheduler", "email": "system@techperspect.com"},
            entity_type="cron_job",
            entity_id=str(job_id),
            project_name=project_name,
            details=audit_details,
            ip_address="127.0.0.1"
        )

        # Email notification handling
        if run_warning:
            cursor.execute("UPDATE cron_execution_history SET error_details = ? WHERE id = ?", (run_warning[:4000], history_id))
            conn.commit()
        # Real failed tests of this run, for the morning email (never sample data)
        try:
            _ensure_failed_items_column(cursor)
            cursor.execute("UPDATE cron_execution_history SET failed_items = ? WHERE id = ?",
                           (json.dumps(failed_items)[:200000], history_id))
            conn.commit()
        except Exception as e_fi:
            print(f"[CRON] Could not store failed tests: {e_fi}")
        if job_dict.get("notification_enabled") and job_dict.get("notification_recipients"):
            has_morning_dispatch = bool(job_dict.get("email_dispatch_time")) or \
                "10 AM Morning Dispatch" in job_name or "10:00 AM Morning Dispatch" in job_name
            if trigger_type == "scheduled" and has_morning_dispatch:
                print(f"[CRON] Execution completed at {end_time_iso}. Report email queued for "
                      f"{job_dict.get('email_dispatch_time') or '10:00'} IST delivery.")
            else:
                try:
                    run_platforms = sorted({str(dict(r).get("platform") or "").lower() for r in test_records if dict(r).get("platform")})
                    send_cron_notification(job_dict, {
                        "history_id": history_id,
                        "job_name": job_name,
                        "project_name": project_name,
                        "module_name": module_name,
                        "platform": job_dict.get("platform"),
                        "platforms": run_platforms,
                        "trigger_type": trigger_type,
                        "start_time": start_time_iso,
                        "end_time": end_time_iso,
                        "duration_seconds": duration_sec,
                        "total_tests": total_tests,
                        "passed_tests": passed_tests,
                        "failed_tests": failed_tests,
                        "skipped_tests": skipped_tests,
                        "status": final_status,
                        "report_url": report_url,
                        "report_file_path": report_file_path,
                        "failed_items": failed_items,
                        "execution_logs": full_logs_text,
                        "warning": run_warning
                    })
                except Exception as e_mail:
                    print(f"[CRON NOTIFICATION ERROR] Failed to send email: {e_mail}")

    except Exception as e:
        print(f"[CRON ERROR] Job {job_id} failed with error: {e}")
        try:
            now_iso = format_ist_iso()
            cursor.execute("""
                UPDATE cron_jobs
                SET status = 'error', last_execution_at = ?, last_result = 'failed', updated_at = ?
                WHERE id = ?
            """, (now_iso, now_iso, job_id))
            conn.commit()
        except Exception:
            pass
    finally:
        with running_jobs_lock:
            running_job_ids.discard(job_id)
        conn.close()

def _ensure_failed_items_column(cursor):
    cols = [r[1] for r in cursor.execute("PRAGMA table_info(cron_execution_history)").fetchall()]
    if "failed_items" not in cols:
        cursor.execute("ALTER TABLE cron_execution_history ADD COLUMN failed_items TEXT")


_LOG_FAIL_RE = re.compile(r"^\[\d\d:\d\d:\d\d\]\s+\u2717\s+FAIL\s+(\S+)\s+(.+?)(?:\s+\([\d.]+s\))?\s*$")


def failed_items_from_logs(logs):
    """Failed tests read back from a run's execution log (for runs stored before failed_items existed)."""
    items, seen = [], set()
    lines = str(logs or "").splitlines()
    for i, line in enumerate(lines):
        m = _LOG_FAIL_RE.match(line.strip())
        if not m or m.group(1) in seen:
            continue
        seen.add(m.group(1))
        err = ""
        for nxt in lines[i + 1:i + 8]:
            t = nxt.strip().lstrip("\u2502").strip()
            if not t or t.startswith("[") or t.strip("| ").upper() == "FAIL" or set(t) <= set("-="):
                if t.startswith("["):
                    break
                continue
            err = t
            break
        items.append({"id": m.group(1), "name": m.group(2).strip(), "error": (err or "Test assertion failed.")[:600]})
    return items


def _build_email_safe_report_copy(report_path, max_bytes=12 * 1024 * 1024, target_filename="report.html"):
    """Return (path_to_attach, temp_dir_to_cleanup) compacting oversized screenshots so report fits SMTP limits."""
    if not report_path or not os.path.exists(report_path):
        return None, None
    if os.path.getsize(report_path) <= max_bytes:
        return report_path, None
    try:
        import base64
        import io
        import tempfile
        from PIL import Image
        txt = Path(report_path).read_text(encoding="utf-8", errors="ignore")
        m = re.search(r'(<script id="screenshot-store"[^>]*>)(.*?)(</script>)', txt, re.S)
        if not m:
            return None, None
        store = json.loads(m.group(2) or "{}")
        if not store:
            return None, None
        safe_name = os.path.basename(target_filename or "report.html") or "report.html"
        for max_w, qual in ((1280, 78), (960, 62)):
            compact_store = {}
            for k, uri in store.items():
                if not isinstance(uri, str) or "," not in uri:
                    compact_store[k] = uri
                    continue
                try:
                    raw_b = base64.b64decode(uri.split(",", 1)[1])
                    with Image.open(io.BytesIO(raw_b)) as im:
                        im = im.convert("RGB")
                        if im.width > max_w:
                            im = im.resize((max_w, max(1, int(im.height * max_w / im.width))), Image.LANCZOS)
                        buf = io.BytesIO()
                        im.save(buf, format="WEBP", quality=qual, method=4)
                        compact_store[k] = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
                except Exception:
                    compact_store[k] = uri
            compact_html = txt[:m.start(2)] + json.dumps(compact_store) + txt[m.end(2):]
            if len(compact_html.encode("utf-8")) <= max_bytes:
                tmp_dir = tempfile.mkdtemp(prefix="cron_rep_")
                tmp_file = os.path.join(tmp_dir, safe_name)
                with open(tmp_file, "w", encoding="utf-8") as f:
                    f.write(compact_html)
                return tmp_file, tmp_dir
    except Exception as e_cmp:
        print(f"[CRON NOTIFICATION] Failed to compact report.html: {e_cmp}", flush=True)
    return None, None


def _email_warning(warning):
    """Warning banner for the email. The 'N of M test(s) did not run: ...' skip summary is left out (the
    skipped count and reasons are in the report); engine errors, missing test data, stale or
    unfinished runs are still shown."""
    parts = [p.strip() for p in str(warning or "").split(" | ")]
    parts = [p for p in parts if p and not re.match(r"^\d+ of \d+ test\(s\) did not run", p)]
    return " | ".join(parts)


def send_cron_notification(job_dict, run_summary):
    """
    Sends HTML email report to configured notification recipients using client-wise email templates.
    Logs delivery status in cron_notification_logs.
    """
    run_status = str(run_summary.get("status") or "").strip().lower()
    if run_status in ("cancelled", "aborted"):
        print(f"[CRON NOTIFICATION] Skipping email for history {run_summary.get('history_id')} (status={run_status})", flush=True)
        return

    recipients_raw = job_dict.get("notification_recipients", "")
    recipients = [r.strip() for r in recipients_raw.split(",") if "@" in r]

    if not recipients:
        return

    job_name = run_summary.get("job_name", "Scheduled Automation Suite")
    status_label = run_summary.get("status", "completed").upper()
    status_color = "#10b981" if run_summary.get("status") == "passed" else ("#ef4444" if run_summary.get("status") == "failed" else "#f59e0b")

    project_id = job_dict.get("project_id") or run_summary.get("project_id")
    project_name = run_summary.get("project_name") or job_dict.get("project_name") or "Quality Engineering"
    proj_key_raw = str(job_dict.get("project_key") or "").lower().strip()

    # Determine client key accurately
    client_key = "chargein"
    if proj_key_raw in ["electreefi", "vida", "chargein", "motoron"]:
        client_key = proj_key_raw
    elif project_id == 2 or project_id == 4 or "electreefi" in str(project_name).lower():
        client_key = "electreefi"
    elif project_id == 3 or "vida" in str(project_name).lower():
        client_key = "vida"
    elif "motoron" in str(project_name).lower():
        client_key = "motoron"

    template = db_manager.get_email_template_for_project(project_id, project_key=client_key)
    if not template:
        template = db_manager.get_email_template_by_key("default")

    total_tests = run_summary.get("total_tests", 0)
    passed_tests = run_summary.get("passed_tests", 0)
    failed_tests = run_summary.get("failed_tests", 0)
    pass_rate = round((passed_tests / total_tests * 100), 1) if total_tests > 0 else 0
    duration_sec = run_summary.get("duration_seconds", 0)
    start_time_str = str(run_summary.get("start_time", "")).replace("T", " ")
    report_url = run_summary.get("report_url", "/reports")
    client_name = template.get("client_name", "Enterprise Client") if template else "Enterprise Client"
    module_name = run_summary.get("module_name", "All Modules")
    environment = "Staging (Mahi-Staging)"

    all_failed_or_skipped = (int(total_tests or 0) > 0 and int(passed_tests or 0) == 0)
    run_summary_with_platform = dict(run_summary)
    if not run_summary_with_platform.get("platform") and job_dict.get("platform"):
        run_summary_with_platform["platform"] = job_dict.get("platform")
    att_filename = build_report_attachment_filename(run_summary_with_platform, client_key=client_key, job_dict=job_dict)
    run_summary_with_platform["attachment_filename"] = att_filename

    conn = db_manager.get_db_connection()
    c = conn.cursor()
    cleanup_dir = None

    if is_device_not_connected_failure(run_summary_with_platform, job_dict=job_dict):
        fallback_tpl = db_manager.get_email_template_by_key("device_not_connected")
        subject, html_content, text_content = build_device_not_connected_email(
            run_summary_with_platform,
            client_key=client_key,
            job_name=job_name,
            job_dict=job_dict,
            template_override=fallback_tpl,
        )
        attachment_path = None
        att_filename = None
        print(f"[CRON NOTIFICATION] Real device not connected for history {run_summary.get('history_id')}, sending fallback alert without attachment", flush=True)
    else:
        exec_tokens = build_executive_tokens(run_summary_with_platform, client_key=client_key)

        token_map = {
            "{job_name}": str(job_name),
            "{project_name}": exec_tokens["{project_name}"],
            "{client_name}": exec_tokens["{client_name}"],
            "{platform_label}": exec_tokens["{platform_label}"],
            "{module_name}": str(module_name),
            "{test_type}": exec_tokens["{test_type}"],
            "{status}": exec_tokens["{status}"],
            "{status_pill}": exec_tokens["{status_pill}"],
            "{status_color}": str(status_color),
            "{app_environment}": exec_tokens["{app_environment}"],
            "{browser_info}": exec_tokens["{browser_info}"],
            "{total_tests}": exec_tokens["{total_tests}"],
            "{passed_tests}": exec_tokens["{passed_tests}"],
            "{failed_tests}": exec_tokens["{failed_tests}"],
            "{skipped_tests}": exec_tokens["{skipped_tests}"],
            "{passed_pct}": exec_tokens["{passed_pct}"],
            "{failed_pct}": exec_tokens["{failed_pct}"],
            "{skipped_pct}": exec_tokens["{skipped_pct}"],
            "{pass_rate}": exec_tokens["{pass_rate}"],
            "{rate_trend}": exec_tokens["{rate_trend}"],
            "{rate_bg}": exec_tokens["{rate_bg}"],
            "{rate_border}": exec_tokens["{rate_border}"],
            "{rate_color}": exec_tokens["{rate_color}"],
            "{rate_sub_color}": exec_tokens["{rate_sub_color}"],
            "{duration_seconds}": str(duration_sec),
            "{duration_formatted}": exec_tokens["{duration_formatted}"],
            "{perf_label}": exec_tokens["{perf_label}"],
            "{perf_color}": exec_tokens["{perf_color}"],
            "{avg_test_time}": exec_tokens["{avg_test_time}"],
            "{risk_box_html}": exec_tokens["{risk_box_html}"],
            "{failed_table_html}": exec_tokens["{failed_table_html}"],
            "{attachment_notice}": exec_tokens["{attachment_notice}"],
            "{start_time}": exec_tokens["{start_time}"],
            "{trigger_type}": exec_tokens["{trigger_type}"],
            "{environment}": exec_tokens["{app_environment}"],
            "{report_url}": str(report_url)
        }

        subject = template.get("subject_template", "[TechPerspect Automation] Scheduled Test Report: {job_name}") if template else f"[TechPerspect Automation] Scheduled Run {status_label}: {job_name}"
        html_content = template.get("html_body", "") if template else ""
        text_content = template.get("text_body", "") if template else ""

        for token, val in token_map.items():
            subject = subject.replace(token, val)
            html_content = html_content.replace(token, val)
            if text_content:
                text_content = text_content.replace(token, val)

        # Omit report.html when every test case failed or was skipped (0 passed)
        attachment_path = None
        cleanup_dir = None
        if all_failed_or_skipped:
            print(f"[CRON NOTIFICATION] All tests failed/skipped (0 passed) for history {run_summary.get('history_id')}, skipping report.html attachment", flush=True)
        else:
            cand_path = run_summary.get("report_file_path")
            if cand_path and os.path.exists(cand_path):
                attachment_path = cand_path
            else:
                rep_url = str(run_summary.get("report_url") or "")
                if rep_url:
                    clean_rel = rep_url.replace("/reports/", "").replace("/Reports/", "").lstrip("/")
                    for base in (Path(execution_engine.CONFIG["reports_dir"]), REPORTS_DIR):
                        cand = (base / clean_rel).resolve()
                        if cand.is_relative_to(base.resolve()) and cand.is_file():
                            attachment_path = str(cand)
                            break
            if not attachment_path:
                print(f"[CRON NOTIFICATION] report.html for history {run_summary.get('history_id')} not found, sending email without attachment", flush=True)
            elif os.path.getsize(attachment_path) > 12 * 1024 * 1024:
                orig_mb = round(os.path.getsize(attachment_path) / (1024 * 1024), 1)
                comp_path, cleanup_dir = _build_email_safe_report_copy(attachment_path, target_filename=att_filename)
                if comp_path:
                    comp_mb = round(os.path.getsize(comp_path) / (1024 * 1024), 1)
                    print(f"[CRON NOTIFICATION] Compacted {att_filename} for email attachment ({orig_mb} MB -> {comp_mb} MB)", flush=True)
                    attachment_path = comp_path
                else:
                    print(f"[CRON NOTIFICATION] report.html is {orig_mb} MB (> 12 MB raw limit), sending link only", flush=True)
                    attachment_path = None

        # Visible warning when tests could not run (device offline, not linked, ...)
        warning = _email_warning(run_summary.get("warning"))
        if warning:
            banner = ('<div style="margin:12px;padding:12px 14px;border-radius:8px;background:#FEF3C7;color:#92400E;'
                      'font:600 14px/1.4 Arial,sans-serif;border:1px solid #F59E0B;">&#9888; '
                      + html_lib.escape(str(warning)) + '</div>')
            html_content = re.sub(r"(<body[^>]*>)", r"\1" + banner.replace("\\", "\\\\"), html_content, count=1, flags=re.I) \
                if re.search(r"<body[^>]*>", html_content, flags=re.I) else banner + html_content
            if text_content:
                text_content = f"WARNING: {warning}\n\n{text_content}"

    # Send email to all configured recipients together so 'To:' includes all addresses
    try:
        ok, error_msg = send_email_via_smtp(recipients, subject, html_content, text_content=text_content, attachment_path=attachment_path, attachment_name=att_filename)
        if not ok and attachment_path:
            print(
                f"[CRON NOTIFICATION] Delivery with attachment failed ({error_msg}), retrying without attachment",
                flush=True,
            )
            ok, error_msg = send_email_via_smtp(
                recipients, subject, html_content, text_content=text_content, attachment_path=None
            )
    finally:
        if cleanup_dir and os.path.isdir(cleanup_dir):
            shutil.rmtree(cleanup_dir, ignore_errors=True)
    delivery_status = "sent" if ok else "failed"

    for recipient in recipients:
        try:
            c.execute("""
                INSERT INTO cron_notification_logs (
                    cron_job_id, history_id, recipient_email, subject,
                    status, error_message, sent_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                job_dict.get("id"), run_summary.get("history_id"),
                recipient, subject, delivery_status, error_msg, format_ist_iso()
            ))
            conn.commit()
        except Exception as exc:
            print(f"[NOTIFICATION LOG ERROR] {exc}")

    conn.close()

def _smtp_deliver(host, port, security, auth_required, username, password, from_email, recipient_list, raw_msg, timeout=240):
    """Connects to the SMTP server and sends raw_msg in one session."""
    server = None
    try:
        if security == "SSL" or port == 465:
            import ssl
            ssl_ctx = ssl.create_default_context()
            server = smtplib.SMTP_SSL(host, port, context=ssl_ctx, timeout=timeout)
        else:
            server = smtplib.SMTP(host, port, timeout=timeout)
            server.ehlo()
            if security in ["TLS", "STARTTLS"] or port == 587:
                server.starttls()
                server.ehlo()

        if auth_required:
            server.login(username, password)

        server.sendmail(from_email, recipient_list, raw_msg)
        server.quit()
        server = None
    finally:
        if server is not None:
            try:
                server.close()
            except Exception:
                pass


def send_email_via_smtp(to_recipients, subject, html_content, text_content=None, custom_from=None, attachment_path=None, attachment_name=None):
    """
    Sends an email using dynamic SMTP settings configured by the Super Admin in the database.
    Supports TLS (587), SSL (465), or plain SMTP.
    Returns (success: bool, error_message: str or None).
    """
    try:
        smtp_cfg = db_manager.get_smtp_settings()
        if not smtp_cfg.get("is_active", 1):
            return False, "SMTP Gateway is currently disabled in system settings."

        host = smtp_cfg.get("smtp_host", "smtp.gmail.com")
        port = int(smtp_cfg.get("smtp_port", 587))
        security = (smtp_cfg.get("security_type") or "TLS").upper()
        auth_required = bool(smtp_cfg.get("authentication_required", 1))
        username = smtp_cfg.get("username", "")
        # Remove spaces from app password if present
        password = (smtp_cfg.get("password") or "").strip().replace(" ", "")

        from_email = custom_from or smtp_cfg.get("from_email") or "electreefiautomation@gmail.com"
        from_name = smtp_cfg.get("from_name") or "TechPerspect Quality Engineering"

        # Resolve recipients
        if isinstance(to_recipients, str):
            recipient_list = [r.strip() for r in to_recipients.split(",") if "@" in r]
        elif isinstance(to_recipients, list):
            recipient_list = [r.strip() for r in to_recipients if "@" in r]
        else:
            recipient_list = []

        if not recipient_list:
            default_raw = smtp_cfg.get("default_to_emails", "")
            recipient_list = [r.strip() for r in default_raw.split(",") if "@" in r]

        if not recipient_list:
            return False, "No valid recipient email address specified."

        from email.mime.application import MIMEApplication

        if attachment_path and os.path.exists(attachment_path):
            msg = MIMEMultipart("mixed")
            msg["Subject"] = subject or smtp_cfg.get("default_subject") or "TechPerspect Test Execution Report"
            msg["From"] = f"{from_name} <{from_email}>"
            msg["To"] = ", ".join(recipient_list)

            alt_part = MIMEMultipart("alternative")
            if text_content:
                alt_part.attach(MIMEText(text_content, "plain"))
            if html_content:
                alt_part.attach(MIMEText(html_content, "html"))
            msg.attach(alt_part)

            try:
                att_filename = os.path.basename(attachment_name) if attachment_name else os.path.basename(attachment_path)
                with open(attachment_path, "rb") as af:
                    att_part = MIMEApplication(af.read(), Name=att_filename)
                att_part["Content-Disposition"] = f'attachment; filename="{att_filename}"'
                msg.attach(att_part)
            except Exception as _att_err:
                print(f"[WARN] Failed to attach {attachment_path}: {_att_err}")
        else:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = subject or smtp_cfg.get("default_subject") or "TechPerspect Test Execution Report"
            msg["From"] = f"{from_name} <{from_email}>"
            msg["To"] = ", ".join(recipient_list)

            if text_content:
                msg.attach(MIMEText(text_content, "plain"))
            if html_content:
                msg.attach(MIMEText(html_content, "html"))

        raw_msg = msg.as_string()
        transient_errors = (smtplib.SMTPServerDisconnected, TimeoutError, OSError)
        for attempt in range(2):
            try:
                _smtp_deliver(
                    host, port, security, auth_required,
                    username, password, from_email, recipient_list, raw_msg, timeout=240
                )
                return True, None
            except transient_errors as exc:
                if attempt == 0:
                    print(f"[SMTP RETRY] Transient error ({exc}), retrying in 2s", flush=True)
                    time.sleep(2)
                    continue
                raise
    except Exception as exc:
        err_str = str(exc)
        print(f"[SMTP DISPATCH ERROR] {err_str}", flush=True)
        return False, err_str

def test_smtp_connection(target_recipient=None):
    """
    Sends a test verification email to confirm SMTP connectivity and credentials.
    Uses the editable 'smtp_test' email template from the database.
    Updates test status in the database.
    """
    smtp_cfg = db_manager.get_smtp_settings()
    recipient = target_recipient or smtp_cfg.get("default_to_emails", "").strip() or smtp_cfg.get("username")

    now_str = format_ist_iso().replace("T", " ")

    tmpl = db_manager.get_email_template_by_key("smtp_test")
    if not tmpl:
        def_tmpls = db_manager.get_default_email_templates()
        tmpl = def_tmpls.get("smtp_test", {})

    test_subject = tmpl.get("subject_template", "[TechPerspect Automation] SMTP Gateway Verification Test")
    test_html = tmpl.get("html_body", "")
    test_text = tmpl.get("text_body", "")

    token_map = {
        "{smtp_host}": str(smtp_cfg.get("smtp_host", "smtp.gmail.com")),
        "{smtp_port}": str(smtp_cfg.get("smtp_port", 587)),
        "{security_type}": str(smtp_cfg.get("security_type", "TLS")),
        "{username}": str(smtp_cfg.get("username", "")),
        "{from_name}": str(smtp_cfg.get("from_name", "TechPerspect Quality Engineering")),
        "{from_email}": str(smtp_cfg.get("from_email", "electreefiautomation@gmail.com")),
        "{recipient_email}": str(recipient),
        "{verified_at}": str(now_str)
    }

    for token, val in token_map.items():
        test_subject = test_subject.replace(token, val)
        test_html = test_html.replace(token, val)
        if test_text:
            test_text = test_text.replace(token, val)

    ok, error_msg = send_email_via_smtp(recipient, test_subject, test_html, text_content=test_text)
    db_manager.update_smtp_test_status("success" if ok else "failed", error_msg)

    return {
        "success": ok,
        "recipient": recipient,
        "message": f"Verification email successfully sent to {recipient}" if ok else "SMTP test failed",
        "error": error_msg
    }

def dispatch_morning_cron_email(job_id):
    """
    Morning email dispatcher scheduled at 10:00 AM IST.
    Pulls the latest test execution history (e.g. from 3:00 AM run) and delivers
    the executive HTML report to configured recipients.
    """
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("""
        SELECT c.*, p.name as project_name, p.key as project_key,
               COALESCE(tm.name, 'All Modules') as module_name
        FROM cron_jobs c
        JOIN projects p ON c.project_id = p.id
        LEFT JOIN test_modules tm ON c.module_id = tm.id
        WHERE c.id = ?
    """, (job_id,))
    job_row = c.fetchone()
    if not job_row:
        conn.close()
        return
    job_dict = dict(job_row)
    if not job_dict.get("notification_enabled") or not job_dict.get("notification_recipients"):
        conn.close()
        return
    if job_dict.get("status") not in ("active", "running", "completed"):
        conn.close()
        return
    conn.close()

    def _latest_history():
        hc = db_manager.get_db_connection()
        try:
            row = hc.execute("SELECT * FROM cron_execution_history WHERE cron_job_id = ? ORDER BY id DESC LIMIT 1",
                             (job_id,)).fetchone()
            return dict(row) if row else None
        finally:
            hc.close()

    hist = _latest_history()
    # The overnight run may still be going (e.g. 100+ Appium tests): wait up to 60 minutes
    waited = 0
    while hist and hist.get("status") == "running" and waited < 3600:
        time.sleep(120)
        waited += 120
        hist = _latest_history()

    if not hist:
        print(f"[CRON MORNING EMAIL] No execution history found for job {job_id}")
        return
    if str(hist.get("status") or "").strip().lower() in ("cancelled", "aborted"):
        print(f"[CRON MORNING EMAIL] Skipping email for job {job_id}: latest execution {hist.get('id')} was {hist.get('status')}", flush=True)
        return

    run_summary = dict(hist)
    run_summary["history_id"] = run_summary.get("id")
    run_summary["job_name"] = job_dict.get("job_name")
    run_summary["project_id"] = job_dict.get("project_id")
    run_summary["project_name"] = job_dict.get("project_name") or run_summary.get("project_name")
    run_summary["module_name"] = job_dict.get("module_name") or run_summary.get("module_name") or "All Modules"
    run_summary["platform"] = job_dict.get("platform")
    run_summary["warning"] = run_summary.get("error_details")
    try:
        run_summary["failed_items"] = json.loads(run_summary.get("failed_items") or "null")
    except Exception:
        run_summary["failed_items"] = None
    if run_summary["failed_items"] is None:      # runs from before the column existed
        run_summary["failed_items"] = failed_items_from_logs(run_summary.get("execution_logs"))
    try:
        started = datetime.fromisoformat(str(run_summary.get("start_time")))
        if started.tzinfo is None:
            started = started.replace(tzinfo=IST)
        if get_ist_now() - started > timedelta(hours=24):
            run_summary["warning"] = (f"No run of this job in the last 24 hours. Showing the last run from "
                                      f"{started.strftime('%d %b %Y %H:%M')} IST.")
    except Exception:
        pass
    if run_summary.get("status") == "running":
        run_summary["warning"] = "The scheduled run is still in progress; results below are not final."
    print(f"[CRON MORNING EMAIL] Dispatching report for job {job_id} ({job_dict.get('job_name')}) "
          f"to {job_dict.get('notification_recipients')}")
    send_cron_notification(job_dict, run_summary)

def schedule_cron_job(job_id):
    """
    Registers a single cron job into the running APScheduler instance.
    Replaces existing job if already registered.
    """
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM cron_jobs WHERE id = ?", (job_id,))
    row = c.fetchone()
    conn.close()

    if not row:
        return False

    job_data = dict(row)
    scheduler_job_id = f"cron_job_{job_id}"

    # Remove existing from scheduler if present
    try:
        scheduler.remove_job(scheduler_job_id)
    except Exception:
        pass

    if job_data.get("status") != "active":
        try:
            scheduler.remove_job(f"cron_morning_email_{job_id}")
        except Exception:
            pass
        return False

    time_str = job_data.get("execution_time", "00:00")
    hour, minute = parse_time_string(time_str)

    freq = (job_data.get("frequency") or "daily").lower()
    raw_days = job_data.get("execution_days") or ""
    selected_days = [d.strip().lower()[:3] for d in raw_days.split(",") if d.strip()]

    try:
        if freq == "daily":
            scheduler.add_job(
                execute_scheduled_job,
                CronTrigger(hour=hour, minute=minute, timezone=IST),
                id=scheduler_job_id,
                args=[job_id, "scheduled"],
                replace_existing=True,
                misfire_grace_time=3600
            )
        elif freq in ["weekly", "custom"]:
            day_str = ",".join(selected_days) if selected_days else "*"
            scheduler.add_job(
                execute_scheduled_job,
                CronTrigger(day_of_week=day_str, hour=hour, minute=minute, timezone=IST),
                id=scheduler_job_id,
                args=[job_id, "scheduled"],
                replace_existing=True,
                misfire_grace_time=3600
            )
        elif freq == "one_time":
            start_date_str = job_data.get("start_date")
            if start_date_str:
                p = start_date_str.split("-")
                run_dt = datetime(int(p[0]), int(p[1]), int(p[2]), hour, minute, 0, tzinfo=IST)
                if run_dt > get_ist_now():
                    scheduler.add_job(
                        execute_scheduled_job,
                        DateTrigger(run_date=run_dt, timezone=IST),
                        id=scheduler_job_id,
                        args=[job_id, "scheduled"],
                        replace_existing=True,
                        misfire_grace_time=3600
                    )

        # Register secondary morning email dispatcher if configured for this job
        morning_email_job_id = f"cron_morning_email_{job_id}"
        try:
            scheduler.remove_job(morning_email_job_id)
        except Exception:
            pass

        dispatch_time = (job_data.get("email_dispatch_time") or "").strip()
        legacy_named = ("10 AM Morning Dispatch" in job_data.get("job_name", "")
                        or "10:00 AM Morning Dispatch" in job_data.get("job_name", ""))
        if job_data.get("notification_enabled") and (dispatch_time or legacy_named):
            try:
                e_hour, e_minute = parse_time_string(dispatch_time) if dispatch_time else (10, 0)
                if freq in ["weekly", "custom"] and selected_days:
                    # email on the morning AFTER each run day when the email time is earlier than the run time
                    days = selected_days
                    if (e_hour, e_minute) <= (hour, minute):
                        order = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
                        days = [order[(order.index(d) + 1) % 7] for d in selected_days if d in order]
                    e_trigger = CronTrigger(day_of_week=",".join(days), hour=e_hour, minute=e_minute, timezone=IST)
                elif freq == "one_time" and job_data.get("start_date"):
                    p = job_data["start_date"].split("-")
                    run_dt = datetime(int(p[0]), int(p[1]), int(p[2]), hour, minute, 0, tzinfo=IST)
                    email_dt = run_dt.replace(hour=e_hour, minute=e_minute)
                    if email_dt <= run_dt:
                        email_dt += timedelta(days=1)
                    e_trigger = DateTrigger(run_date=email_dt, timezone=IST)
                else:
                    e_trigger = CronTrigger(hour=e_hour, minute=e_minute, timezone=IST)
                scheduler.add_job(
                    dispatch_morning_cron_email,
                    e_trigger,
                    id=morning_email_job_id,
                    args=[job_id],
                    replace_existing=True,
                    misfire_grace_time=3600
                )
                print(f"[CRON] Registered report email {morning_email_job_id} at {e_hour:02d}:{e_minute:02d} IST")
            except Exception as e_m:
                print(f"[CRON] Failed to register morning email schedule {morning_email_job_id}: {e_m}")

        # Update next execution in DB
        next_run = calculate_next_run(job_data)
        conn = db_manager.get_db_connection()
        c = conn.cursor()
        c.execute("UPDATE cron_jobs SET next_execution_at = ? WHERE id = ?", (next_run, job_id))
        conn.commit()
        conn.close()

        print(f"[CRON] Successfully scheduled {scheduler_job_id} for {next_run}")
        return True
    except Exception as e:
        print(f"[CRON] Failed to schedule {scheduler_job_id}: {e}")
        return False

def remove_cron_job(job_id):
    """Removes a job from the active APScheduler instance."""
    scheduler_job_id = f"cron_job_{job_id}"
    try:
        scheduler.remove_job(scheduler_job_id)
        print(f"[CRON] Removed {scheduler_job_id} from scheduler")
    except Exception:
        pass
    try:
        scheduler.remove_job(f"cron_morning_email_{job_id}")
    except Exception:
        pass
    return True

def trigger_run_now(job_id):
    """Triggers an immediate asynchronous execution of a cron job."""
    t = threading.Thread(target=execute_scheduled_job, args=(job_id, "manual"), daemon=True)
    t.start()
    return True

def reload_all_active_jobs():
    """Loads and schedules all active jobs from database on startup."""
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("SELECT id, job_name, status FROM cron_jobs WHERE status = 'active'")
    active_jobs = c.fetchall()
    conn.close()

    count = 0
    for j in active_jobs:
        if schedule_cron_job(j["id"]):
            count += 1
    print(f"[CRON] Scheduler reloaded {count} active jobs into background engine.")
    return count

def init_scheduler():
    """Initializes and starts background scheduler daemon."""
    if not scheduler.running:
        scheduler.start()
        print("[CRON] BackgroundScheduler started successfully.")
    reload_all_active_jobs()
