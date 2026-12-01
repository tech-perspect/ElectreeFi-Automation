"""
TechPerspect Automation Platform Authentication & RBAC Service
Enforces strict domain validation (@techperspect.com), password hashing,
session authentication, and role-based access control.
"""

import re
from functools import wraps
from datetime import datetime
from flask import session, request, redirect, url_for, jsonify, abort
from werkzeug.security import generate_password_hash, check_password_hash
import db_manager

# Strict TechPerspect corporate email pattern
TECHPERSPECT_EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9_.+-]+@techperspect\.com$', re.IGNORECASE)

def validate_techperspect_email(email):
    """
    Validates that the email address is valid and strictly belongs to @techperspect.com.
    Returns (True, None) if valid, (False, error_message) if invalid.
    """
    if not email or not isinstance(email, str):
        return False, "Email address is required."
    clean_email = email.strip().lower()
    if not clean_email.endswith("@techperspect.com"):
        return False, "Invalid email domain. Only official @techperspect.com accounts are permitted."
    if not TECHPERSPECT_EMAIL_REGEX.match(clean_email):
        return False, "Invalid email format. Please provide a valid @techperspect.com address."
    return True, clean_email

def get_current_user():
    """Returns current authenticated user dictionary from database or None."""
    user_id = session.get("user_id")
    if not user_id:
        return None
    user = db_manager.get_user_by_id(user_id)
    if not user or not user["is_active"]:
        return None
    return user

def login_required(f):
    """Decorator ensuring user is authenticated and active."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user = get_current_user()
        if not user:
            if request.path.startswith("/api/"):
                return jsonify({"success": False, "error": "Authentication required. Please log in."}), 401
            return redirect(url_for("login_page", next=request.url))
        return f(*args, **kwargs)
    return decorated_function

ADMIN_ROLES = ("super_admin", "admin")

def is_admin_role_name(role_name):
    """Returns True when the role name grants full Administrator / Super Admin permissions."""
    return str(role_name or "").strip().lower() in ADMIN_ROLES

def is_admin_role(user):
    """Returns True when the given user dict holds an Administrator / Super Admin role."""
    if not user:
        return False
    return is_admin_role_name(user.get("role_name") or user.get("role"))

def super_admin_required(f):
    """Decorator ensuring user is authenticated and holds an Administrator or Super Admin role."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user = get_current_user()
        if not user:
            if request.path.startswith("/api/"):
                return jsonify({"success": False, "error": "Authentication required."}), 401
            return redirect(url_for("login_page", next=request.url))
        if not is_admin_role(user):
            if request.path.startswith("/api/"):
                return jsonify({"success": False, "error": "Forbidden: Administrator privileges required."}), 403
            return redirect("/super-admin")
        return f(*args, **kwargs)
    return decorated_function

admin_required = super_admin_required

