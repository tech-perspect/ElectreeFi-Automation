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

    conn.commit()

    # Seed Default Roles
    now_str = datetime.now().isoformat()
    roles_data = [
        ("super_admin", "Super Administrator with full platform, user, and project access"),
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
        ("gymbit", "GymBit Fitness", "Enterprise fitness and wellness gym management automation platform", "🏋️", "GymBit International"),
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
            "initial_password": "Amit@0221",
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
    """Returns list of project dictionaries assigned to user. If super_admin, returns all active projects."""
    user = get_user_by_id(user_id)
    if not user:
        return []
    
    conn = get_db_connection()
    cursor = conn.cursor()
    if user["role_name"] == "super_admin":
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

def is_user_assigned_to_project(user_id, project_key):
    """Checks whether user has access to a project key. Super admins always have access."""
    user = get_user_by_id(user_id)
    if not user:
        return False
    if user["role_name"] == "super_admin":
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

if __name__ == "__main__":
    init_database()
