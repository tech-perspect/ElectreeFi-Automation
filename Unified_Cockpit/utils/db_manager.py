"""
TechPerspect Automation Platform Database Manager
Handles SQLite schema creation, migrations, seeding, and ORM-like data operations.
"""

import os
import sqlite3
import time
from datetime import datetime
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash

# Determine dynamic database path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "automation_platform.db"

def get_db_connection():
    """Returns a SQLite connection with Row factory and foreign keys enabled."""
    conn = sqlite3.connect(str(DB_PATH), timeout=20.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn

from email_template_builder import (
    EXECUTIVE_EMAIL_HTML_TEMPLATE,
    SMTP_TEST_EMAIL_HTML_TEMPLATE,
    DEVICE_NOT_CONNECTED_EMAIL_HTML_TEMPLATE,
)

DEFAULT_EMAIL_TEMPLATES = {
    "chargein": {
        "template_name": "Charge_IN (Mahindra) - Execution Delivery Report",
        "client_name": "Mahindra",
        "project_id": 1,
        "subject_template": "[Mahindra Charge_IN] Automated Test Report: {test_type} ({status})",
        "available_tokens": "{project_name}, {client_name}, {platform_label}, {test_type}, {start_time}, {trigger_type}, {status}, {status_pill}, {app_environment}, {browser_info}, {total_tests}, {passed_tests}, {failed_tests}, {skipped_tests}, {passed_pct}, {failed_pct}, {skipped_pct}, {pass_rate}, {rate_trend}, {rate_bg}, {rate_border}, {rate_color}, {rate_sub_color}, {duration_formatted}, {perf_label}, {perf_color}, {avg_test_time}, {risk_box_html}, {failed_table_html}, {attachment_notice}, {report_url}",
        "html_body": EXECUTIVE_EMAIL_HTML_TEMPLATE,
        "text_body": "Charge_IN (Mahindra) Test Execution Report: {status} (Pass Rate: {pass_rate}%). Total: {total_tests}, Passed: {passed_tests}, Failed: {failed_tests}, Skipped: {skipped_tests}."
    },
    "vida": {
        "template_name": "Hero VIDA - Smart Mobility Execution Report",
        "client_name": "Hero MotoCorp (VIDA)",
        "project_id": 3,
        "subject_template": "[Hero VIDA World] Smart Mobility Execution Report: {test_type} ({status})",
        "available_tokens": "{project_name}, {client_name}, {platform_label}, {test_type}, {start_time}, {trigger_type}, {status}, {status_pill}, {app_environment}, {browser_info}, {total_tests}, {passed_tests}, {failed_tests}, {skipped_tests}, {passed_pct}, {failed_pct}, {skipped_pct}, {pass_rate}, {rate_trend}, {rate_bg}, {rate_border}, {rate_color}, {rate_sub_color}, {duration_formatted}, {perf_label}, {perf_color}, {avg_test_time}, {risk_box_html}, {failed_table_html}, {attachment_notice}, {report_url}",
        "html_body": EXECUTIVE_EMAIL_HTML_TEMPLATE,
        "text_body": "Hero VIDA World Test Execution Report: {status} (Pass Rate: {pass_rate}%). Total: {total_tests}, Passed: {passed_tests}, Failed: {failed_tests}, Skipped: {skipped_tests}."
    },
    "electreefi": {
        "template_name": "ElectreeFi Core CMS - Platform Test Report",
        "client_name": "ElectreeFi",
        "project_id": 2,
        "subject_template": "[ElectreeFi CMS] Network Platform Execution Report: {test_type} ({status})",
        "available_tokens": "{project_name}, {client_name}, {platform_label}, {test_type}, {start_time}, {trigger_type}, {status}, {status_pill}, {app_environment}, {browser_info}, {total_tests}, {passed_tests}, {failed_tests}, {skipped_tests}, {passed_pct}, {failed_pct}, {skipped_pct}, {pass_rate}, {rate_trend}, {rate_bg}, {rate_border}, {rate_color}, {rate_sub_color}, {duration_formatted}, {perf_label}, {perf_color}, {avg_test_time}, {risk_box_html}, {failed_table_html}, {attachment_notice}, {report_url}",
        "html_body": EXECUTIVE_EMAIL_HTML_TEMPLATE,
        "text_body": "ElectreeFi Core CMS Test Execution Report: {status} (Pass Rate: {pass_rate}%). Total: {total_tests}, Passed: {passed_tests}, Failed: {failed_tests}, Skipped: {skipped_tests}."
    },
    "motoron": {
        "template_name": "Motoron Fleet - Platform Test Report",
        "client_name": "Havells (Motoron)",
        "project_id": 4,
        "subject_template": "[Motoron Havells] Fleet Platform Execution Report: {test_type} ({status})",
        "available_tokens": "{project_name}, {client_name}, {platform_label}, {test_type}, {start_time}, {trigger_type}, {status}, {status_pill}, {app_environment}, {browser_info}, {total_tests}, {passed_tests}, {failed_tests}, {skipped_tests}, {passed_pct}, {failed_pct}, {skipped_pct}, {pass_rate}, {rate_trend}, {rate_bg}, {rate_border}, {rate_color}, {rate_sub_color}, {duration_formatted}, {perf_label}, {perf_color}, {avg_test_time}, {risk_box_html}, {failed_table_html}, {attachment_notice}, {report_url}",
        "html_body": EXECUTIVE_EMAIL_HTML_TEMPLATE,
        "text_body": "Motoron Fleet Platform Test Execution Report: {status} (Pass Rate: {pass_rate}%). Total: {total_tests}, Passed: {passed_tests}, Failed: {failed_tests}, Skipped: {skipped_tests}."
    },
    "default": {
        "template_name": "Global Automation Execution Report (Default)",
        "client_name": "Enterprise Client",
        "project_id": None,
        "subject_template": "[TechPerspect Automation] Test Execution Report: {project_name} - {test_type} ({status})",
        "available_tokens": "{project_name}, {client_name}, {platform_label}, {test_type}, {start_time}, {trigger_type}, {status}, {status_pill}, {app_environment}, {browser_info}, {total_tests}, {passed_tests}, {failed_tests}, {skipped_tests}, {passed_pct}, {failed_pct}, {skipped_pct}, {pass_rate}, {rate_trend}, {rate_bg}, {rate_border}, {rate_color}, {rate_sub_color}, {duration_formatted}, {perf_label}, {perf_color}, {avg_test_time}, {risk_box_html}, {failed_table_html}, {attachment_notice}, {report_url}",
        "html_body": EXECUTIVE_EMAIL_HTML_TEMPLATE,
        "text_body": "TechPerspect Test Execution Report: {status} (Pass Rate: {pass_rate}%). Total: {total_tests}, Passed: {passed_tests}, Failed: {failed_tests}, Skipped: {skipped_tests}."
    },
    "smtp_test": {
        "template_name": "SMTP Gateway Verification Test",
        "client_name": "System Gateway",
        "project_id": None,
        "subject_template": "[TechPerspect Automation] SMTP Gateway Verification Test",
        "available_tokens": "{smtp_host}, {smtp_port}, {security_type}, {username}, {from_name}, {from_email}, {recipient_email}, {verified_at}",
        "html_body": SMTP_TEST_EMAIL_HTML_TEMPLATE,
        "text_body": "TechPerspect SMTP Gateway Connectivity Verification Test successfully delivered."
    },
    "device_not_connected": {
        "template_name": "Real Device Not Connected - Fallback Alert",
        "client_name": "Mobile (Android / iOS)",
        "project_id": None,
        "subject_template": "[{client_name} {project_name}] Automated Test Report: {platform_label} - Real {device_kind} Device Not Connected (FAILED)",
        "available_tokens": "{project_name}, {client_name}, {platform_label}, {test_type}, {start_time}, {trigger_type}, {total_tests}, {device_kind}, {device_reason}, {app_environment}, {browser_info}",
        "html_body": DEVICE_NOT_CONNECTED_EMAIL_HTML_TEMPLATE,
        "text_body": "Project: {project_name}\nClient: {client_name}\nPlatform: {platform_label}\nStatus: FAILED\n\nAll {total_tests} test cases failed because the Real {device_kind} Device was not connected.\nDetails: {device_reason}"
    }
}

def init_database():
    """Initializes tables and seeds default roles, projects, and super admin accounts."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Roles table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS roles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        description TEXT,
        created_at TEXT NOT NULL
    )
    """)

    # 2. Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role_id INTEGER NOT NULL,
        is_active INTEGER NOT NULL DEFAULT 1,
        must_change_password INTEGER NOT NULL DEFAULT 0,
        department TEXT DEFAULT 'Quality Assurance',
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        last_login_at TEXT,
        FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE RESTRICT
    )
    """)

    # 3. Projects table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        key TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        description TEXT,
        icon TEXT DEFAULT '🚀',
        client_name TEXT,
        is_active INTEGER NOT NULL DEFAULT 1,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    )
    """)

    # 4. User Project Assignments table (Many-to-Many)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_project_assignments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        project_id INTEGER NOT NULL,
        assigned_at TEXT NOT NULL,
        assigned_by TEXT,
        UNIQUE(user_id, project_id),
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
    """)

    # 5. Test Modules table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS test_modules (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        code TEXT NOT NULL,
        name TEXT NOT NULL,
        icon TEXT DEFAULT '📁',
        description TEXT,
        created_at TEXT NOT NULL,
        UNIQUE(project_id, code),
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
    """)

    # 6. Test Cases table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS test_cases (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        module_id INTEGER,
        code TEXT NOT NULL,
        name TEXT NOT NULL,
        description TEXT,
        framework TEXT NOT NULL DEFAULT 'robot',
        suite_file TEXT,
        target_tags TEXT,
        is_active INTEGER NOT NULL DEFAULT 1,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        UNIQUE(project_id, code),
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
        FOREIGN KEY (module_id) REFERENCES test_modules(id) ON DELETE SET NULL
    )
    """)

    # 7. Test Execution History table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS test_execution_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        executed_by_user_id INTEGER,
        executed_by_name TEXT,
        environment TEXT DEFAULT 'Staging',
        browser TEXT DEFAULT 'chrome',
        headless INTEGER DEFAULT 1,
        test_count INTEGER NOT NULL DEFAULT 0,
        passed_count INTEGER NOT NULL DEFAULT 0,
        failed_count INTEGER NOT NULL DEFAULT 0,
        skipped_count INTEGER NOT NULL DEFAULT 0,
        duration_seconds REAL DEFAULT 0,
        status TEXT NOT NULL,
        output_dir TEXT,
        report_url TEXT,
        log_url TEXT,
        execution_logs TEXT,
        created_at TEXT NOT NULL,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
        FOREIGN KEY (executed_by_user_id) REFERENCES users(id) ON DELETE SET NULL
    )
    """)

    # 8. Execution Reports table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS execution_reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        report_id TEXT UNIQUE NOT NULL,
        project_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        report_type TEXT DEFAULT 'html',
        file_path TEXT NOT NULL,
        total_tests INTEGER NOT NULL DEFAULT 0,
        passed INTEGER NOT NULL DEFAULT 0,
        failed INTEGER NOT NULL DEFAULT 0,
        skipped INTEGER NOT NULL DEFAULT 0,
        pass_rate REAL NOT NULL DEFAULT 0,
        execution_date TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
    """)

    # 9. Audit Logs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS audit_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        user_name TEXT,
        user_email TEXT,
        action TEXT NOT NULL,
        entity_type TEXT,
        entity_id TEXT,
        project_name TEXT,
        details TEXT,
        ip_address TEXT,
        created_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
    )
    """)

    # 10. Cron Jobs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cron_jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_name TEXT NOT NULL,
        project_id INTEGER NOT NULL,
        module_id INTEGER,
        execution_time TEXT NOT NULL,
        frequency TEXT NOT NULL DEFAULT 'daily',
        execution_days TEXT,
        start_date TEXT NOT NULL,
        end_date TEXT,
        timezone TEXT NOT NULL DEFAULT 'Asia/Kolkata',
        notification_enabled INTEGER NOT NULL DEFAULT 1,
        notification_recipients TEXT,
        retry_enabled INTEGER NOT NULL DEFAULT 0,
        retry_count INTEGER NOT NULL DEFAULT 1,
        status TEXT NOT NULL DEFAULT 'active',
        next_execution_at TEXT,
        last_execution_at TEXT,
        last_result TEXT DEFAULT 'none',
        created_by TEXT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
        FOREIGN KEY (module_id) REFERENCES test_modules(id) ON DELETE SET NULL
    )
    """)

    # 11. Cron Execution History table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cron_execution_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cron_job_id INTEGER NOT NULL,
        job_name TEXT NOT NULL,
        project_name TEXT NOT NULL,
        module_name TEXT NOT NULL,
        trigger_type TEXT NOT NULL DEFAULT 'scheduled',
        scheduled_time TEXT,
        start_time TEXT NOT NULL,
        end_time TEXT,
        duration_seconds REAL DEFAULT 0,
        total_tests INTEGER DEFAULT 0,
        passed_tests INTEGER DEFAULT 0,
        failed_tests INTEGER DEFAULT 0,
        skipped_tests INTEGER DEFAULT 0,
        status TEXT NOT NULL DEFAULT 'running',
        report_url TEXT,
        execution_logs TEXT,
        error_details TEXT,
        created_at TEXT NOT NULL,
        FOREIGN KEY (cron_job_id) REFERENCES cron_jobs(id) ON DELETE CASCADE
    )
    """)

    # 12. Cron Notification Logs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cron_notification_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cron_job_id INTEGER NOT NULL,
        history_id INTEGER,
        recipient_email TEXT NOT NULL,
        subject TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'sent',
        error_message TEXT,
        sent_at TEXT NOT NULL,
        FOREIGN KEY (cron_job_id) REFERENCES cron_jobs(id) ON DELETE CASCADE,
        FOREIGN KEY (history_id) REFERENCES cron_execution_history(id) ON DELETE SET NULL
    )
    """)

    # 13. SMTP Gateway Settings table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS smtp_settings (
        id INTEGER PRIMARY KEY CHECK (id = 1),
        smtp_host TEXT NOT NULL DEFAULT 'smtp.gmail.com',
        smtp_port INTEGER NOT NULL DEFAULT 587,
        authentication_required INTEGER NOT NULL DEFAULT 1,
        security_type TEXT NOT NULL DEFAULT 'TLS',
        username TEXT NOT NULL DEFAULT 'electreefiautomation@gmail.com',
        password TEXT NOT NULL DEFAULT 'znuj skeu xwiw eeaw',
        from_email TEXT NOT NULL DEFAULT 'electreefiautomation@gmail.com',
        from_name TEXT NOT NULL DEFAULT 'TechPerspect Quality Engineering',
        default_subject TEXT NOT NULL DEFAULT '[TechPerspect Automation] Scheduled Test Execution Report',
        default_to_emails TEXT NOT NULL DEFAULT 'amit.sheoran@techperspect.com, anup.kumar@techperspect.com',
        is_active INTEGER NOT NULL DEFAULT 1,
        last_tested_at TEXT,
        last_test_status TEXT,
        last_test_error TEXT,
        updated_at TEXT,
        updated_by TEXT
    )
    """)

    # Seed default SMTP settings if table is empty
    cursor.execute("SELECT id FROM smtp_settings WHERE id = 1")
    if not cursor.fetchone():
        cursor.execute("""
        INSERT INTO smtp_settings (
            id, smtp_host, smtp_port, authentication_required, security_type,
            username, password, from_email, from_name, default_subject,
            default_to_emails, is_active, updated_at, updated_by
        ) VALUES (
            1, 'smtp.gmail.com', 587, 1, 'TLS',
            'electreefiautomation@gmail.com', 'znuj skeu xwiw eeaw', 'electreefiautomation@gmail.com',
            'TechPerspect Quality Engineering', '[TechPerspect Automation] Scheduled Test Execution Report',
            'amit.sheoran@techperspect.com, anup.kumar@techperspect.com', 1, ?, 'system_seed'
        )
        """, (datetime.now().isoformat(),))

    
    # 14. Email Templates table (Client-wise and System)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS email_templates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        template_key TEXT NOT NULL UNIQUE,
        template_name TEXT NOT NULL,
        client_name TEXT NOT NULL,
        project_id INTEGER,
        subject_template TEXT NOT NULL,
        html_body TEXT NOT NULL,
        text_body TEXT,
        available_tokens TEXT NOT NULL,
        is_active INTEGER NOT NULL DEFAULT 1,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        updated_by TEXT
    )
    """)

    # Seed default client-wise and system templates if missing, and upgrade old stock HTML lacking platform_label
    for t_key, t_data in DEFAULT_EMAIL_TEMPLATES.items():
        cursor.execute("SELECT id, html_body FROM email_templates WHERE template_key = ?", (t_key,))
        existing_tpl = cursor.fetchone()
        now_iso = datetime.now().isoformat()
        if not existing_tpl:
            cursor.execute("""
            INSERT INTO email_templates (
                template_key, template_name, client_name, project_id,
                subject_template, html_body, text_body, available_tokens,
                is_active, created_at, updated_at, updated_by
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?, 'system_seed')
            """, (
                t_key, t_data["template_name"], t_data["client_name"], t_data["project_id"],
                t_data["subject_template"], t_data["html_body"], t_data.get("text_body", ""),
                t_data.get("available_tokens", ""), now_iso, now_iso
            ))
        elif t_key != "smtp_test" and (
            "{platform_label}" not in (existing_tpl["html_body"] or "")
            or "{attachment_notice}" not in (existing_tpl["html_body"] or "")
        ):
            cursor.execute("""
            UPDATE email_templates
            SET html_body = ?, available_tokens = ?, updated_at = ?, updated_by = 'system_upgrade'
            WHERE id = ?
            """, (t_data["html_body"], t_data.get("available_tokens", ""), now_iso, existing_tpl["id"]))

    # 16-19. Device Lab (real Appium execution on physical devices) + column migrations
    migrate_device_lab_schema(cursor)

    conn.commit()

    # Seed Default Roles
    now_str = datetime.now().isoformat()
    roles_data = [
        ("super_admin", "Super Administrator with full platform, user, and project access"),
        ("admin", "Administrator with full Super Admin platform, user, and project access"),
        ("team_member", "Normal Team Member with read and execution access to assigned projects")
    ]
    for r_name, r_desc in roles_data:
        cursor.execute("SELECT id FROM roles WHERE name = ?", (r_name,))
        if not cursor.fetchone():
            cursor.execute("INSERT INTO roles (name, description, created_at) VALUES (?, ?, ?)",
                           (r_name, r_desc, now_str))

    # Seed Default Projects
    projects_data = [
        ("chargein", "Charge_IN (Mahindra)", "Mahindra EV charging infrastructure portal and Phase 3 mobile application", "⚡", "Mahindra & Mahindra"),
        ("vida", "VIDA World Hero", "Hero MotoCorp VIDA smart mobility and fleet charging operations", "🛵", "Hero MotoCorp"),
        ("electreefi", "ElectreeFi Core CMS", "ElectreeFi Central Management System and EV charging station backend", "🌐", "ElectreeFi Networks")
    ]
    for p_key, p_name, p_desc, p_icon, p_client in projects_data:
        cursor.execute("SELECT id FROM projects WHERE key = ?", (p_key,))
        if not cursor.fetchone():
            cursor.execute("""
            INSERT INTO projects (key, name, description, icon, client_name, is_active, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, 1, ?, ?)
            """, (p_key, p_name, p_desc, p_icon, p_client, now_str, now_str))

    # Seed Initial Super Admins
    super_admin_role_id = cursor.execute("SELECT id FROM roles WHERE name = 'super_admin'").fetchone()[0]

    super_admins = [
        {
            "name": "Amit Sheoran",
            "email": "amit.sheoran@techperspect.com",
            "initial_password": "Admin@123",
            "department": "Quality Assurance Leadership"
        },
        {
            "name": "Anup Kumar",
            "email": "anup.kumar@techperspect.com",
            "initial_password": "Anup@123",
            "department": "Automation Architecture"
        }
    ]

    for sa in super_admins:
        cursor.execute("SELECT id FROM users WHERE email = ?", (sa["email"],))
        existing = cursor.fetchone()
        if not existing:
            hashed_pw = generate_password_hash(sa["initial_password"], method="pbkdf2:sha256:600000")
            cursor.execute("""
            INSERT INTO users (name, email, password_hash, role_id, is_active, must_change_password, department, created_at, updated_at)
            VALUES (?, ?, ?, ?, 1, 1, ?, ?, ?)
            """, (sa["name"], sa["email"], hashed_pw, super_admin_role_id, sa["department"], now_str, now_str))
            user_id = cursor.lastrowid
            
            # Super admin gets all project assignments by default
            cursor.execute("SELECT id FROM projects")
            all_projs = cursor.fetchall()
            for p in all_projs:
                cursor.execute("""
                INSERT OR IGNORE INTO user_project_assignments (user_id, project_id, assigned_at, assigned_by)
                VALUES (?, ?, ?, 'System Bootstrap')
                """, (user_id, p["id"], now_str))

    conn.commit()
    conn.close()
    print("[DB INIT] Database successfully initialized and seeded with Super Admins and Projects.")

def _add_column_if_missing(cursor, table, column, ddl):
    cols = {r[1] for r in cursor.execute(f"PRAGMA table_info({table})").fetchall()}
    if column not in cols:
        cursor.execute(f"ALTER TABLE {table} ADD COLUMN {column} {ddl}")


def migrate_device_lab_schema(cursor):
    """Idempotent schema for the Device Lab (device nodes, devices, device jobs, commands)
    plus additive columns on test_cases and cron_jobs. Safe to run on every boot."""
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS device_nodes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        token_hash TEXT NOT NULL,
        host_os TEXT,
        appium_status TEXT DEFAULT 'unknown',
        agent_version TEXT,
        last_seen_at TEXT,
        is_active INTEGER NOT NULL DEFAULT 1,
        created_by TEXT,
        created_at TEXT NOT NULL
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        node_id INTEGER NOT NULL,
        udid TEXT NOT NULL,
        platform TEXT NOT NULL,
        model TEXT,
        os_version TEXT,
        connection TEXT DEFAULT 'usb',
        status TEXT NOT NULL DEFAULT 'offline',
        last_seen_at TEXT,
        UNIQUE (node_id, udid),
        FOREIGN KEY (node_id) REFERENCES device_nodes(id) ON DELETE CASCADE
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS device_jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        run_id TEXT NOT NULL,
        node_id INTEGER NOT NULL,
        device_id INTEGER NOT NULL,
        platform TEXT NOT NULL,
        payload_json TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'queued',
        source TEXT NOT NULL DEFAULT 'orchestrator',
        cron_history_id INTEGER,
        result_json TEXT,
        log_text TEXT DEFAULT '',
        error TEXT,
        created_at TEXT NOT NULL,
        started_at TEXT,
        finished_at TEXT,
        FOREIGN KEY (node_id) REFERENCES device_nodes(id) ON DELETE CASCADE,
        FOREIGN KEY (device_id) REFERENCES devices(id) ON DELETE CASCADE
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS device_commands (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        node_id INTEGER NOT NULL,
        device_udid TEXT,
        type TEXT NOT NULL,
        args_json TEXT DEFAULT '{}',
        status TEXT NOT NULL DEFAULT 'pending',
        result_json TEXT,
        created_by TEXT,
        created_at TEXT NOT NULL,
        finished_at TEXT,
        FOREIGN KEY (node_id) REFERENCES device_nodes(id) ON DELETE CASCADE
    )
    """)
    _add_column_if_missing(cursor, "devices", "battery_level", "INTEGER")
    _add_column_if_missing(cursor, "devices", "charging", "INTEGER")
    _add_column_if_missing(cursor, "devices", "screen", "TEXT")
    _add_column_if_missing(cursor, "devices", "wda_status", "TEXT")   # iPhone: ready / not_running / locked
    _add_column_if_missing(cursor, "devices", "unlock_pin", "TEXT")   # test-phone screen PIN, never returned to the UI
    _add_column_if_missing(cursor, "test_cases", "pytest_nodeid", "TEXT")
    _add_column_if_missing(cursor, "test_cases", "platform", "TEXT")
    _add_column_if_missing(cursor, "test_cases", "qa_spec", "TEXT")   # JSON: report-ready 9-field spec from the code catalog
    _add_column_if_missing(cursor, "cron_jobs", "device_id", "INTEGER")
    _add_column_if_missing(cursor, "cron_jobs", "platform", "TEXT")
    _add_column_if_missing(cursor, "cron_jobs", "email_dispatch_time", "TEXT")
    # Pre-requisite test data (web login / app login) per client + platform, used by every run
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS test_data_profiles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_key TEXT NOT NULL,
        platform TEXT NOT NULL,
        data_json TEXT NOT NULL DEFAULT '{}',
        updated_by TEXT,
        updated_at TEXT,
        verified_by TEXT,
        verified_at TEXT,
        UNIQUE(project_key, platform)
    )
    """)
    # 'manual' = written test case imported from Excel, no automation yet (never run, counted as not automated)
    _add_column_if_missing(cursor, "test_cases", "automation_status", "TEXT")
    # Each Device Node (PC) belongs to one user: the Orchestrator only offers a user their own PCs/phones
    _add_column_if_missing(cursor, "device_nodes", "owner_user_id", "INTEGER")
    cursor.execute("""UPDATE device_nodes SET owner_user_id =
                      (SELECT u.id FROM users u WHERE LOWER(u.email) = LOWER(device_nodes.created_by))
                      WHERE owner_user_id IS NULL""")
    # Team members' own test data (their CMS / app login). Admins and cron runs use test_data_profiles.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_test_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        project_key TEXT NOT NULL,
        platform TEXT NOT NULL,
        data_json TEXT NOT NULL DEFAULT '{}',
        updated_at TEXT,
        verified_at TEXT,
        UNIQUE(user_id, project_key, platform)
    )
    """)


