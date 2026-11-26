"""
TechPerspect Automation Platform Admin & User APIs
Contains Flask Blueprints for Authentication, Super Admin operations,
and Normal Team Member project-isolated workflows.
"""

from datetime import datetime
from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for
import db_manager
import auth_service

# Define Blueprints
auth_bp = Blueprint("auth_bp", __name__)
admin_bp = Blueprint("admin_bp", __name__)
user_bp = Blueprint("user_bp", __name__)

# ==============================================================================
# 1. AUTHENTICATION BLUEPRINT (Login, Logout, Password Change)
# ==============================================================================

@auth_bp.route("/api/auth/login", methods=["POST"])
def api_login():
    data = request.get_json() or {}
    email = data.get("email", "").strip()
    password = data.get("password", "")
    ip_addr = request.remote_addr or request.headers.get("X-Forwarded-For", "127.0.0.1")

    user, error_msg = auth_service.authenticate_user(email, password, ip_address=ip_addr)
    if not user:
        return jsonify({"success": False, "error": error_msg}), 401

    # Populate session
    session.permanent = True
    session["user_id"] = user["id"]
    session["user_name"] = user["name"]
    session["user_email"] = user["email"]
    session["role"] = user["role_name"]

    # Role-based redirect target
    redirect_target = "/super-admin" if user["role_name"] == "super_admin" else "/app"

    return jsonify({
        "success": True,
        "message": f"Welcome back, {user['name']}!",
        "redirect_url": redirect_target,
        "must_change_password": bool(user["must_change_password"]),
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "role": user["role_name"],
            "department": user.get("department", "QA")
        }
    })

@auth_bp.route("/api/auth/logout", methods=["POST", "GET"])
def api_logout():
    user = auth_service.get_current_user()
    if user:
        db_manager.log_audit("USER_LOGOUT", user=user, details="User initiated logout.", ip_address=request.remote_addr)
    session.clear()
    if request.method == "GET":
        return redirect(url_for("login_page"))
    return jsonify({"success": True, "redirect_url": "/login"})

@auth_bp.route("/api/auth/change-password", methods=["POST"])
@auth_service.login_required
def api_change_password():
    user = auth_service.get_current_user()
    data = request.get_json() or {}
    old_pw = data.get("old_password", "")
    new_pw = data.get("new_password", "")

    ok, msg = auth_service.change_password_service(user["id"], old_pw, new_pw)
    if not ok:
        return jsonify({"success": False, "error": msg}), 400
    return jsonify({"success": True, "message": "Password updated successfully."})

# ==============================================================================
# 2. SUPER ADMIN API BLUEPRINT (System & Team Management)
# ==============================================================================

@admin_bp.route("/api/admin/dashboard-stats", methods=["GET"])
@auth_service.super_admin_required
def api_admin_dashboard_stats():
    conn = db_manager.get_db_connection()
    c = conn.cursor()

    total_projects = c.execute("SELECT count(*) FROM projects").fetchone()[0]
    active_projects = c.execute("SELECT count(*) FROM projects WHERE is_active = 1").fetchone()[0]

    total_users = c.execute("SELECT count(*) FROM users").fetchone()[0]
    active_users = c.execute("SELECT count(*) FROM users WHERE is_active = 1").fetchone()[0]
    inactive_users = total_users - active_users

    total_test_cases = c.execute("SELECT count(*) FROM test_cases").fetchone()[0]
    active_test_cases = c.execute("SELECT count(*) FROM test_cases WHERE is_active = 1").fetchone()[0]
    total_modules = c.execute("SELECT count(*) FROM test_modules").fetchone()[0]

    total_executions = c.execute("SELECT count(*) FROM test_execution_history").fetchone()[0]
    passed_executions = c.execute("SELECT COALESCE(sum(passed_count), 0) FROM test_execution_history").fetchone()[0]
    failed_executions = c.execute("SELECT COALESCE(sum(failed_count), 0) FROM test_execution_history").fetchone()[0]

    # Project-wise test case breakdown
    c.execute("""
    SELECT p.id, p.key, p.name, p.icon, count(tc.id) as test_count
    FROM projects p
    LEFT JOIN test_cases tc ON p.id = tc.project_id
    GROUP BY p.id
    ORDER BY test_count DESC
    """)
    projects_breakdown = [dict(row) for row in c.fetchall()]

    # Recent 10 audit logs
    c.execute("""
    SELECT id, user_name, user_email, action, details, created_at
    FROM audit_logs
    ORDER BY id DESC
    LIMIT 10
    """)
    recent_audits = [dict(row) for row in c.fetchall()]

    conn.close()

    return jsonify({
        "success": True,
        "stats": {
            "total_projects": total_projects,
            "active_projects": active_projects,
            "total_users": total_users,
            "active_users": active_users,
            "inactive_users": inactive_users,
            "total_test_cases": total_test_cases,
            "active_test_cases": active_test_cases,
            "total_modules": total_modules,
            "total_executions": total_executions,
            "passed_tests": passed_executions,
            "failed_tests": failed_executions,
            "projects_breakdown": projects_breakdown,
            "recent_audits": recent_audits
        }
    })

