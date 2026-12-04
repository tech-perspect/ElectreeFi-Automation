# ElectreeFi Automation Platform - Complete Project & AI Handover Guide

> **AI Tool Ownership Rule (Mandatory Maintenance Protocol)**
> Any AI assistant (Antigravity or other engineering agent) modifying code, UI, database schema, RBAC rules, cron schedules, report paths, or server configuration in this project is responsible for updating this `HANDOVER.md` before finishing the task. Keep the local copy at `D:\ElectreeFi\automation\HANDOVER.md`, push it to Azure DevOps (`origin/main`), and sync it to `/home/amit/automation-framework/HANDOVER.md` and `/home/amit/automation-framework/Robo_and_Appium/HANDOVER.md` on `192.168.1.20`.

**Last Updated:** 2026-12-02 (Device Lab + real execution engine; previous verified commit `74f3cb0` on Azure DevOps `main`)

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
│   ├── config/                         # caps.py (iOS attaches to go-ios WDA via IOS_WDA_URL), clients.py, config.py
│   ├── device_agent/                   # Device Agent: agent.py, run_agent.bat/.sh, .env.example (real .env is git-ignored)
│   ├── docs/DEVICE_LAB_SETUP.md        # Node install, USB / Wi-Fi / iPhone connection, systemd units, troubleshooting
│   ├── tools/collect_catalog.py        # pytest collector used by "Sync Appium Tests from Code"
│   ├── pages/                          # Page Objects
│   ├── tests/                          # android/staging (426 tests), android/live, ios/test_ios_sanity.py (18), conftest.py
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
        ├── db_manager.py               # SQLite schema, bootstrap seeding, audit & report path helpers (+ migrate_device_lab_schema)
        ├── admin_api.py                # Auth, Admin, Team Member, Cron, SMTP, Excel Export APIs
        ├── execution_engine.py         # SHARED real execution engine (Orchestrator + Cron): Robot per suite file, Appium via device jobs
        ├── device_api.py               # Device Lab blueprint: agent heartbeat/jobs/results, admin nodes/devices/commands, catalog sync
        ├── appium_catalog_sync.py      # Rebuilds Charge_IN Appium catalog from real pytest node ids
        ├── cron_scheduler.py           # APScheduler 24/7 cron engine (real runs via execution_engine) & SMTP email dispatch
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

### Schema (19 Application Tables)
Device Lab additions (created idempotently by `db_manager.ensure_device_lab_schema()`, which `unified_server.py` calls at startup. Note that `init_database()` itself only runs when `db_manager.py` is executed directly):
- `device_nodes` (`id`, `name`, `token_hash`, `host_os`, `appium_status`, `agent_version`, `last_seen_at`, `is_active`, `created_by`, `created_at`). The agent token format is `<node_id>.<secret>`, and only a PBKDF2 hash is stored.
- `devices` (`node_id`, `udid`, `platform` android|ios, `model`, `os_version`, `connection` usb|wifi, `status` online|busy|offline, `last_seen_at`)
- `device_jobs` (`run_id`, `node_id`, `device_id`, `platform`, `payload_json` {nodeids, report_folder, env, timeouts}, `status` queued|running|abort_requested|done|failed|aborted|timeout, `source`, `cron_history_id`, `result_json`, `log_text`, `error`)
- `device_commands` (`node_id`, `device_udid`, `type`, `args_json`, `status` pending|sent|done|failed, `result_json`)
- New columns: `test_cases.pytest_nodeid`, `test_cases.platform`, `cron_jobs.device_id`, `cron_jobs.platform`, `cron_jobs.email_dispatch_time` (HH:MM IST)

Original tables:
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
| `5b. Device Lab` | Add/remove nodes, tokens, device commands (USB to Wi-Fi, pair, stay awake, iOS WDA) | Hidden; can only pick an online device in the Orchestrator (`GET /api/devices/available`) | `@auth_service.super_admin_required` |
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
- **Device Lab (`device_api.py`)**:
  - Agent (header `X-Agent-Token`): `POST /api/agent/heartbeat`, `POST /api/agent/commands/<id>/result`, `POST /api/agent/jobs/next`, `POST /api/agent/jobs/<id>/log` (response carries `abort`), `POST /api/agent/jobs/<id>/result` (multipart `results`, `junit`, `shots` zip; files are flattened and confined to `Reports/<Client>/<ts>/appium_<platform>/`)
  - Admin: `GET/POST /api/admin/device-nodes`, `DELETE /api/admin/device-nodes/<id>`, `POST /api/admin/device-nodes/<id>/rotate-token`, `GET /api/admin/devices`, `POST /api/admin/devices/command` (whitelisted types, validated IP/port/code), `GET /api/admin/device-commands/<id>`, `POST /api/admin/test-cases/sync-appium[?dry_run=1]`
  - Any logged-in user: `GET /api/devices/available?platform=android|ios`
- **Execution & Reports (`unified_server.py` + `execution_engine.py`)**:
  - `POST /api/execution/run` (body adds `device_ids: {android, ios}`) -> `_execution_worker` is a thin wrapper around `execution_engine.run_tests()`: real Robot runs (one process per suite file, results parsed from `output.xml`) and real Appium device jobs. Writes `report.html` into `Reports/<Client>/<DDMMYYYY_HHMMSS>/` and updates `reports_registry.json` with the real platform and device, streaming SSE events.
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

