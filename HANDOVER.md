# ElectreeFi Automation Platform - Complete Project & AI Handover Guide

> **AI Tool Ownership Rule (Mandatory Maintenance Protocol)**
> Any AI assistant (Antigravity or other engineering agent) modifying code, UI, database schema, RBAC rules, cron schedules, report paths, or server configuration in this project is responsible for updating this `HANDOVER.md` before finishing the task. Keep the local copy at `D:\ElectreeFi\automation\HANDOVER.md`, push it to Azure DevOps (`origin/main`), and sync it to `/home/amit/automation-framework/HANDOVER.md` and `/home/amit/automation-framework/Robo_and_Appium/HANDOVER.md` on `192.168.1.20`.

**Last Updated:** 2026-12-02 (Latest Verified Commit: `7f5ec10` on Azure DevOps `main`)

---

## 1. Project Overview & Identity

The **TechPerspect / ElectreeFi Unified Automation Platform** is a full-stack QA automation suite and enterprise web operations hub built around:
- **Web CMS Automation**: Robot Framework + SeleniumLibrary (`Chrome` headed/headless) with mandatory per-test screenshot capture (`ScreenshotOnPassListener.py`).
- **Mobile App Automation**: Appium + Pytest (`UiAutomator2` / XCUITest) targeting Charge_IN Android/iOS builds (`Appium/`).
- **Enterprise Operations Hub (`Unified_Cockpit`)**: Python Flask web platform (`unified_server.py`) providing RBAC login, test catalog management, module-wise Excel export, live SSE execution orchestrator, Azure DevOps CI/CD dispatch, cron scheduler, SMTP email notifications, interactive HTML reports, and enterprise audit logging.

---

## 2. Canonical Paths, Repositories & Server Access

Do **not** confuse archived or documentation folders on `D:\` with the active codebase.

### Local Windows Workstation
- **Active Project Git Repository (USE THIS)**: `D:\ElectreeFi\automation`
- **Local Virtualenv Python**: `D:\ElectreeFi\automation\venv\Scripts\python.exe`
- **Local Launch Script**: `D:\ElectreeFi\automation\start_cockpit.bat`
- **Non-Code Folders on `D:\` (Ignore for code edits)**:
  - `D:\Automation_KT\Robo_and_Appium` (Quick Access shortcut `Robo_and_Appium`): Contains only `01_` through `13_` PDF/Markdown KT guides.
  - `D:\ElectreeFi\appium`, `D:\ElectreeFi\unified_cockpit`, `D:\ElectreeFi\Extra`: Legacy October 2026 folders before consolidation.
  - `D:\Charge_IN App`, `D:\Vida`, `D:\Bugs`: Legacy client spreadsheets and evidence files.

### Version Control (Azure DevOps Only)
- **Git Remote (`origin`)**: `https://dev.azure.com/electreefi/EVSP/_git/EVSP-QA-AUTOMATION`
- **Branch**: `main`
- **Strict Rule**: Never push to GitHub. Push exclusively to Azure DevOps `origin/main`.

### Production Linux Server (`192.168.1.20`)
- **Host / SSH User**: `192.168.1.20` (user `amit`, Windows deployments commonly use PuTTY `pscp` / `plink`)
- **Server Root Directory**: `/home/amit/automation-framework`
- **Active Server Codebase Mirror**: `/home/amit/automation-framework/Robo_and_Appium`
- **Server Virtualenv**: `/home/amit/automation-framework/Robo_and_Appium/venv`
- **Server Startup Script**: `/home/amit/automation-framework/start_cockpit.sh`
- **Runtime Log File**: `/home/amit/cockpit.log`
- **Backend Bind**: `RUNNER_HOST=0.0.0.0`, `RUNNER_PORT=5050`, `PORT=5050` (`unified_server.py`)
- **Public HTTPS Endpoint**: `https://automation.electreefi.com`
- **Nginx Reverse Proxy Config**: `/etc/nginx/conf.d/automation_electreefi.conf` (SSL termination on port `443`, `client_max_body_size 100M`, `proxy_buffering off` and `proxy_read_timeout 86400s` for real-time SSE streaming to `127.0.0.1:5050`).
- **Retired Server Paths (Cleaned 2026-12-01)**:
  - `/home/amit/sutomation-framework` (was an unused typo symlink to `/home/amit/automation-framework`, safely unlinked).
  - Legacy `.html`/`.xml` outputs inside `/home/amit/automation-framework/Robo_and_Appium/results/` were deleted, keeping only the `87` `.png` fallback screenshot assets in `results/chargein` and `results/electreefi`.