@admin_bp.route("/api/admin/users", methods=["GET"])
@auth_service.super_admin_required
def api_admin_list_users():
    conn = db_manager.get_db_connection()
    c = conn.cursor()

    c.execute("""
    SELECT u.id, u.name, u.email, u.role_id, r.name as role_name, u.is_active,
           u.must_change_password, u.department, u.created_at, u.last_login_at
    FROM users u
    JOIN roles r ON u.role_id = r.id
    ORDER BY u.id ASC
    """)
    users_raw = [dict(row) for row in c.fetchall()]

    # Fetch assigned projects for each user
    for u in users_raw:
        c.execute("""
        SELECT p.id, p.key, p.name, p.icon
        FROM projects p
        JOIN user_project_assignments upa ON p.id = upa.project_id
        WHERE upa.user_id = ?
        ORDER BY p.name ASC
        """, (u["id"],))
        u["assigned_projects"] = [dict(p) for p in c.fetchall()]

    conn.close()
    return jsonify({"success": True, "users": users_raw})

@admin_bp.route("/api/admin/users", methods=["POST"])
@auth_service.super_admin_required
def api_admin_create_user():
    current_u = auth_service.get_current_user()
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "")
    role_name = data.get("role", "team_member")
    project_ids = data.get("project_ids", [])
    dept = data.get("department", "Quality Assurance")

    ok, result_or_err = auth_service.create_user_service(
        name=name,
        email=email,
        password=password,
        role_name=role_name,
        project_ids=project_ids,
        department=dept,
        creator_user=current_u
    )

    if not ok:
        return jsonify({"success": False, "error": result_or_err}), 400
    return jsonify({"success": True, "message": "User registered successfully.", "user": result_or_err})

@admin_bp.route("/api/admin/users/<int:user_id>", methods=["PUT"])
@auth_service.super_admin_required
def api_admin_update_user(user_id):
    current_u = auth_service.get_current_user()
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    is_active = data.get("is_active", True)
    role_name = data.get("role")
    project_ids = data.get("project_ids")
    dept = data.get("department")

    ok, msg = auth_service.update_user_service(
        user_id=user_id,
        name=name,
        is_active=is_active,
        role_name=role_name,
        project_ids=project_ids,
        department=dept,
        updater_user=current_u
    )

    if not ok:
        return jsonify({"success": False, "error": msg}), 400
    return jsonify({"success": True, "message": msg})

@admin_bp.route("/api/admin/users/<int:user_id>", methods=["DELETE"])
@auth_service.super_admin_required
def api_admin_delete_user(user_id):
    current_u = auth_service.get_current_user()
    conn = db_manager.get_db_connection()
    c = conn.cursor()

    c.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    target = c.fetchone()
    if not target:
        conn.close()
        return jsonify({"success": False, "error": "User not found."}), 404
    
    if target["email"] in ["amit.sheoran@techperspect.com", "anup.kumar@techperspect.com"]:
        conn.close()
        return jsonify({"success": False, "error": "Cannot delete primary Super Administrator accounts."}), 400

    c.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()

    db_manager.log_audit(
        "USER_DELETED",
        user=current_u,
        entity_type="User",
        entity_id=user_id,
        details=f"Deleted user account: {target['name']} ({target['email']})"
    )

    return jsonify({"success": True, "message": f"User '{target['name']}' deleted successfully."})