## 8b. Device Lab & Real Execution (Added 2026-12-02)

- **No more simulated results.**
  - The Orchestrator and Cron both call `execution_engine.run_tests()`.
  - A test that cannot run is **SKIP** with a reason: no matching Robot test, no device selected, device offline, not linked to pytest, or E2E not automated.
  - The old fake loop in `cron_scheduler.execute_scheduled_job` (every test marked PASSED) is gone.
  - The email path no longer regenerates a fabricated report when the attachment looks stale.
- **Device Node model.**
  - `Appium/device_agent/agent.py` runs on the server or any QA PC with phones attached. It polls the Cockpit over HTTPS.
  - It reports devices every 15 s (`adb devices -l` and go-ios) and executes whitelisted commands.
  - It claims device jobs and runs `pytest @nodeids.txt --platform … --results-json … --artifacts-dir …` locally, then uploads `results.json`, `junit.xml` and the screenshots.
- **Appium catalog.**
  - "Sync Appium Tests from Code" (Test Cases page) collects `Appium/tests/android/staging` (426) and `Appium/tests/ios` (18).
  - It upserts on `pytest_nodeid` into 14 new modules (`mob_*` / `ios_*`) and deactivates the old 120 unlinked rows (`is_active=0`, never deleted).
  - Admin test-case and module lists hide inactive rows by default; add `include_inactive=1` to see them.
  - **It has not been run on the server DB yet**: click the button once after deploying.
- **Appium conftest.**
  - `--platform` option.
  - Self-healing `ResilientDriver`: re-creates a dead session before the next test.
  - PASS and FAIL screenshots, plus `results.json`.
  - `pytest-timeout` (300 s) and `pytest-rerunfailures` (1 rerun).
  - Device UDID comes from env. No more hard-coded `a84e385b` fallback for the telemetry ADB device; it uses the collector's own default only when no UDID is set.
- **Report size.** Screenshots are embedded as compressed JPEG (about 540 px wide) when Pillow is installed, so `report.html` stays small enough to email. Without Pillow they are relative links. Attachments over 20 MB are sent as a link only.
- **Cron.**
  - Jobs can carry `device_id` and `email_dispatch_time`; the email goes out at that time.
  - The dispatcher waits up to 60 minutes if the run is still going, and warns when there was no run in the last 24 h or when tests were skipped (yellow banner in the email).
  - Legacy "10 AM Morning Dispatch" job names still work.
- **iOS without a Mac.** go-ios starts WebDriverAgent on the phone (`ensure_tunnel` / `ensure_wda`). `caps.py` sets `appium:webDriverAgentUrl` to `IOS_WDA_URL` (default `http://127.0.0.1:8100`). WDA must be re-signed every 7 days with a free Apple ID.
- **Deployed 2026-12-02 (commits `f9ea8ad`, `e87ead7`).**
  - The server DB was migrated to 19 tables.
  - `Appium/utils/` (34 files) was copied to the server; it had never been deployed there.
  - `Appium-Python-Client 6.7.0`, `pytest-timeout` and `pytest-rerunfailures` were installed into the server venv. A dry run confirmed Selenium 4.54.0 and SeleniumLibrary were unchanged.
  - Server collection shows 444 tests.
  - Pre-deploy backup: `~/deploy_backups/pre_f9ea8ad_20261202_123500.tgz` (files plus DB).
- **Still to install on 192.168.1.20 for real device runs:** Node 20 is present. Still missing: Appium 2 with uiautomator2 (and xcuitest), platform-tools `adb`, Java 17, udev rules and `plugdev`, and go-ios for iOS. These need sudo. See `Appium/docs/DEVICE_LAB_SETUP.md` for the systemd user units (`appium.service`, `device-agent.service`).
- **One-click Windows node setup (added 2026-12-02).**
  - After **Add Node**, the UI generates `ElectreeFi-Node-Setup-<name>.bat` in the browser. It contains the node token.
  - Running it downloads `GET /device-agent/setup.ps1` (public, no secrets) and runs it with PowerShell 5.1.
  - `setup.ps1` checks and installs Python 3.9+ (winget), Node.js LTS and Appium with uiautomator2, and Google platform-tools `adb` (into `%USERPROFILE%\ElectreeFi-DeviceNode\android-sdk`).
  - It then downloads the agent and test code from `GET /api/agent/bundle.zip` (needs a node token or an admin session; about 1.7 MB, with no `.env`, binaries, venvs or `tests/android/live`).
  - Finally it creates a venv, writes `device_agent/.env`, puts `Start-ElectreeFi-Device-Node.bat` on the Desktop, and starts the node.
  - The installation folder is `%USERPROFILE%\ElectreeFi-DeviceNode`.
  - Each device job carries the app settings (`APP_ENV` in `execution_engine.py`: Charge_IN package, activity and iOS bundle), so nodes need no local Appium `.env`.