def ensure_device_lab_schema():
    """Runs ONLY the additive Device Lab migration. Called by unified_server at startup
    (init_database() itself is not run on boot)."""
    conn = get_db_connection()
    try:
        migrate_device_lab_schema(conn.cursor())
        conn.commit()
    finally:
        conn.close()


# Helper queries for auth & RBAC
def get_user_by_email(email):
    """Fetches user record along with role name by email."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT u.*, r.name as role_name
    FROM users u
    JOIN roles r ON u.role_id = r.id
    WHERE LOWER(u.email) = LOWER(?)
    """, (email.strip(),))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

def get_user_by_id(user_id):
    """Fetches user record along with role name by user_id."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT u.*, r.name as role_name
    FROM users u
    JOIN roles r ON u.role_id = r.id
    WHERE u.id = ?
    """, (user_id,))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None

def get_user_assigned_projects(user_id):
    """Returns list of project dictionaries assigned to user. If Admin/Super Admin, returns all active projects."""
    user = get_user_by_id(user_id)
    if not user:
        return []
    
    conn = get_db_connection()
    cursor = conn.cursor()
    if user["role_name"] in ("super_admin", "admin"):
        cursor.execute("SELECT * FROM projects WHERE is_active = 1 ORDER BY name ASC")
    else:
        cursor.execute("""
        SELECT p.*
        FROM projects p
        JOIN user_project_assignments upa ON p.id = upa.project_id
        WHERE upa.user_id = ? AND p.is_active = 1
        ORDER BY p.name ASC
        """, (user_id,))
    projects = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return projects