---

## 3. Repository & Directory Map

```text
D:\ElectreeFi\automation\  (Server: /home/amit/automation-framework/Robo_and_Appium/)
├── HANDOVER.md                         # Master project & AI continuity documentation
├── README.md                           # Framework introduction
├── DESIGN.md                           # Architecture notes
├── azure-pipelines.yml                 # Azure DevOps CI/CD pipeline (self-hosted Default pool)
├── generate_report.py                  # Standalone report utility
├── test_env_helper.py                  # Root environment config loader
├── test_env_config.json                # Environment URLs/settings reference
├── start_cockpit.bat                   # Windows Unified Cockpit launcher
├── start_appium.bat                    # Windows Appium launcher
├── .agents/
│   └── mcp_config.json                 # FastMCP server registration ("electreefi-qa-bridge")
├── scripts/
│   └── mcp_azure_bridge.py             # MCP bridge tools for Azure pipeline & health checks
├── config/
│   ├── clients.py                      # Client/environment Python definitions
│   └── test_config.robot               # Shared Robot Framework variables
├── resources/
│   └── ScreenshotOnPassListener.py     # Robot Listener v2 capturing PNG on PASS & FAIL
├── tests/
│   ├── chargein/                       # 11 .robot suites (Charge_IN Web CMS)
│   ├── electreefi/                     # 12 .robot suites (ElectreeFi Core CMS)
│   ├── evuat/                          # 3 .robot suites (k8s, login, smoke)
│   └── vida/                           # 10 .robot suites (VIDA World Hero)
├── RobotFramework/                     # Supporting Robot suites, bug_logger & resources
├── Appium/
│   ├── apps/                           # app-debug.apk, app-stage_build.apk, app-incharz_prod.apk, Charge_IN.ipa
│   ├── config/                         # caps.py, clients.py, config.py
│   ├── pages/                          # Page Objects
│   ├── tests/                          # android/, ios/, conftest.py
│   ├── pytest.ini                      # Pytest Appium config
│   ├── report_generator.py
│   └── generate_executive_report.py
├── E2E_Workflows/                      # Combined App + Web end-to-end flows
├── Playwright_automation/              # Secondary Playwright test workspace
├── Support_Ticket/                     # Support ticket automation utilities
├── bug_logger/                         # Bug evidence/SharePoint helper scripts
├── Reports/                            # Standardized HTML report storage (client-wise)
│   ├── ElectreeFi/<DDMMYYYY_HHMMSS>/   # ElectreeFi Core CMS reports, logs & screenshots
│   ├── Vida/<DDMMYYYY_HHMMSS>/         # VIDA World Hero reports, logs & screenshots
│   ├── Charge_IN/<DDMMYYYY_HHMMSS>/    # Charge_IN reports, logs & screenshots
│   └── screenshots_login/              # Baseline login evidence PNGs
├── results/                            # Contains 87 baseline .png assets (chargein/ & electreefi/)
└── Unified_Cockpit/
    ├── unified_server.py               # Main Flask server, APIs & SSE execution engine
    ├── reports_registry.json           # JSON index powering Reports & Audit Hub (/reports)
    ├── data/
    │   └── automation_platform.db      # Primary SQLite database (15 tables)
    ├── templates/
    │   ├── landing.html                # Public landing page (/)
    │   ├── login.html                  # Auth login & first-login password rotation (/login)
    │   ├── super_admin.html            # Enterprise Operations Hub UI (/super-admin)
    │   ├── reports_hub.html            # Reports & Audit Hub (/reports)
    │   ├── user_dashboard.html         # Legacy/workspace runner view (/app)
    │   └── dashboard.html              # Legacy cockpit template (/cockpit, /runner)
    └── utils/
        ├── auth_service.py             # Session auth, PBKDF2 hashing, role & project decorators
        ├── db_manager.py               # SQLite schema, bootstrap seeding, audit & report path helpers
        ├── admin_api.py                # Auth, Admin, Team Member, Cron, SMTP, Excel Export APIs
        ├── cron_scheduler.py           # APScheduler 24/7 cron engine & SMTP email dispatch
        ├── new_format_report_generator.py # New Format HTML report builder (mobile-responsive)
        ├── qa_case_formatter.py        # 9-column standardized QA test case formatter
        ├── email_template_builder.py   # Mobile-responsive HTML executive email builder
        ├── bugs_page.py                # /bugs UI & SharePoint attachment helpers
        ├── test_env_config.json        # Live cockpit environment configuration
        ├── test_env_helper.py          # Cockpit environment helper
        ├── full_web_catalog.json       # Web test catalog metadata
        ├── full_mobile_catalog.json    # Mobile test catalog metadata
        ├── full_evuat_catalog.json     # EV UAT catalog metadata
        ├── chargein_android_catalog.py # Charge_IN Android catalog
        └── vida_end_user_manager.py    # VIDA user onboarding automation helper
```