- **Overnight reliability (agent 1.1.0).**
  - The heartbeat reports battery, charging and screen state for each phone (`devices.battery_level`, `charging`, `screen`).
  - `night_mode()` runs before every Android job and from the "Night mode" button:
    - `stay_on_while_plugged_in=7`, `svc power stayon true`, 30-minute screen timeout on battery
    - `wifi_sleep_policy=2`, animations off
    - Doze whitelist for the Appium helpers and the app
    - wake and dismiss the keyguard; optional `DEVICE_UNLOCK_PIN`, which also sets the Appium `unlockType`/`unlockKey` caps
    - warnings if the phone is not charging or has a screen lock
  - A watchdog checks every 2 minutes during a run.
  - The phone's original timeout and animation settings are restored after the job.
  - Wi-Fi ADB phones are auto-reconnected every 60 s.
  - The agent blocks Windows sleep (`SetThreadExecutionState`; `KEEP_PC_AWAKE=0` disables this).
  - Existing nodes get these changes by running their setup file again.
- **Agent 1.2.0: unlock PIN, structured Night mode, self-update.**
  - **Per-phone Unlock PIN.**
    - Set it with the **Set PIN** button in Device Lab (`POST /api/admin/devices/<id>/settings`, admin only). It is stored in `devices.unlock_pin`.
    - The API only ever returns `has_pin`. The PIN is sent to the agent only in the Night mode command args and in the claimed job's env (`DEVICE_UNLOCK_PIN`); it is not stored in `device_jobs.payload_json`.
    - Unlock flow, verified on a vivo V2143 running Android 13: wake, `wm dismiss-keyguard`, **Backspace x8**, type the PIN, Enter, then poll `isKeyguardShowing` for up to 4 s. If that fails, swipe up from the upper-middle of the screen and repeat.
    - Lesson learned: vivo shows the PIN pad straight after dismiss-keyguard, so a swipe that starts low on the screen types a stray "0". Never swipe from the keypad area.
    - Lock screens are FLAG_SECURE, so screenshots of them come out blank.
  - **Night mode** returns a checklist: `{checks:[{name,status ok|warn|bad,detail,fix}], warning}`. The UI shows Ready / Ready with warnings / Failed in a result screen. "Failed" now means only that the computer could not talk to the phone.
  - `restore_settings` deletes settings that were originally `null` (phone default) instead of leaving them at 0.
  - **Self-update.**
    - The heartbeat returns `latest_agent_version`, parsed from the deployed `agent.py`.
    - An idle agent downloads the bundle (keeping `.env`), re-installs requirements if they changed, and restarts. It exits with code 3 when its start file loops (`AGENT_RESTART_LOOP=1`, set by start files from `setup.ps1`); otherwise it respawns itself.
    - Nodes older than 1.2.0 need one manual re-run of the setup file.
  - **Device Lab UI redesign (fits one screen).**
    - The setup steps collapse into a "Ready" bar.
    - Computers and phones share one card.
    - Wi-Fi pairing, Unlock PIN, Help & guides (with full explanations of Switch to Wi-Fi and Night mode) and the command result are pop-up screens, opened from **?** buttons next to the actions.
- **Real Android tests: state on 2026-12-02 (agent 1.2.1).**
  - **Verified on a real vivo V2143** through the node venv with the agent's exact environment:
    - The Appium session, results.json and PASS/FAIL screenshots all work.
    - `Pillow` was missing from `Appium/requirements.txt`; conftest imports it through `screenshot_annotator`. Fixed.
  - **Warning: `tests/android/staging` (426 tests) was auto-converted from the old Java suite and many tests lack navigation and preconditions.**
    - Static Pages tests tap "Contact Us" without opening the More tab first.
    - Login tests assume a logged-out app, but test runs keep the app state (`noReset`).
    - Expect many genuine FAILs from this suite until the tests are fixed.
  - **New `tests/android/device_checks/test_chargein_device_checks.py`** (98 tests) wraps the hand-written, adb-driven checks implemented in `utils/chargein_phase3_runner.check()`: Change PIN, History, filters and more.
    - Each test gets its title and module from `chargein_android_catalog.py` via pytest markers `title` and `module_name`. The sync creates `mob_chk_*` modules named "Android - <module>".
    - On the vivo: CP-001, CP-002, HIST-002 and P3-001 PASSED; HIST-001 FAILED ("History tabs not found"), which may be a real app issue.
    - **Use these modules for real Android runs.**
- **Execution Orchestrator redesigned.**
  - The flow is now 1. Client pills, 2. Run on (Android App / iOS App / Web CMS, with test counts), 3. phone picker for Android/iOS (green "connected", or red "Go to Device Lab" with the Run button disabled) or browser mode for Web, 4. test data (see below), 5. modules filtered by platform.
  - The run sends `platform` and only the selected platform's device.
  - Fixed an old race: the module list was drawn before `/api/admin/modules` returned, which showed "0 of 0 modules". `loadModules()` now redraws it.