def get_user_assigned_project_ids(user_id):
    """Returns list of active project IDs accessible by the user."""
    return [p["id"] for p in get_user_assigned_projects(user_id)]

def is_user_assigned_to_project(user_id, project_key):
    """Checks whether user has access to a project key. Admins and Super Admins always have access."""
    user = get_user_by_id(user_id)
    if not user:
        return False
    if user["role_name"] in ("super_admin", "admin"):
        return True
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT 1
    FROM projects p
    JOIN user_project_assignments upa ON p.id = upa.project_id
    WHERE upa.user_id = ? AND LOWER(p.key) = LOWER(?) AND p.is_active = 1
    """, (user_id, project_key.strip()))
    result = cursor.fetchone()
    conn.close()
    return bool(result)

def log_audit(action, user=None, project_name=None, entity_type=None, entity_id=None, details=None, ip_address=None):
    """Records an audit event in the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    now_str = datetime.now().isoformat()
    u_id = user["id"] if user else None
    u_name = user["name"] if user else "Anonymous / System"
    u_email = user["email"] if user else "system"
    cursor.execute("""
    INSERT INTO audit_logs (user_id, user_name, user_email, action, entity_type, entity_id, project_name, details, ip_address, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (u_id, u_name, u_email, action, entity_type, str(entity_id) if entity_id else None, project_name, details, ip_address, now_str))
    conn.commit()
    conn.close()

def get_smtp_settings():
    """Retrieves current SMTP configuration settings as a dict."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM smtp_settings WHERE id = 1")
    row = cursor.fetchone()
    conn.close()
    if row:
        return dict(row)
    return {
        "id": 1,
        "smtp_host": "smtp.gmail.com",
        "smtp_port": 587,
        "authentication_required": 1,
        "security_type": "TLS",
        "username": "electreefiautomation@gmail.com",
        "password": "znuj skeu xwiw eeaw",
        "from_email": "electreefiautomation@gmail.com",
        "from_name": "TechPerspect Quality Engineering",
        "default_subject": "[TechPerspect Automation] Scheduled Test Execution Report",
        "default_to_emails": "amit.sheoran@techperspect.com, anup.kumar@techperspect.com",
        "is_active": 1,
        "last_tested_at": None,
        "last_test_status": None,
        "last_test_error": None,
        "updated_at": None,
        "updated_by": None
    }