@admin_bp.route("/api/admin/users/<int:user_id>/reset-password", methods=["POST"])
@auth_service.super_admin_required
def api_admin_reset_password(user_id):
    current_u = auth_service.get_current_user()
    data = request.get_json() or {}
    new_pw = data.get("new_password", "").strip()

    ok, msg = auth_service.reset_password_service(user_id, new_pw, resetter_user=current_u)
    if not ok:
        return jsonify({"success": False, "error": msg}), 400
    return jsonify({"success": True, "message": msg})

@admin_bp.route("/api/admin/projects", methods=["GET"])
@auth_service.super_admin_required
def api_admin_list_projects():
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("""
    SELECT p.*,
           (SELECT count(*) FROM test_cases tc WHERE tc.project_id = p.id) as test_case_count,
           (SELECT count(*) FROM test_modules tm WHERE tm.project_id = p.id) as module_count,
           (SELECT count(*) FROM user_project_assignments upa WHERE upa.project_id = p.id) as user_count
    FROM projects p
    ORDER BY p.id ASC
    """)
    projects = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify({"success": True, "projects": projects})

@admin_bp.route("/api/admin/projects", methods=["POST"])
@auth_service.super_admin_required
def api_admin_create_project():
    current_u = auth_service.get_current_user()
    data = request.get_json() or {}

    key = data.get("key", "").strip().lower()
    name = data.get("name", "").strip()
    desc = data.get("description", "").strip()
    icon = data.get("icon", "🚀").strip()
    client = data.get("client_name", "").strip()

    if not key or not name:
        return jsonify({"success": False, "error": "Project Key and Project Name are required."}), 400

    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM projects WHERE LOWER(key) = LOWER(?)", (key,))
    if c.fetchone():
        conn.close()
        return jsonify({"success": False, "error": f"Project key '{key}' already exists."}), 400

    now_str = datetime.now().isoformat()
    c.execute("""
    INSERT INTO projects (key, name, description, icon, client_name, is_active, created_at, updated_at)
    VALUES (?, ?, ?, ?, ?, 1, ?, ?)
    """, (key, name, desc, icon, client, now_str, now_str))
    p_id = c.lastrowid

    # Auto-assign to Super Admins
    c.execute("SELECT id FROM users WHERE role_id = (SELECT id FROM roles WHERE name = 'super_admin')")
    sa_users = c.fetchall()
    for sa in sa_users:
        c.execute("""
        INSERT OR IGNORE INTO user_project_assignments (user_id, project_id, assigned_at, assigned_by)
        VALUES (?, ?, ?, 'System')
        """, (sa[0], p_id, now_str))

    conn.commit()
    conn.close()

    db_manager.log_audit("PROJECT_CREATED", user=current_u, entity_type="Project", entity_id=p_id, project_name=name, details=f"Created project {name} (Key: {key}).")

    return jsonify({"success": True, "message": "Project created successfully.", "project": {"id": p_id, "key": key, "name": name}})

@admin_bp.route("/api/admin/projects/<int:project_id>", methods=["PUT"])
@auth_service.super_admin_required
def api_admin_update_project(project_id):
    current_u = auth_service.get_current_user()
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    desc = data.get("description", "").strip()
    icon = data.get("icon", "🚀").strip()
    client = data.get("client_name", "").strip()
    is_active = data.get("is_active", True)

    conn = db_manager.get_db_connection()
    c = conn.cursor()
    now_str = datetime.now().isoformat()
    c.execute("""
    UPDATE projects
    SET name = ?, description = ?, icon = ?, client_name = ?, is_active = ?, updated_at = ?
    WHERE id = ?
    """, (name, desc, icon, client, 1 if is_active else 0, now_str, project_id))
    conn.commit()
    conn.close()

    db_manager.log_audit("PROJECT_UPDATED", user=current_u, entity_type="Project", entity_id=project_id, project_name=name, details=f"Updated project ID {project_id}.")
    return jsonify({"success": True, "message": "Project updated successfully."})