- **Cron jobs moved to real execution (2026-12-02 evening).**
  - All cron history before 2026-12-02 evening came from the old fake path: only `report.html`, no `robot_*` folders, impossible durations (483 "passed" in 1 s). Treat those rows as invalid.
  - Schedule now (server, IST, daily):

    | Job | Run | Email | Recipients |
    |---|---|---|---|
    | #4 ElectreeFi Web CMS Daily Full Regression | 01:00 | 10:00 | Amit, Anup |
    | #3 Azure DevOps CI/CD Nightly Pipeline, ElectreeFi Smoke | 03:00 | 10:15 | Amit |
    | #1 Charge_IN Nightly Automation Suite | 05:00 | 10:30 | Amit |

    The emails are morning dispatches of the latest run (`email_dispatch_time`), so a scheduled run never emails at night.
  - Job #1 pointed at "CMS Web Login & Browser Auth", which holds only two legacy placeholders (WEB-001/002) with no Robot test, so it could never run. It now uses Charge_IN "CMS Login & Authentication" (32 cases, 8 scripts). The Charge_IN portal has Google reCAPTCHA: on the headless server, login-dependent tests wait 120 s and then fail ("manual reCAPTCHA"). This needs captcha disabled or whitelisted for the automation account on staging.
  - First real Smoke run: 51 cases, 28 pass / 4 fail / 19 skip (5 E2E without code, 14 Smoke-tagged cases with no matching Robot test), about 11 minutes. Chrome on the server comes from the Selenium Manager cache (`~/.cache/selenium`, Chrome 158).
  - Engine fixes:
    - Robot screenshots are now attached per test from `output.xml` `<img src>` messages. The suites name screenshots freely, and the old `evidence_<n>_<status>_<name>` match found almost none.
    - Cases with no matching Robot test are skipped with "Not automated yet: no Robot test in <file> matches this test case name".
  - To check that a cron job really runs without emailing, use `~/cron_verify.sh <job_id>` on the server. It runs the real cron path in a separate process with the scheduler stopped. The DB backup taken before rescheduling is `/home/amit/automation_platform.db.bak_*`.
- **Light / dark theme, log tools and phone removal (2026-12-02).**
  - **Theme:** the sun/moon button in each header (Operations Hub, team dashboard `/app`, Reports Hub) switches themes.
    - `static/js/ef-theme.js` is loaded in `<head>` before the CSS. It sets `<html data-theme>` from `localStorage['ef-theme']` (dark by default), so the saved theme applies before the first paint.
    - The page colours are tokens `var(--t-*)`, converted once from the dark palette. `ef-theme.css` defines dark values on `:root` and light values on `html[data-theme="light"]`.
    - Light mode uses white surfaces, slate text, darker greens for text, and the full-colour ElectreeFi logo (swapped via CSS `content`).
    - The log terminal, chart tooltip and selection summary stay dark in both themes; they re-declare the dark token values.
    - New UI must use the `--t-*` / `--ef-*` variables rather than hex values, so both themes keep working.
    - The login page and the legacy `/cockpit` stay dark.
  - **Logs:** the Orchestrator terminal (and `/app`) has **Copy logs** and **Clear logs**.
    - Cause of mixed logs: `/api/execution/stream` replayed the last 300 lines of the previous run on connect. New runs now connect with `?backlog=0` and start only after the stream is open.
  - **Device Lab:** a **Remove** button on every phone row calls `DELETE /api/admin/devices/<id>` (admin only, audited `DEVICE_REMOVED`).
    - It deletes the row, its PIN and its job history, and is refused (409) while a job is queued or running.
    - Cron jobs pointing at the phone get `device_id = NULL`. `_resolve_cron_device_ids` then uses any online phone of the job's platform, preferring USB.
    - A phone still plugged into an online node reappears as a fresh row on the next heartbeat.
- **Report-ready test case specs and evidence screenshots, starting with Charge_IN Change PIN (2026-12-02, agent 1.2.3).**
  - Problem: the report's 9 fields came from `qa_case_formatter`, which generated the same template text for every Appium test (steps such as "balance update", boilerplate description, padded titles, generic actual result). Device-check rows also all shared one description.
  - New `Appium/utils/chargein_qa_specs.py` (`QA_SPECS`): a written spec per test id with tc_id, module, title, description, steps and expected_result, matching what `chargein_phase3_runner.check()` really does.
    - `tests/android/device_checks` attaches it as a `qa` marker. `tools/collect_catalog.py` collects it, and `appium_catalog_sync` stores it in the new column `test_cases.qa_spec` (JSON) and uses its description.
    - The run queries (Orchestrator and Cron) load `qa_spec`. `qa_case_formatter.build_structured_qa_case` uses it as-is when present; other tests keep the generated text.
    - Actual Result comes from the run: each check's observation, recorded as a pytest `user_properties` "observation" and carried by `results.json` and the engine into the report, or from the failure reason.
    - Check the rules with `python tools/validate_qa_specs.py`: title 10-15 words, description 100-120, steps 5-7 lines of at most 12 words, expected result 10-20, module at most 3 words, TC###.
  - Screenshots: `Device.capture_evidence()` is called inside each check at the proof moment (validation message visible, digits typed or shown, landing screen). The wrapper saves that instead of a screenshot taken after cleanup. Server-reply messages (CP-010) are captured about 2 s after Submit.
  - CP-011 used to tap fixed coordinates (987, y) that miss the eye icons on the vivo. It now taps them by id (`currentPasswordHideShow`, `pinPasswordHideShow`, `passwordHideShowReEnter`). Its previous failure was a test bug.
  - The CP-003 to CP-010 result messages now state only what is verified (PIN unchanged, screen stays open). The CP-010 text no longer claims an API response that is not checked.
  - Verified on the vivo V2143: 13/13 pass, and every screenshot shows its evidence. To add specs for other modules, add entries to `QA_SPECS`, run the validator, then run "Sync Appium tests from code".