def update_smtp_settings(settings, updated_by="system"):
    """Updates the SMTP gateway configuration."""
    conn = get_db_connection()
    cursor = conn.cursor()
    now_str = datetime.now().isoformat()
    cursor.execute("""
    UPDATE smtp_settings
    SET smtp_host = ?,
        smtp_port = ?,
        authentication_required = ?,
        security_type = ?,
        username = ?,
        password = ?,
        from_email = ?,
        from_name = ?,
        default_subject = ?,
        default_to_emails = ?,
        is_active = ?,
        updated_at = ?,
        updated_by = ?
    WHERE id = 1
    """, (
        settings.get("smtp_host", "smtp.gmail.com").strip(),
        int(settings.get("smtp_port", 587)),
        1 if settings.get("authentication_required") in [1, True, "1", "true"] else 0,
        settings.get("security_type", "TLS").strip(),
        settings.get("username", "").strip(),
        settings.get("password", ""),
        settings.get("from_email", "").strip(),
        settings.get("from_name", "TechPerspect Quality Engineering").strip(),
        settings.get("default_subject", "[TechPerspect Automation] Scheduled Test Execution Report").strip(),
        settings.get("default_to_emails", "").strip(),
        1 if settings.get("is_active", 1) in [1, True, "1", "true"] else 0,
        now_str,
        updated_by
    ))
    conn.commit()
    conn.close()
    return True