---

## 4. Non-Negotiable Platform Conventions & Terminologies

1. **Report Naming (`new_format` Report)**:
   - The executive interactive HTML report is strictly called **`new_format` report** and generated by [Unified_Cockpit/utils/new_format_report_generator.py](file:///D:/ElectreeFi/automation/Unified_Cockpit/utils/new_format_report_generator.py).
   - The legacy `amx` keyword has been permanently removed from filenames, identifiers, local workspace, Azure DevOps, and server. Never reintroduce it.
2. **Single Staging Cluster (`Mahi-Staging`)**:
   - All executions strictly target **`Mahi-Staging`**. Do not re-add Prod/Demo environment switches in Execution Orchestrator, Cron Setup, or Reports Hub.
3. **Standard Client Report Folders (`Reports/<Client>/<DDMMYYYY_HHMMSS>/`)**:
   - Handled via `db_manager.get_client_report_folder_name(project_key)` in [db_manager.py](file:///D:/ElectreeFi/automation/Unified_Cockpit/utils/db_manager.py):
     - `electreefi` -> `/home/amit/automation-framework/Robo_and_Appium/Reports/ElectreeFi/<DDMMYYYY_HHMMSS>/`
     - `vida` -> `/home/amit/automation-framework/Robo_and_Appium/Reports/Vida/<DDMMYYYY_HHMMSS>/`
     - `chargein` -> `/home/amit/automation-framework/Robo_and_Appium/Reports/Charge_IN/<DDMMYYYY_HHMMSS>/`
   - Never save new execution reports under `/results/<client>/`.
4. **Screenshot Capture Policy**:
   - Manual and cron runs must capture screenshots for **both PASSED and FAILED** tests. `ScreenshotOnPassListener.py` handles automatic screenshot capture at `end_test` when a Selenium browser session is open, and `unified_server.py` / `new_format_report_generator.py` embed those images into `report.html`.
5. **9-Column Standardized Excel Export & HTML Report Test Cases**:
   - Formatter in `Unified_Cockpit/utils/qa_case_formatter.py` and endpoint `GET /api/admin/test-cases/export` produce module-wise `.xlsx` workbooks (`Module Summary` + `All Test Cases` + per-module sheets) with columns:
     1. `S.No` (serial 1, 2, 3...)
     2. `Test Case ID` (`TC001`..`TCNNN`)
     3. `Module Name` (max 3 words)
     4. `Title` (10 to 15 words)
     5. `Description` (detailed scenario text, NO `"This automated test case validates"` boilerplate phrase)
     6. `Steps` (5 to 7 numbered steps)
     7. `Expected Result` (10 to 20 words)
     8. `Actual Result` (10 to 20 words)
     9. `Test Case Result` (`Pass` / `Fail` / `Skipped`)
6. **Corporate Domain Restriction**:
   - User registration strictly enforces `@techperspect.com` email addresses (`validate_techperspect_email` in `auth_service.py`).
7. **Mobile UI/UX & Report Responsiveness**:
   - Both HTML email templates (`email_template_builder.py`, `cron_scheduler.py`) and attached `report.html` (`new_format_report_generator.py`) are tuned for mobile viewports (`390px` width, scrollable tables, readable cards).

---

## 5. Database Architecture & Inventory (`automation_platform.db`)

Database path: `Unified_Cockpit/data/automation_platform.db` (SQLite 3).

### Schema (15 Application Tables)
- `roles` (`id`, `name`, `description`, `created_at`)
- `users` (`id`, `name`, `email`, `password_hash`, `role_id`, `is_active`, `must_change_password`, `department`, `created_at`, `last_login_at`, `updated_at`)
- `projects` (`id`, `key`, `name`, `description`, `icon`, `client_name`, `is_active`, `created_at`, `updated_at`)
- `user_project_assignments`
- `test_modules` (`24` ElectreeFi, `33` Charge_IN, `3` VIDA = `60` modules total)
- `test_cases` (`1,081` scenarios total)
- `test_execution_history`
- `execution_reports`
- `audit_logs`
- `cron_jobs`
- `cron_execution_history`
- `cron_notification_logs`
- `smtp_settings` (row `id = 1`, stores outgoing SMTP gateway host `smtp.gmail.com:587` TLS)
- `email_templates` (`6` templates: `chargein`, `vida`, `electreefi`, `default`, `smtp_test`, `motoron`)
- `azure_pipeline_runs`

### Seeded Projects & Current Test Inventory
| Project ID | Key | Display Name | Client Name | Modules | Robot | Appium | E2E | Total |
|---:|---|---|---|---:|---:|---:|---:|---:|
| `1` | `chargein` | Charge_IN (Mahindra) | Mahindra & Mahindra | `33` | `467` | `120` | `5` | `592` |
| `3` | `vida` | VIDA World Hero | Hero MotoCorp | `3` | `4` | `0` | `2` | `6` |
| `4` | `electreefi` | ElectreeFi Core CMS | ElectreeFi Networks | `24` | `476` | `0` | `7` | `483` |
| **Total** | | | | **60** | **947** | **120** | **14** | **1,081** |

### Active Users (as of 2026-12-02)
- `id=1`: **Amit Sheoran** (`amit.sheoran@techperspect.com`), role `super_admin` (primary protected Super Admin, default credential configured as `Admin@123`)
- `id=2`: **Anup Kumar** (`anup.kumar@techperspect.com`), role `super_admin`
- `id=5`: **Test Kumar** (`test@techperspect.com`), role `team_member`, assigned to project `3` (`vida`)

### Active Scheduled Cron Jobs (`cron_jobs` table, timezone `Asia/Kolkata`)
1. `id=1`: **Charge_IN Nightly Automation Suite** (Project `1`, daily `11:23`, active)
2. `id=3`: **Azure DevOps CI/CD Nightly Pipeline (Mahi-Staging)** (Project `4`, daily `02:00`, active)
3. `id=4`: **ElectreeFi Web CMS Daily Full Regression** (Project `4`, all modules, daily `03:00`, active)

---

## 6. Authentication & Role-Based Access Control (RBAC)

Implemented across `auth_service.py`, `db_manager.py`, `admin_api.py`, `unified_server.py`, `super_admin.html`, and `reports_hub.html`.

### Supported Roles
- **`admin` and `super_admin`**: Treated identically via `ADMIN_ROLES = ("super_admin", "admin")` and `auth_service.is_admin_role(user)`. Full access to all modules, users, projects, settings, CI/CD, cron, SMTP, email templates, reports, and audit logs. Shown as `Admin` in User Management.
- **`team_member`**: Fixed restricted role with strict project isolation.

### RBAC Permissions Matrix (Admin vs Team Member)
Both roles log in at `/login` and land in the Operations Hub (`/super-admin`).

| Module / Capability | Admin / Super Admin | Team Member (`team_member`) | Backend Enforcement |
|---|---|---|---|
| `1. Overview & Telemetry` | Full access | Hidden (blocked `403`) | `@auth_service.super_admin_required` |
| `2. User Management` | Full CRUD + password reset | Hidden (blocked `403`) | `@auth_service.super_admin_required` |
| `3. Projects & Assignments` | Full view/create/edit | Hidden (API `GET /projects` returns assigned only, mutations `403`) | Scoped query / `403` |
| `4. Test Cases & Modules` | Full view, add, edit, delete, Excel export | **Assigned projects only**, **Excel Export only** (Add/Edit/Delete hidden + API `403`) | Project-ID filter / `403` |
| `5. Execution Orchestrator` | Run all projects (`View Report` auto-disables while `RUNNING`) | Run **assigned projects only** (`View Report` auto-disables while `RUNNING`) | `403` on unassigned project |
| `6. Azure DevOps CI/CD` | Full access | Hidden (blocked `403`) | `@auth_service.super_admin_required` |
| `7. Cron Setup` | Full CRUD & Run Now | Hidden (blocked `403`) | `@auth_service.super_admin_required` |
| `8. SMTP Gateway` | View/Update/Test SMTP | Hidden (blocked `403`) | `@auth_service.super_admin_required` |
| `9. Email Templates` | Preview/Edit/Test/Reset | Hidden (blocked `403`) | `@auth_service.super_admin_required` |
| `10. Reports & Audit Hub` (`/reports`) | All reports | **Assigned projects only** (default isolated by assignment) | Filtered in `/reports`, `/api/reports`, `/api/reports/<id>/tests`, `/api/reports/send-email` |
| `11. Enterprise Audit Trail` | All platform audit events | Visible, **strictly own logs only** (`user_id` / `user_email`) | Scoped SQL `WHERE` |
| `12. Change My Password` | Self password change | Self password change | `@auth_service.login_required` |

---

## 7. Key Backend Endpoints Reference

- **Auth Blueprint (`admin_api.py`)**:
  - `POST /api/auth/login` -> verifies PBKDF2 hash, sets permanent session, returns `redirect_url: "/super-admin"`
  - `GET` / `POST /api/auth/logout` -> logs `USER_LOGOUT` and clears session
  - `POST /api/auth/change-password` -> self password update
- **User & Workspace APIs (`admin_api.py`)**:
  - `GET /api/user/profile`, `GET /api/user/projects`, `GET /api/user/projects/<project_key>/test-cases`
- **Admin & Scoped APIs (`admin_api.py`)**:
  - `GET /api/admin/dashboard-stats` (Admin only)
  - `GET/POST /api/admin/users`, `PUT/DELETE /api/admin/users/<user_id>`, `POST /api/admin/users/<user_id>/reset-password` (Admin only)
  - `GET /api/admin/projects` (Scoped for Team Member), `POST/PUT /api/admin/projects` (Admin only)
  - `GET /api/admin/modules` (Scoped for Team Member)
  - `GET /api/admin/test-cases` (Scoped for Team Member), `POST/PUT/DELETE /api/admin/test-cases` (Admin only)
  - `GET /api/admin/test-cases/export` (Scoped `.xlsx` / `.csv` export allowed for Admin and Team Member)
  - `GET /api/admin/audit-logs` (All for Admin, self-only for Team Member)
  - `GET/POST/PUT/DELETE /api/admin/cron/*` (Admin only)
  - `GET/POST /api/admin/smtp*` (Admin only)
  - `GET/PUT/POST /api/admin/email-templates*` (Admin only)
  - `GET/POST /api/admin/azure-pipeline/*` (Admin only)
- **Execution & Reports (`unified_server.py`)**:
  - `POST /api/execution/run` -> launches background `_execution_worker`, saves Robot output & `report.html` into `Reports/<Client>/<DDMMYYYY_HHMMSS>/`, updates `reports_registry.json`, streams SSE events
  - `GET /api/execution/stream` (SSE log & progress stream)
  - `GET /api/execution/status` (includes `is_running` & `report_url`)
  - `POST /api/execution/abort` (requires login)
  - `GET /reports`, `GET /api/reports`, `GET /api/reports/<report_id>/tests`, `POST /api/reports/send-email` (all login-required & project-scoped)
  - `GET /reports/<path:filename>` (canonical `Path.is_relative_to()` check)

---

## 8. CI/CD & MCP Integration

- **Azure Pipeline (`azure-pipelines.yml`)**: Runs against self-hosted agent pool `Default` (`build-server-01` at `192.168.1.20`), scheduled nightly (`cron: "30 20 * * *"` UTC = `02:00 AM IST`) on branch `main`, plus push triggers on `Unified_Cockpit/**`, `tests/**`, `RobotFramework/**`, `config/**`, `resources/**`, `azure-pipelines.yml`.
- **MCP Bridge (`.agents/mcp_config.json` -> `scripts/mcp_azure_bridge.py`)**: Exposes `get_azure_pipeline_runs`, `run_robot_framework_suite`, and `check_staging_cluster_health` to AI assistants.

---

## 9. Known Limitations & Technical Backlog (Verified 2026-12-01)

1. **Appium UI Execution is Currently Simulated**:
   - Although `120` Appium test cases (`Charge_IN`) appear in the UI and database, `_execution_worker()` in `unified_server.py` (line 1149+) only executes subprocesses for `framework in ["robot", "web"]`. `appium` and `e2e` fall through to a ~1.9s simulated pass.
   - Server `192.168.1.20` currently has neither `adb` nor a running `appium` server daemon nor an attached Android/iOS device. To enable real UI Appium runs, install `adb` + `appium` + `UiAutomator2`, attach/connect a device or device farm, and wire `pytest Appium/tests/` inside `_execution_worker()`.
2. **Security Audit Findings Backlog (Audited 2026-12-01)**:
   - Legacy routes in `unified_server.py` lack authentication decorators: `/cockpit`, `/runner`, `/bugs*`, `/api/bugs*`, `/api/config/env` (reads/writes `test_env_config.json`), `/api/web/*`, `/api/evuat/*`, `/api/mobile/*`, `/api/e2e/*`, `/api/regression/*`, `/api/execution/status`, `/api/execution/stream`.
   - `app.secret_key` falls back to a static string (`"techperspect-enterprise-secret-key-2026"`) if `FLASK_SECRET_KEY` is unset, and session cookie flags (`SESSION_COOKIE_HTTPONLY`, `SESSION_COOKIE_SECURE`, `SESSION_COOKIE_SAMESITE`) plus CSRF tokens are not yet configured.
   - Global wildcard CORS (`Access-Control-Allow-Origin: *`) in `add_cors_and_nocache`.
   - Path traversal risk remains on legacy routes `/reports/executive` (`client` query param) and `/bug-files/<bug_id>/<path:name>` fallback.
   - `db_manager.py` contains a fallback Gmail App Password and initial bootstrap admin passwords, `GET /api/admin/smtp` returns the SMTP settings dict unmasked, and `automation_platform.db` / `test_env_config.json` are tracked in Git.
   - Several client-side `innerHTML` renderers in `super_admin.html` (`renderUsersTable`, `renderProjectsTable`, `renderTestCasesTable`, `updateModalModuleOptions`, `updateExecutionModules`) interpolate DB values without `escapeHtml()`.

---

## 10. Standard Deployment & Verification SOP

Follow this exact sequence whenever making changes:

1. **Edit Locally** inside `D:\ElectreeFi\automation`.
2. **Syntax Check**:
   ```powershell
   python -m py_compile Unified_Cockpit\unified_server.py Unified_Cockpit\utils\db_manager.py Unified_Cockpit\utils\auth_service.py Unified_Cockpit\utils\admin_api.py Unified_Cockpit\utils\cron_scheduler.py
   ```
3. **Upload Changed Files to `192.168.1.20`** into `/home/amit/automation-framework/Robo_and_Appium/...` (using `pscp` / `scp`).
4. **Clear Cache & Restart Server (`192.168.1.20`)**:
   - Note: `TEMPLATES_AUTO_RELOAD=True` hot-reloads HTML templates, **Python backend changes require restarting `unified_server.py`**.
   - Never use `pkill -f unified_server.py` inside a bash command containing the string `unified_server.py`, or it kills the SSH wrapper itself. Match the exact PID via `ps -eo pid,args | awk '/venv\/bin\/python3 unified_server\.py/ && !/awk/ {print $1}'` and restart:
     ```bash
     cd /home/amit/automation-framework/Robo_and_Appium/Unified_Cockpit
     find . -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
     export RUNNER_HOST=0.0.0.0 RUNNER_PORT=5050 PORT=5050
     nohup /home/amit/automation-framework/Robo_and_Appium/venv/bin/python3 unified_server.py > /home/amit/cockpit.log 2>&1 < /dev/null &
     ```
5. **Verify Live Endpoint & Browser UI** at `https://automation.electreefi.com` (check both API status codes and live browser console/network health).
6. **Sync `HANDOVER.md`, Commit & Push to Azure DevOps (`origin/main`)**:
   - Update `D:\ElectreeFi\automation\HANDOVER.md` with any new features, paths, endpoints, DB changes, or deployment notes.
   - Copy updated `HANDOVER.md` to `/home/amit/automation-framework/HANDOVER.md` and `/home/amit/automation-framework/Robo_and_Appium/HANDOVER.md`.
   - `git add ... && git commit -m "..." && git push origin main`