- **Live "Now running" test (2026-12-02, agent 1.2.2).**
  - The Appium conftest (`pytest_runtest_logstart` / `pytest_runtest_logreport`) and the new Robot listener `Unified_Cockpit/utils/robot_live_listener.py` print flushed markers:
    - `[RUNNING] <nodeid | test name>`
    - `[RESULT] PASSED|FAILED|ERROR|SKIPPED|RERUN <...> <secs>s` (Robot: `PASS|FAIL|SKIP`)
  - `execution_engine._handle_live` turns the markers into readable log lines (▶ / ✓ / ✗ / ↻) and calls `on_live`. That updates `current` ("CODE · name") and the live pass/fail/skip counts through the existing SSE `progress` event. Final results still come from `output.xml` / `results.json`.
  - The device-job log is consumed only in complete lines, so a marker split across two uploads is not lost.
  - UI: a "Now running" bar above the Orchestrator terminal (test code and name, "Test N of M", per-test timer, segmented progress bar). If the page is opened mid-run it falls back to polling `/api/execution/status`. The team dashboard has a compact version.
  - The team dashboard Run button now handles `TEST_DATA_REQUIRED`: it shows the test data (masked) in a confirm dialog and retries with `test_data_confirmed`.
- **ElectreeFi dark theme on every page (2026-12-02).**
  - The login page was redesigned (dark night-green, TechPerspect and ElectreeFi logos, glass sign-in card). `/` now redirects to `/login`; `landing.html` is unused.
  - The inner pages (`super_admin`, `user_dashboard`, `reports_hub`, legacy `cockpit` with `unified.css`) were recoloured once, property by property, from the light slate/sky palette to the dark green palette.
    - Brand green: `#4ca85b`, light `#7fd99a`, dark `#2f7d3e`. Electric-blue accent: `#38bdf8`. Text: `#eef7f1` / `#b4c6bb` / `#7d9187`.
  - Each page links `static/css/ef-theme.css` after its own `<style>`. It provides:
    - Space Grotesk / Nunito Sans fonts and the glowing grid background
    - glass sidebar, topbar, cards and modals
    - dark form fields, the Chrome autofill fix, `color-scheme: dark` and scrollbars
  - The ElectreeFi logo now appears next to TechPerspect in every header.
  - **When adding new UI, use dark-palette colours** (or the `--ef-*` variables), not light hex values like `#ffffff` or `#f8fafc`.
  - Logo PNGs are git-ignored by `*.png`; add new ones with `git add -f`.
- **Overview dashboard rebuilt (2026-12-02).**
  - All numbers are real; the old hard-coded "142 runs / 94.2% pass" and the audit table are gone. The audit trail stays on its own page.
  - `/api/admin/dashboard-stats` returns:
    - `automation`: active, runnable tests per Web / Android / iOS
    - `runs`: from `reports_registry.json` (Orchestrator and Cron): 30-day run count, test count and pass rate (passed / (passed + failed)), a 14-day daily series, the last 8 runs, and the last run
    - per-client coverage plus that client's last run
    - `schedules`: active cron jobs, ordered by `next_execution_at`
    - `devices`: computers and phones online within the last 60 s
  - The page shows:
    - KPI tiles: automated tests, runs in 30 days, pass rate, Device Lab
    - a 14-day stacked Passed/Failed/Skipped bar chart with a hover tooltip, next to a Last run card
    - client coverage cards
    - Recent runs next to Scheduled runs
  - Registry runs from before 2026-12-02 include cron results from when cron still faked passes, so early history looks better than reality.
- **Orchestrator test modules panel (2026-12-02).**
  - The list fills the column height. Rows are large clickable cards with a test-count badge, and a summary bar shows "N test cases will be executed (M modules)".
  - `/api/admin/modules` now also returns `runnable_count`: active Robot/web tests plus Appium tests that have a `pytest_nodeid`.
  - The Orchestrator lists only modules with `runnable_count > 0`, so E2E-only modules no longer appear. The platform pill counts use the same number.
  - A module run (`module_ids`) executes only runnable tests, so the total matches the count shown.
  - The Cron module picker hides modules that have 0 tests.
- **Pre-requisite test data (step 4 of the Orchestrator, 2026-12-02).**
  - One profile per client and platform in the new table `test_data_profiles (project_key, platform web|android|ios, data_json, updated_by/at, verified_by/at)`:
    - web: Portal URL, User ID, Password, 2FA, Notes
    - android / ios: Login mobile number, Login PIN, Notes
  - **Seeding and mirror.** Rows are seeded on first read from `test_env_config.json`:
    - web: `chargein→chargein_web`, `electreefi→electreefi_cms`, `vida→vida_prod`
    - Charge_IN mobile: `mobile_apps.android/ios`
    - Every save is mirrored back into both `test_env_config.json` copies, so legacy runners and Robot `config/clients.py` see the same values.
    - ElectreeFi and VIDA app logins start empty and must be filled in the UI.
  - **The Orchestrator shows the data the run will use.** Secrets are masked, and **Show** calls `/api/test-data/reveal`, which is audited.
    - **Edit test data** opens a form; a blank password or PIN keeps the stored value.
    - The Run button stays disabled until required fields are filled and the user ticks "I have checked this test data".
    - The tick resets on every client or platform change and after each run.
  - **Server side.** `/api/execution/run` returns 400 `TEST_DATA_REQUIRED` if the data is incomplete or `test_data_confirmed` is missing, then records `verified_by/at`.
  - **The engine injects the data.**
    - Robot gets `--variable LOGIN_USERNAME/LOGIN_PASSWORD/BASE_URL/LOGIN_URL/...` plus the page URLs re-derived from the host.
    - Device jobs get `CIA_USER_MOBILE/PIN` and `EF_USER_MOBILE/PIN` (iOS also gets `CHARGEIN_IOS_USER_*`).
    - The run log prints a `[TEST DATA]` line (no secrets), and the report registry entry stores it.
    - Cron uses the same stored data; missing data is added to the run warning in the email.
  - **API** (logged-in users with access to the client):
    - `GET /api/test-data?project_key=`
    - `POST /api/test-data {project_key, platform, data}`
    - `POST /api/test-data/reveal`
    - Audit actions: `TEST_DATA_UPDATED`, `TEST_DATA_REVEALED`.