@admin_bp.route("/api/admin/test-cases", methods=["GET"])
@auth_service.super_admin_required
def api_admin_list_test_cases():
    project_id = request.args.get("project_id")
    module_id = request.args.get("module_id")
    framework = request.args.get("framework", "").strip().lower()
    search = request.args.get("search", "").strip()

    conn = db_manager.get_db_connection()
    c = conn.cursor()

    query = """
    SELECT tc.*, p.name as project_name, p.key as project_key, tm.name as module_name, tm.icon as module_icon
    FROM test_cases tc
    JOIN projects p ON tc.project_id = p.id
    LEFT JOIN test_modules tm ON tc.module_id = tm.id
    WHERE 1=1
    """
    params = []
    if project_id:
        query += " AND tc.project_id = ?"
        params.append(project_id)
    if module_id:
        query += " AND tc.module_id = ?"
        params.append(module_id)
    if framework:
        query += " AND LOWER(tc.framework) = ?"
        params.append(framework)
    if search:
        query += " AND (tc.code LIKE ? OR tc.name LIKE ? OR tc.description LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])

    query += " ORDER BY tc.id DESC LIMIT 300"
    c.execute(query, params)
    cases = [dict(row) for row in c.fetchall()]
    conn.close()

    return jsonify({"success": True, "test_cases": cases, "count": len(cases)})

@admin_bp.route("/api/admin/test-cases", methods=["POST"])
@auth_service.super_admin_required
def api_admin_create_test_case():
    current_u = auth_service.get_current_user()
    data = request.get_json() or {}

    project_id = data.get("project_id")
    module_id = data.get("module_id")
    code = data.get("code", "").strip()
    name = data.get("name", "").strip()
    desc = data.get("description", "").strip()
    fw = data.get("framework", "robot").strip()
    suite = data.get("suite_file", "").strip()
    tags = data.get("tags", "P1").strip()

    if not project_id or not code or not name:
        return jsonify({"success": False, "error": "Project, Test Code, and Name are required."}), 400

    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM test_cases WHERE project_id = ? AND LOWER(code) = LOWER(?)", (project_id, code))
    if c.fetchone():
        conn.close()
        return jsonify({"success": False, "error": f"Test case code '{code}' already exists in this project."}), 400

    now_str = datetime.now().isoformat()
    c.execute("""
    INSERT INTO test_cases (project_id, module_id, code, name, description, framework, suite_file, target_tags, is_active, created_at, updated_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?)
    """, (project_id, module_id, code, name, desc, fw, suite, tags, now_str, now_str))
    tc_id = c.lastrowid
    conn.commit()
    conn.close()

    db_manager.log_audit("TEST_CASE_CREATED", user=current_u, entity_type="TestCase", entity_id=tc_id, details=f"Created test case {code} - {name}")
    return jsonify({"success": True, "message": "Test case created successfully.", "id": tc_id})

@admin_bp.route("/api/admin/test-cases/<int:tc_id>", methods=["PUT"])
@auth_service.super_admin_required
def api_admin_update_test_case(tc_id):
    current_u = auth_service.get_current_user()
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    desc = data.get("description", "").strip()
    tags = data.get("tags", "P1").strip()
    is_active = data.get("is_active", True)
    module_id = data.get("module_id")

    conn = db_manager.get_db_connection()
    c = conn.cursor()
    now_str = datetime.now().isoformat()
    c.execute("""
    UPDATE test_cases
    SET name = ?, description = ?, target_tags = ?, is_active = ?, module_id = COALESCE(?, module_id), updated_at = ?
    WHERE id = ?
    """, (name, desc, tags, 1 if is_active else 0, module_id, now_str, tc_id))
    conn.commit()
    conn.close()

    db_manager.log_audit("TEST_CASE_UPDATED", user=current_u, entity_type="TestCase", entity_id=tc_id, details=f"Updated test case ID {tc_id}")
    return jsonify({"success": True, "message": "Test case updated successfully."})

@admin_bp.route("/api/admin/test-cases/<int:tc_id>", methods=["DELETE"])
@auth_service.super_admin_required
def api_admin_delete_test_case(tc_id):
    current_u = auth_service.get_current_user()
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("DELETE FROM test_cases WHERE id = ?", (tc_id,))
    conn.commit()
    conn.close()

    db_manager.log_audit("TEST_CASE_DELETED", user=current_u, entity_type="TestCase", entity_id=tc_id, details=f"Deleted test case ID {tc_id}")
    return jsonify({"success": True, "message": "Test case deleted successfully."})