def update_smtp_test_status(status, error_message=None):
    """Records the outcome of an SMTP test connection."""
    conn = get_db_connection()
    cursor = conn.cursor()
    now_str = datetime.now().isoformat()
    cursor.execute("""
    UPDATE smtp_settings
    SET last_tested_at = ?,
        last_test_status = ?,
        last_test_error = ?
    WHERE id = 1
    """, (now_str, status, error_message))
    conn.commit()
    conn.close()



def get_default_email_templates():
    """Returns factory default templates."""
    return DEFAULT_EMAIL_TEMPLATES

def get_all_email_templates():
    """Retrieves all registered email templates."""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("""
        SELECT et.*, p.name as project_name, p.key as project_key
        FROM email_templates et
        LEFT JOIN projects p ON et.project_id = p.id
        ORDER BY et.id ASC
    """)
    rows = [dict(r) for r in c.fetchall()]
    conn.close()
    return rows

def get_email_template_by_id(template_id):
    """Retrieves a single email template by its database ID."""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("""
        SELECT et.*, p.name as project_name, p.key as project_key
        FROM email_templates et
        LEFT JOIN projects p ON et.project_id = p.id
        WHERE et.id = ?
    """, (template_id,))
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def get_email_template_by_key(template_key):
    """Retrieves a single email template by its unique key."""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("""
        SELECT et.*, p.name as project_name, p.key as project_key
        FROM email_templates et
        LEFT JOIN projects p ON et.project_id = p.id
        WHERE et.template_key = ?
    """, (template_key,))
    row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def get_email_template_for_project(project_id=None, project_key=None):
    """
    Finds the best matching client-wise email template for a given project.
    Falls back to 'default' template if no project-specific template exists.
    """
    conn = get_db_connection()
    c = conn.cursor()
    row = None
    if project_id:
        c.execute("SELECT * FROM email_templates WHERE project_id = ? AND is_active = 1", (project_id,))
        row = c.fetchone()
    if not row and project_key:
        c.execute("SELECT * FROM email_templates WHERE template_key = ? AND is_active = 1", (str(project_key).lower().strip(),))
        row = c.fetchone()
    if not row:
        c.execute("SELECT * FROM email_templates WHERE template_key = 'default' AND is_active = 1")
        row = c.fetchone()
    conn.close()
    return dict(row) if row else None