- **Test Case Master Catalog explorer (2026-12-03).**
  - The flow is: 1. client pills, 2. three count cards (CMS Web = `robot`, Android / iOS App = `appium` with an Android/iOS split, Complete E2E = `e2e`), 3. a module-wise list with Client / App / Total and Export (.xlsx).
  - Clicking a module filters the table to that module, and "Export selected module" appears. Clicking an active card again clears it.
  - New endpoint: `GET /api/admin/test-cases/summary?project_id=` (login, project-scoped). Active cases only.
  - `/api/admin/test-cases/export` now also excludes inactive rows (`include_inactive=1` to keep them), so export totals match the cards.
- **Charge_IN Sign Up: 13 not-applicable cases (2026-12-03).**
  - The Charge_IN Registration screen has only Mobile Number, the agree checkbox and Register. SGN-014 to 022 and SGN-025 (Name), SGN-034 and 035 (Email) and SGN-037 (Corporate) came from the ElectreeFi Java suite.
  - These cases are in `chargein_phase3_runner.NOT_APPLICABLE`. The device-check wrapper collects them and reports **Skipped** with the reason, with no phone action and no screenshot. The phone fixture is now requested lazily, only for real checks.
  - `staging/test_signup.py`: TCSU34, TCSU35 and the Corporate test now skip when the field is absent, instead of passing.
  - After deploy, run **Sync Appium Tests from Code** to add them under "Android - Sign Up & Registration".
  - Next step: real checks for the 17 phone-only Sign Up cases (SGN-007 to 013, 023, 024, 026 to 033). This needs the vivo connected.
- **Charge_IN app feature modules (2026-12-03).**
  - `appium_catalog_sync.FOCUS_MODULES` merges the hand-written device checks and the converted staging tests of a feature into one module each:
    - `mob_app_login` Login (29)
    - `mob_app_signup` Sign Up (40)
    - `mob_app_vehicles` Manage Vehicles (13)
    - `mob_app_legal` Legal Documents (9)
    - `mob_app_change_pin` Change PIN (16)
  - The charging classes inside `test_login_auth.py` moved to "Mobile - Charging (Payment Gateway & Wallet)" (21).
  - `SUPERSEDED` lists 39 staging tests already covered by a device check. They are kept inactive in the feature module, and the sync re-applies this every time.
  - Synced `mob_*`/`ios_*` modules left with no rows are removed, except any module a cron job uses.
  - The engine now runs `/device_checks/` node ids before converted tests in a phone job, because an Appium (UiAutomator2) session breaks `uiautomator dump`.
  - **Known check defects found in review:**
    - LOG-002 to LOG-005 return PASSED without any phone action (fake). LOG-001 only checks that home is open.
    - MV-004 crashes: `_find(cls=, index=)` is not supported.
    - MV-009 always returns FAILED without testing.
    - MV-012 always fails: it reads `mfg_sp["node"]`, which `_find` never sets.
    - MV-006, MV-007, MV-008 and MV-012 tap menu items by fixed offsets.
    - LD-009 matches a hard-coded x=1082.
- **Charge_IN Login and Sign Up rewritten as real device checks (2026-12-03).**
  - Explored on vivo V2143 (app 1.0.10, staging). The screen IDs, toast texts and behaviour are documented at the top of `_check_auth()` in `chargein_phase3_runner.py`.
  - **Toasts:** `Device.toasts(action)` reads Toast text from `adb shell uiautomator events` on a reader thread.
    - Killing the process before reading loses the buffered output.
    - The listener must be stopped before the next `uiautomator dump`, otherwise the dump is killed (exit 137).
  - **The PIN screen is FLAG_SECURE**, so its screenshots are blank; those results rely on the toast text and screen state.
  - **Login (18 cases).**
    - LOG-001 to LOG-006 are rewritten; the old LOG-002 to LOG-005 were fake passes.
    - Added: LOG-030 (location denied; the permission is restored in `finally`), LOG-040 (unregistered), LOG-047 (blank or short PIN), LOG-048 (eye icon), LOG-049 (logout cancel), LOG-050 (screen elements), LOG-051 (PIN back), LOG-053 (wrong OTP).
    - Skipped with reason: LOG-031 (lockout risk), LOG-052 (needs OTP).
    - Not applicable: LOG-045 and LOG-046 (India-only, +91 fixed).
  - **Sign Up (44 cases).**
    - Real checks: SGN-007 to 013, 023, 024, 026 to 033, plus new SGN-041 to 044 (Sign Up link, Set a PIN dialog, already registered, checkbox toggle).
    - Skipped: OTP/CMS cases SGN-001 to 006, 036, 038 to 040.
    - Not applicable: the 13 Name, Email and Corporate cases.
  - `AUTH_CHECKS`, `SKIPPED_CHECKS` and `NOT_APPLICABLE` drive collection in `test_chargein_device_checks.py`. Skipped ones need no phone.
  - Other checks re-login automatically when the app is logged out, and the phone fixture logs back in at teardown.
  - Report specs: `utils/chargein_qa_specs_auth.py` (75 specs incl. Change PIN, validator clean).
  - All converted staging Login and Sign Up tests are superseded. Login and Sign Up modules now contain only device checks.
  - **App findings:**
    - SGN-024: 4 quick taps on Register can stack 2 "Set a PIN" dialogs (no debounce, intermittent).
    - The T&C page title reads "Term and Conditions".
    - A fresh PIN screen enables Verify with an empty PIN and gives no message.
  - `MODULE_PRIORITY` in `admin_api.py` lists Sign Up, Login, Change PIN, Manage Vehicles and Legal Documents first, with a number badge, in the catalog and the Orchestrator.
  - The test account is from the test data (Android: 9025092760). LOG-005 and LOG-053 send a real OTP SMS to that phone on every run.