@admin_bp.route("/api/admin/modules", methods=["GET"])
@auth_service.super_admin_required
def api_admin_list_modules():
    project_id = request.args.get("project_id")
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    if project_id:
        c.execute("""
        SELECT tm.*, p.name as project_name, (SELECT count(*) FROM test_cases tc WHERE tc.module_id = tm.id) as test_count
        FROM test_modules tm
        JOIN projects p ON tm.project_id = p.id
        WHERE tm.project_id = ?
        ORDER BY tm.name ASC
        """, (project_id,))
    else:
        c.execute("""
        SELECT tm.*, p.name as project_name, (SELECT count(*) FROM test_cases tc WHERE tc.module_id = tm.id) as test_count
        FROM test_modules tm
        JOIN projects p ON tm.project_id = p.id
        ORDER BY p.name ASC, tm.name ASC
        """)
    mods = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify({"success": True, "modules": mods})

@admin_bp.route("/api/admin/audit-logs", methods=["GET"])
@auth_service.super_admin_required
def api_admin_list_audit_logs():
    limit = min(int(request.args.get("limit", 100)), 500)
    conn = db_manager.get_db_connection()
    c = conn.cursor()
    c.execute("""
    SELECT *
    FROM audit_logs
    ORDER BY id DESC
    LIMIT ?
    """, (limit,))
    logs = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify({"success": True, "audit_logs": logs})

# ==============================================================================
# 3. NORMAL USER API BLUEPRINT (Assigned Project Isolation & Execution Only)
# ==============================================================================

@user_bp.route("/api/user/profile", methods=["GET"])
@auth_service.login_required
def api_user_profile():
    user = auth_service.get_current_user()
    projects = db_manager.get_user_assigned_projects(user["id"])
    return jsonify({
        "success": True,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "role": user["role_name"],
            "department": user.get("department", "QA"),
            "must_change_password": bool(user["must_change_password"])
        },
        "assigned_projects": projects
    })

@user_bp.route("/api/user/projects", methods=["GET"])
@auth_service.login_required
def api_user_list_projects():
    user = auth_service.get_current_user()
    projects = db_manager.get_user_assigned_projects(user["id"])
    return jsonify({"success": True, "projects": projects})

@user_bp.route("/api/user/projects/<project_key>/test-cases", methods=["GET"])
@auth_service.project_access_required(project_param="project_key")
def api_user_list_project_test_cases(project_key):
    """Enforces strict project isolation. Returns test cases only for the authorized project."""
    conn = db_manager.get_db_connection()
    c = conn.cursor()

    c.execute("SELECT id, name FROM projects WHERE LOWER(key) = LOWER(?)", (project_key,))
    p_row = c.fetchone()
    if not p_row:
        conn.close()
        return jsonify({"success": False, "error": "Project not found."}), 404
    p_id = p_row[0]

    fw = request.args.get("framework")
    query = """
    SELECT tc.id, tc.code, tc.name, tc.description, tc.framework, tc.target_tags,
           tm.name as module_name, tm.icon as module_icon
    FROM test_cases tc
    LEFT JOIN test_modules tm ON tc.module_id = tm.id
    WHERE tc.project_id = ? AND tc.is_active = 1
    """
    params = [p_id]
    if fw:
        query += " AND LOWER(tc.framework) = LOWER(?)"
        params.append(fw)
    query += " ORDER BY tc.id ASC"

    c.execute(query, params)
    cases = [dict(row) for row in c.fetchall()]
    conn.close()

    return jsonify({
        "success": True,
        "project_key": project_key,
        "project_name": p_row[1],
        "test_cases": cases,
        "count": len(cases)
    })

@user_bp.route("/api/user/projects/<project_key>/history", methods=["GET"])
@auth_service.project_access_required(project_param="project_key")
def api_user_list_project_history(project_key):
    """Returns execution history strictly for the authorized project."""
    conn = db_manager.get_db_connection()
    c = conn.cursor()

    c.execute("SELECT id FROM projects WHERE LOWER(key) = LOWER(?)", (project_key,))
    p_row = c.fetchone()
    if not p_row:
        conn.close()
        return jsonify({"success": False, "error": "Project not found."}), 404
    p_id = p_row[0]

    c.execute("""
    SELECT *
    FROM test_execution_history
    WHERE project_id = ?
    ORDER BY id DESC
    LIMIT 50
    """, (p_id,))
    history = [dict(row) for row in c.fetchall()]
    conn.close()

    return jsonify({"success": True, "project_key": project_key, "history": history})