def update_email_template(template_id, subject_template, html_body, text_body=None, updated_by="admin"):
    """Updates the subject and body of an email template."""
    conn = get_db_connection()
    c = conn.cursor()
    now_str = datetime.now().isoformat()
    c.execute("""
        UPDATE email_templates
        SET subject_template = ?,
            html_body = ?,
            text_body = ?,
            updated_at = ?,
            updated_by = ?
        WHERE id = ?
    """, (subject_template.strip(), html_body.strip(), (text_body or "").strip(), now_str, updated_by, template_id))
    conn.commit()
    conn.close()
    return True

def reset_email_template(template_id, updated_by="admin"):
    """Resets an email template back to its factory default content."""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT template_key FROM email_templates WHERE id = ?", (template_id,))
    row = c.fetchone()
    if not row:
        conn.close()
        return False, "Template not found"
    
    t_key = row["template_key"]
    if t_key not in DEFAULT_EMAIL_TEMPLATES:
        conn.close()
        return False, "No factory default defined for this template key"
    
    def_data = DEFAULT_EMAIL_TEMPLATES[t_key]
    now_str = datetime.now().isoformat()
    c.execute("""
        UPDATE email_templates
        SET subject_template = ?,
            html_body = ?,
            text_body = ?,
            updated_at = ?,
            updated_by = ?
        WHERE id = ?
    """, (
        def_data["subject_template"],
        def_data["html_body"],
        def_data.get("text_body", ""),
        now_str,
        f"{updated_by}_reset",
        template_id
    ))
    conn.commit()
    conn.close()
    return True, None

CLIENT_REPORT_FOLDERS = {
    "electreefi": "ElectreeFi",
    "electreefi_cms": "ElectreeFi",
    "vida": "Vida",
    "hero": "Vida",
    "chargein": "Charge_IN",
    "mahindra": "Charge_IN",
}


def get_client_report_folder_name(project_key):
    """Maps a project key to its standardized client report directory name under Reports/."""
    clean = str(project_key or "electreefi").strip().lower()
    if clean in CLIENT_REPORT_FOLDERS:
        return CLIENT_REPORT_FOLDERS[clean]
    for key_part, folder in CLIENT_REPORT_FOLDERS.items():
        if key_part in clean:
            return folder
    return clean.title() or "General"


if __name__ == "__main__":
    init_database()