- **Sign Up / Login clean-up and Manage Vehicles rewrite (2026-12-03).**
  - **Removed, not skipped:** the 15 not-applicable cases are out of the suite: SGN-014 to 022, 025, 034, 035, 037, LOG-045, LOG-046. The catalog now has Sign Up 31 and Login 16.
  - **Sign Up end to end (SGN-001 to 006, 036, 038 to 040) is written and parked.**
    - `_check_signup_e2e()` plus `utils/chargein_cms.py`. The CMS deletes an End User; a person ticks the reCAPTCHA once per run.
    - The CMS delete only runs on the approved sign-up number (`allowed=`). The OTP is read from the phone's SMS inbox, or typed by a person.
    - Parked in `SKIPPED_CHECKS` (`_E2E_PARKED`) because staging will not re-register a CMS-deleted number: Register says "already registered", Login says "not registered", and the number is invisible in the CMS. Example: 9991135395.
    - CMS credentials come from `CIA_CMS_*` env vars or `test_env_config.json` and are not kept in code.
    - Finding: leaving the OTP unverified still creates the account, but PIN login then asks for the OTP again.
  - **Manage Vehicles (13 cases)** is rewritten in `_check_mv()` and verified on a OnePlus CPH2487.
    - The screen IDs and texts are documented above `_MV_CLOSERS`.
    - The 3-dots menu is a PopupMenu that is missing from `uiautomator dump`. `popup_pick()` reads the item names from accessibility events (`Device.events`), finds the grey menu panel in a screenshot, and taps the row. No pixel offsets, so it works on any screen size.
    - Delete and Mark Preferred are always closed with CANCEL; Back does not close the delete dialog. Assign and Allocated Users never press Assign or Deallocate.
    - MV-009 and MV-013 add a vehicle and delete only the vehicle they created.
    - The specs are in `utils/chargein_qa_specs_mv.py`. The staging `test_addvehicle_TCMV004` is superseded by MV-013.
    - **Results:** 11 passed, 2 real app bugs:
      - MV-009 (BUG-013): a duplicate number with a trailing space is saved.
      - MV-010 (BUG-014): capacity is shown in kW instead of kWh.
  - `wake_unlock()` wakes the phone and enters a PIN lock from `CIA_DEVICE_UNLOCK_PIN` (env only, never in code).
- **Contact Us, FAQ's, Complaint or Grievance and Support Ticket modules (2026-12-03): 38 device checks.**
  - **Code:** `utils/chargein_support_checks.py` (prefixes CU, FAQ, CG, ST), dispatched from `check()`. The IDs are in `SUPPORT_CHECKS`, and the specs in `utils/chargein_qa_specs_support.py`.
  - **Modules:** `mob_app_contact`, `mob_app_faq`, `mob_app_complaint` and `mob_app_support_ticket`, shown in priority order 6 to 9. The old staging tests TCSP02, TCSP08, TCSP09 and TCCT01 to 03 are superseded.
  - **Contact Us:** the email recipient is read from the Gmail compose To chip, then the draft is discarded. The phone number is read from the dialer's `digits` field, with no call placed. The address is compared exactly.
  - **FAQ's:** the reviewed text of all 31 answers is in `utils/chargein_faq_content.py`.
    - Answers appear in the dump only while expanded. `_faq_answer()` expands a question, compares the new text nodes without whitespace, and collapses it again.
    - FAQ-010 lists the 5 grammar errors found in review.
  - **Support Ticket:**
    - The dropdowns are PopupWindows; the options are in `text1`.
    - Station suggestions are a popup missing from the dump, so the first row is tapped just below the field.
    - Attach Doc uses a generated test image or 6 MB PDF that is pushed to the phone and deleted afterwards. Personal photos are never picked.
    - No check submits a complete ticket. A real-submit case still needs the owner's approval.
  - **Parser fix:** `_nodes()` now reads single-quoted XML attributes. `uiautomator` writes `text='…"…"…'` when the text contains a double quote, and such texts were empty before.
  - **Results on OnePlus CPH2487:** 34 passed. The 4 failures are real app issues:
    - FAQ-010: 5 text errors.
    - ST-006: "Payments" is listed twice under Complaint; Business Inquiry and Request > Chargers have no sub category, so they can't be submitted.
    - ST-015: a 6 MB PDF is accepted.
    - Also noted: the attachment label reads "file_uploaded", and "Complaint " has a trailing space.