def project_access_required(project_param="project_key"):
    """
    Decorator ensuring current user has authorization to access the specific project.
    Super Admins are automatically granted access to all projects.
    Normal users must have an active assignment in user_project_assignments.
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user = get_current_user()
            if not user:
                if request.path.startswith("/api/"):
                    return jsonify({"success": False, "error": "Authentication required."}), 401
                return redirect(url_for("login_page", next=request.url))
            
            # Admins and Super Admins have access to everything
            if is_admin_role(user):
                return f(*args, **kwargs)
            
            # Resolve project key
            proj_key = kwargs.get(project_param)
            if not proj_key:
                proj_key = request.args.get("project") or request.args.get("client") or (request.json.get("project") if request.is_json else None)
            
            if not proj_key or not db_manager.is_user_assigned_to_project(user["id"], str(proj_key)):
                if request.path.startswith("/api/"):
                    return jsonify({
                        "success": False,
                        "error": f"Access Denied: You do not have permissions for project '{proj_key}'."
                    }), 403
                return redirect(url_for("user_dashboard_page"))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def authenticate_user(email, password, ip_address=None):
    """
    Validates user credentials against database with PBKDF2 SHA-256 hash checking.
    Returns (user_dict, None) on success, or (None, error_str) on failure.
    """
    is_valid, clean_email_or_err = validate_techperspect_email(email)
    if not is_valid:
        return None, clean_email_or_err
    
    clean_email = clean_email_or_err
    user = db_manager.get_user_by_email(clean_email)
    if not user:
        db_manager.log_audit("LOGIN_FAILED", user=None, details=f"Failed login attempt for unregistered or non-existent email: {clean_email}", ip_address=ip_address)
        return None, "Invalid email address or password."
    
    if not user["is_active"]:
        db_manager.log_audit("LOGIN_BLOCKED", user=user, details="Login blocked for deactivated account.", ip_address=ip_address)
        return None, "Your account has been deactivated. Please contact your Super Administrator."
    
    if not check_password_hash(user["password_hash"], password):
        db_manager.log_audit("LOGIN_FAILED", user=user, details="Failed login attempt: incorrect password.", ip_address=ip_address)
        return None, "Invalid email address or password."
    
    # Update last login time
    now_str = datetime.now().isoformat()
    conn = db_manager.get_db_connection()
    conn.execute("UPDATE users SET last_login_at = ? WHERE id = ?", (now_str, user["id"]))
    conn.commit()
    conn.close()

    # Log successful login
    db_manager.log_audit("LOGIN_SUCCESS", user=user, details=f"User authenticated successfully as {user['role_name']}.", ip_address=ip_address)
    
    return user, None

def create_user_service(name, email, password, role_name="team_member", project_ids=None, department="QA", creator_user=None):
    """Creates a new user with strict @techperspect.com validation and project assignments."""
    is_valid, clean_email_or_err = validate_techperspect_email(email)
    if not is_valid:
        return False, clean_email_or_err
    clean_email = clean_email_or_err
    
    if not name or len(name.strip()) < 2:
        return False, "Full name must be at least 2 characters long."
    
    if not password or len(password) < 6:
        return False, "Password must be at least 6 characters long."

    conn = db_manager.get_db_connection()
    cursor = conn.cursor()

    # Check for existing email
    cursor.execute("SELECT id FROM users WHERE LOWER(email) = LOWER(?)", (clean_email,))
    if cursor.fetchone():
        conn.close()
        return False, f"A user with email '{clean_email}' already exists."

    # Resolve role_id
    cursor.execute("SELECT id FROM roles WHERE name = ?", (role_name,))
    role_row = cursor.fetchone()
    if not role_row:
        conn.close()
        return False, f"Invalid role '{role_name}'."
    role_id = role_row[0]

    hashed_pw = generate_password_hash(password, method="pbkdf2:sha256:600000")
    now_str = datetime.now().isoformat()

    cursor.execute("""
    INSERT INTO users (name, email, password_hash, role_id, is_active, must_change_password, department, created_at, updated_at)
    VALUES (?, ?, ?, ?, 1, 1, ?, ?, ?)
    """, (name.strip(), clean_email, hashed_pw, role_id, department.strip(), now_str, now_str))
    new_user_id = cursor.lastrowid

    # Assign projects
    assigned_names = []
    if project_ids:
        for pid in project_ids:
            cursor.execute("SELECT name FROM projects WHERE id = ?", (pid,))
            p_row = cursor.fetchone()
            if p_row:
                cursor.execute("""
                INSERT OR IGNORE INTO user_project_assignments (user_id, project_id, assigned_at, assigned_by)
                VALUES (?, ?, ?, ?)
                """, (new_user_id, pid, now_str, creator_user["name"] if creator_user else "Super Admin"))
                assigned_names.append(p_row[0])

    conn.commit()
    conn.close()

    db_manager.log_audit(
        "USER_CREATED",
        user=creator_user,
        entity_type="User",
        entity_id=new_user_id,
        details=f"Created user {name} ({clean_email}) with role '{role_name}'. Assigned projects: {', '.join(assigned_names) if assigned_names else 'None'}"
    )

    return True, {"id": new_user_id, "name": name, "email": clean_email, "role": role_name}

def update_user_service(user_id, name, is_active, role_name=None, project_ids=None, department=None, updater_user=None):
    """Updates user information, activation status, and project assignments."""
    conn = db_manager.get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    target = cursor.fetchone()
    if not target:
        conn.close()
        return False, "User not found."
    
    # Prevent deactivating or demoting the primary super admin
    if target["email"] == "amit.sheoran@techperspect.com" and (not is_active or (role_name and not is_admin_role_name(role_name))):
        conn.close()
        return False, "Cannot deactivate or demote primary Super Administrator."

    now_str = datetime.now().isoformat()
    role_id = target["role_id"]
    if role_name:
        cursor.execute("SELECT id FROM roles WHERE name = ?", (role_name,))
        r_row = cursor.fetchone()
        if r_row:
            role_id = r_row[0]

    cursor.execute("""
    UPDATE users
    SET name = ?, is_active = ?, role_id = ?, department = COALESCE(?, department), updated_at = ?
    WHERE id = ?
    """, (name.strip(), 1 if is_active else 0, role_id, department, now_str, user_id))

    # Sync project assignments if provided
    if project_ids is not None:
        cursor.execute("DELETE FROM user_project_assignments WHERE user_id = ?", (user_id,))
        for pid in project_ids:
            cursor.execute("""
            INSERT OR IGNORE INTO user_project_assignments (user_id, project_id, assigned_at, assigned_by)
            VALUES (?, ?, ?, ?)
            """, (user_id, pid, now_str, updater_user["name"] if updater_user else "Super Admin"))

    conn.commit()
    conn.close()

    db_manager.log_audit(
        "USER_UPDATED",
        user=updater_user,
        entity_type="User",
        entity_id=user_id,
        details=f"Updated user ID {user_id} ({name}). Active: {is_active}, Role: {role_name}."
    )

    return True, "User updated successfully."

def reset_password_service(user_id, new_password, resetter_user=None):
    """Admin password reset with forced change on next login."""
    if not new_password or len(new_password) < 6:
        return False, "Password must be at least 6 characters long."
    
    conn = db_manager.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT email, name FROM users WHERE id = ?", (user_id,))
    target = cursor.fetchone()
    if not target:
        conn.close()
        return False, "User not found."
    
    hashed_pw = generate_password_hash(new_password, method="pbkdf2:sha256:600000")
    now_str = datetime.now().isoformat()

    cursor.execute("""
    UPDATE users
    SET password_hash = ?, must_change_password = 1, updated_at = ?
    WHERE id = ?
    """, (hashed_pw, now_str, user_id))
    conn.commit()
    conn.close()

    db_manager.log_audit(
        "PASSWORD_RESET_BY_ADMIN",
        user=resetter_user,
        entity_type="User",
        entity_id=user_id,
        details=f"Password reset for {target['name']} ({target['email']}). Forced password change flag set."
    )

    return True, "Password reset successfully."

def change_password_service(user_id, old_password, new_password):
    """User self-service password change, removing the must_change_password requirement."""
    if not new_password or len(new_password) < 6:
        return False, "New password must be at least 6 characters long."
    
    conn = db_manager.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if not user:
        conn.close()
        return False, "User not found."
    
    if not check_password_hash(user["password_hash"], old_password):
        conn.close()
        return False, "Current password is incorrect."
    
    hashed_pw = generate_password_hash(new_password, method="pbkdf2:sha256:600000")
    now_str = datetime.now().isoformat()

    cursor.execute("""
    UPDATE users
    SET password_hash = ?, must_change_password = 0, updated_at = ?
    WHERE id = ?
    """, (hashed_pw, now_str, user_id))
    conn.commit()
    conn.close()

    db_manager.log_audit(
        "PASSWORD_CHANGED_BY_USER",
        user=dict(user),
        entity_type="User",
        entity_id=user_id,
        details="User successfully updated their password and completed the first-login security requirement."
    )

    return True, "Password changed successfully."