- **Homepage cases (2026-12-03): 45 cases in 11 modules, written but not automated.**
  - The cases are in `utils/chargein_home_cases.py`.
  - **Modules and prefixes:**
    - HSL Search Location, HFL Filter, HNT Notifications, HAV Available
    - HNS Nearby Stations (20 Km), HLG Legend, HFV Favourite, HSR Saved Route
    - HCS Charging Stations, HRF Refresh, HLI Location Icon
  - **Catalog:** modules `mob_app_home_*`, shown in priority order 10 to 20.
  - All cases are collected and reported as Skipped (`HOME_PENDING`) until each device check is built. The Home screen IDs are listed in the file header.
- **Edit Profile and Delete Profile (in progress).**
  - The checks are written in `chargein_support_checks.py` (EP-001 to 015, DP-001 to 005), but they are not collected yet (`PROFILE_READY = False`).
  - EP-001 to 008 are verified (EP-006 is a real bug: a 46-letter name is accepted). EP-009 to 015 and DP-001 to 003 still need a full run, and the specs are still to be written.
  - DP-004 and DP-005 stay Skipped, because OK deletes the shared account permanently.
  - Typing uses the Appium EmptyIME, because SwiftKey autocorrects. Every saving check restores the profile snapshot.
  - The test account's PIN Code is now 201001 (it was "ABCDEF", which the app cannot type).
- **Module merge (2026-12-04): 39 modules became 34, and 571 active cases became 543.**
  - Configured in `appium_catalog_sync.py` (`_DEVICE_PREFIX`, `_P3_MODULE`, `_STAGING_FOCUS`, `SUPERSEDED`, `SUPERSEDED_CLASSES`).
  - **Edit Profile** (`mob_app_edit_profile`) holds the PRF checks and the staging TCEP tests. TCEP001/02 are covered by PRF-002/003, and the second copy of the class (`TestEditProfileTest2`) is retired. EP/DP go here once `PROFILE_READY` is set.
  - **Settings** (`mob_app_settings`) holds TCST01 to 07 and TCSP10.
  - **Homepage - Saved Route** holds SR-001 to 012. HSR-001 to 005 duplicated them, so they are dropped (`HOME_MERGED` in `chargein_home_cases.py`).
  - **Phase 3 is split by check number:**
    - P3-001 to 003 go to App Branding
    - P3-010 to 012, 020, 021, 024 and 025 go to Homepage - Filter
    - P3-022 and 023 go to Homepage - Nearby Stations
    - P3-030 to 032 go to Homepage - Charging Stations
    - P3-040 and 041 go to Homepage - Legend
    - P3-042 goes to Homepage - Available
  - **Miscellaneous:** the 5 filter tests move to Homepage - Filter and Homepage - Favourite. 10 scratch or demo functions and 3 copies are retired.
  - "Subscriptions Complaints" is renamed **Mobile - Subscriptions**.
- **Hidden modules (2026-12-04):** at the user's request, 10 modules are hidden from the UI with `HIDDEN_MODULES` in `appium_catalog_sync.py`. They are Map Station Charging, Scan QR Charging, Charging (Payment Gateway & Wallet), iOS Sanity, RFID Plug Charge, Wallet Payments, Bookings Routes, Miscellaneous, Subscriptions and Static Pages. Their rows are kept with is_active = 0 and are never deleted. Remove a module's code from the set and re-sync to show it again.
- **Server restart helper:** `~/restart_cockpit.sh <old_pid>` kills that exact PID, clears `__pycache__`, and starts the server with `setsid nohup`. Get the PID with `ps -eo pid,args | grep "[u]nified_server.py"`.
- **Deploy from Windows:** the deploy SSH key is `%USERPROFILE%\.ssh\id_ed25519` (`cockpit-deploy@TPCOMP55`). Use `git -c core.autocrlf=false archive` and `scp`, then run `sed -i 's/\r$//'` on the uploaded files, because Windows checkouts are CRLF.

## 9. Known Limitations & Technical Backlog (Verified 2026-12-01, updated 2026-12-02)

1. **Device Lab limits**:
   - Each agent runs one job at a time, so two phones on the same node run one after the other.
   - E2E (App + Web) scenarios have no runnable code yet and are reported as Skipped.
   - The `tests/android/live` (production) suite is intentionally not synced.
   - Robot catalog cases whose names do not match a test in the matched `.robot` file are now **Skipped** (previously fake-passed). Expect the Skipped count to rise until the catalog names are aligned.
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
   python -m py_compile Unified_Cockpit\unified_server.py Unified_Cockpit\utils\db_manager.py Unified_Cockpit\utils\auth_service.py Unified_Cockpit\utils\admin_api.py Unified_Cockpit\utils\cron_scheduler.py Unified_Cockpit\utils\execution_engine.py Unified_Cockpit\utils\device_api.py Unified_Cockpit\utils\appium_catalog_sync.py Appium\device_agent\agent.py Appium\tests\conftest.py
   ```
   For Appium changes, also check collection: `cd Appium; venv\Scripts\python -m pytest --collect-only -q tests/android/staging tests/ios` (expect 444 tests).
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
