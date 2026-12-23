# CLAUDE.md: ElectreeFi Automation Platform

This file is read at the start of every Claude Code session in this repo. It covers how the project is laid out, the rules that must never be broken, how to deploy, and a step-by-step record of all the work done so far.
`HANDOVER.md` is the long reference: schema, endpoints, RBAC and Device Lab internals. This file stays short enough to read every time.

---

## 1. What this project is

- **Unified Cockpit** (`Unified_Cockpit/`) is a Flask web app on port 5050, served at `https://automation.electreefi.com`. It has these pages:
  - Overview
  - Projects & Assignments
  - Test Cases & Modules
  - Execution Orchestrator
  - Device Lab
  - Cron Setup
  - SMTP
  - Email Templates
  - Reports
  - Audit Trail
- **Robot Framework** suites test the CMS web portals in `tests/<client>/*.robot` and `resources/`. A synced copy lives under `RobotFramework/`.
- **Appium / pytest** tests for the Android/iOS apps live in `Appium/tests/`. The adb device checks live in `Appium/utils/`.
- **Device Agent** (`Appium/device_agent/agent.py`) runs on a PC or on the server. It polls the Cockpit, runs jobs on phones (pytest), runs headed Chrome web jobs (Robot), and now runs E2E jobs (Robot + phone). It updates itself when `AGENT_VERSION` goes up.
- **Execution engine** (`Unified_Cockpit/utils/execution_engine.py`) is the one `run_tests()` function used by both the Orchestrator and Cron. Nothing in it is simulated.
- **Clients (projects):**
  - Charge_IN (Mahindra): key `chargein`, CMS `web-chargein.m-devsecops.com`, plus the Android app
  - ElectreeFi Core CMS: key `electreefi`, staging `ev.electreefi.com`
  - VIDA World Hero

## 2. Paths and access

| What | Where |
|---|---|
| Local repo | `d:\ElectreeFi\automation` (git, Azure DevOps `origin/main`) |
| Local python | `d:\ElectreeFi\automation\venv\Scripts\python.exe` (set `PYTHONIOENCODING=utf-8`) |
| Server | `ssh amit@192.168.1.20` |
| Server code | `/home/amit/automation-framework/Robo_and_Appium` (**not a git repo**: deploy with `scp`) |
| Server python | `venv/bin/python3` (there is no `sqlite3` CLI; use python) |
| Database | `Unified_Cockpit/data/automation_platform.db` |
| Reports | `Reports/<Client>/<DDMMYYYY_HHMMSS>/report.html` |
| Demo material | `D:\Automation_KT\Demo` (**local only, never upload**) |

On the server, the engine runs Robot from the **root** `tests/` and `resources/`, not from `RobotFramework/tests`. A suite must sit in `tests/<client>/` to match the `CLIENT` variable (a safety guard).

## 3. Rules that must never be broken

1. **No secrets in code, docs, commits or chat.** This covers the CMS passwords (`config/clients.py`), the device PIN (env `CIA_DEVICE_UNLOCK_PIN` only), the SMTP app password and phone numbers. Before committing, scan the diff and count matches only; never print them.
2. **Never commit `Unified_Cockpit/data/automation_platform.db`.** It holds password hashes and logins.
3. **No fake passes.** A test that cannot run must SKIP with a clear reason. A defect must FAIL.
4. **Never restart the Cockpit during a cron run.** Cron #7 runs from about 03:00 to 03:50 IST. A restart kills the run thread. Before every deploy, check `pgrep -af 'python3? -m (robot|pytest)'`.
5. **Do not run CMS suites in parallel.** Runs share the same CMS user, so a second login kills the first session.
6. **Delete only what automation created.**
   - Stations: use the ledger `results/created_stations_<client>.json`.
   - Tickets: use `results/created_support_tickets.txt`.
   - Never delete the user's own saved routes or data.
7. **Push notifications reach real customers.** The suite stubs the submit. Only TC16 really sends, and only with `PUSH_REAL_SEND:true` plus a safe CPO that the user has named.
8. **Phone safety.**
   - Never tap OK on Delete Profile.
   - Never send email or place calls from the phone.
   - Never pick personal photos.
   - Test tickets must say "This is testing ticket, Please avoid!".
9. **Demo files stay local** in `D:\Automation_KT\Demo`; never put them on the server.
10. **Shared server:** `/var/www` and other teams' data belong to others. Do not touch them.

## 4. Deploy procedure (server)

1. Compile locally: `python -m py_compile <changed .py files>`. For `super_admin.html`, syntax-check the inline `<script>` with `node --check`.
2. Compare each server file with git `HEAD`. Only today's changes should differ; CRLF/LF-only differences are fine.
3. Check that no run is active: `ssh amit@192.168.1.20 "pgrep -af 'python3? -m (robot|pytest)' || echo NO_RUNS"`.
4. Back up the files: `mkdir -p ~/bak_<topic>_<YYYYMMDD> && cp --parents <files> ~/bak_.../`.
5. `scp` each file to the same relative path under `Robo_and_Appium/`.
6. Compile on the server: `venv/bin/python3 -m py_compile ...`.
7. Restart: `P=$(pgrep -f unified_server.py | head -1); ~/restart_cockpit.sh $P`. Then loop `curl http://127.0.0.1:5050/login` until it returns 200.
8. Verify the cron is scheduled again (cron_job_7 next run 03:00, morning email 10:00).
9. Commit locally, leaving out the DB, and push to Azure.

PowerShell tip: inline quotes break easily. Write scripts into the scratchpad and pipe them:
`Get-Content x.py -Raw | ssh amit@192.168.1.20 "cd .../Robo_and_Appium && venv/bin/python3 -"`.

## 5. Current state (18 Dec 2026)

- **Cron #7** "Charge_IN CMS Web - Nightly All Tests": runs daily at 03:00 IST on platform web with 106 tests, and emails the report at 10:00 IST.
- **Cron #4** ElectreeFi Web CMS: runs at 00:30 and emails at 10:00.
- **Charge_IN Critical set:** 58 tests (26 CMS, 3 E2E, 29 app), kept in 3 synced places: robot `Critical` tags, `Appium/utils/chargein_critical.py`, and DB `target_tags`.
- **Device Agent version 1.3.2.** Nodes: the user's PC, plus two team PCs that update on their next start.
- **Known real CMS defects:**
  - WEB_PUSH_013 and WEB_PUSH_014: the CMS accepts a past date/time.
  - ElectreeFi: Inventory 502, Roaming pages 404, Support Search User 500.

---

## 6. Work log, step by step

### Up to 1 Dec 2026: Cockpit basics
1. Renamed the report generator to `new_format_report_generator` and made the email templates and report mobile-friendly.
2. Captured Pass/Fail screenshots for every test and added a module-wise Excel export with a client filter.
3. Added Admin vs Team Member RBAC: project-scoped Test Cases, Orchestrator, Reports and Audit Trail.
4. Reports are saved under `Reports/<Client>/<DDMMYYYY_HHMMSS>`. View Report is disabled while a run is in progress.

### 2 Dec 2026: real execution and Device Lab
1. Built the **execution engine** and the **Device Lab**. Real Appium runs go to physical phones through the Device Agent, and cron uses the real engine instead of fake passes.
2. Added one-click Windows node setup, night mode for overnight runs, a per-phone unlock PIN, and agent self-update.
3. Redesigned the Orchestrator around client → platform → device/mode → modules, with a live "Now running" view.
4. Added pre-requisite **test data** per client/platform. The user must view and confirm it before every run, and it is passed into Robot and Appium.
5. Built the Overview dashboard with real KPIs, redesigned the login page, and added the ElectreeFi dark theme and logos.
6. Wrote `HANDOVER.md`.

### 3–4 Dec 2026: Charge_IN app catalog and device checks
1. Rewrote the Charge_IN Login (18) and Sign Up (44) tests as real device checks.
2. Added real device checks for Manage Vehicles (13), Contact Us, FAQs, Complaint/Grievance and Support Ticket (38).
3. Wrote 45 Homepage cases, which report Skipped until automated, then added 18 more Homepage cases.
4. Merged overlapping app modules (39 → 34). Duplicates were set `is_active=0`, never deleted.
5. Hardened device runs:
   - results are written after every test
   - the agent resumes after a crash
   - each test has a 15-minute limit
6. ElectreeFi Robot changes:
   - Station deletion goes only through the created-stations ledger.
   - Chargers are deleted before their station.
   - Four fake passes were removed.
   - The menu checker logs in again when the session drops.
   - Paths are portable.
7. The engine runs Robot suite files in file-name order, so setup suites run first and cleanup runs last.
8. Cron: a project-wide job with platform web runs only the CMS Robot tests.

### 6–7 Dec 2026: reCAPTCHA handling and security
1. Headless runs SKIP as "BLOCKED by reCAPTCHA" instead of waiting 120 s and failing. Onboarding edit tests only edit a station that automation created.
2. **Security hardening:**
   - Login is required on every page, API and report.
   - The session key is random.
   - `/api/config/env` masks secrets.
   - Login is limited to 8 failed attempts per 15 minutes.
   - Cookies are HttpOnly/SameSite, and security headers are set.
3. The Projects page counts only active automated tests, and the Overview skips demo and simulated runs.

### 8–9 Dec 2026: Charge_IN CMS nightly and Critical set
1. The client removed reCAPTCHA from the Charge_IN login, and a headless login was confirmed working.
2. Created **cron #7** (Charge_IN CMS web, 03:00, email at 10:00).
3. Removed 50 Charge_IN tests that did not apply (menus not in the Charge_IN sidebar, POS, and others). Remapped 8 menu IDs and fixed the Charge_IN test data (CPO, city).
4. Created the **Critical set** and the Orchestrator "Critical only" filter.
5. Added the **Push Notification (CMS)** suite (WEB_PUSH_001–016) with real sends stubbed.

### 10–16 Dec 2026: suites, analysis, KT
1. Added the **Support Ticket (CMS)** suite and the **Support Ticket E2E (CMS + App)** suite (13 tests). Tickets are logged in a ledger.
2. Ran the Push Notification tests locally and headed through the PC Device Agent, and made the report screenshots clear.
3. Cleaned up server disk space and pinned the Chrome version.
4. Explained that the Azure DevOps CI/CD page uses placeholder data. The user has not yet chosen between the 3 options.
5. Confirmed that bug 9405 (the kW value) is correct behaviour.
6. Analysed the cron failures:
   - 12 Dec: failures analysed.
   - 16 Dec: the CMS was down, and the cron form had been wiping platform `web`. The form was fixed.
7. Wrote EODs, the KT PDF (2 pages per topic) and the KT email.

### 17 Dec 2026: multi-user, import, cron fixes, screenshots, email, E2E
1. **Multi-user:**
   - Each user sees only their own devices and test data.
   - Team members' test data starts blank.
   - "Set up my PC" lets each user run Chrome and phones on their own PC.
   - Commit `19416e3`.
2. **Excel test case import** with a sample file download. Imported rows are `automation_status='manual'` and never count as automated. The "Open Legacy Cockpit" button was removed.
3. **Project delete** in Projects & Assignments, for super admins only.
4. **Cron 17 Dec analysis** (106 tests: 97 pass, 4 fail, 5 skip):
   - **CI-GEN-006 / TC06:** failed because the CMS allows only one pending price draft per station. The new keyword `Open Own Station Without Pending Price Draft` picks a ledger station without a draft, or SKIPs.
   - **E2E_SUPPORT_CMS_003:** the station autocomplete now lists "Name (I)" and "Name (R)", and the first typing opens no list. `Pick Station And First Charger` now retypes, triggers `autocomplete('search')`, and picks the visible matching option.
   - **WEB_PUSH_013 and WEB_PUSH_014:** real CMS defects (a past date/time is accepted).
5. **URL bar on screenshots** (`resources/url_bar_screenshot.py`):
   - Every web screenshot gets a Chrome-style bar with the page URL and the time.
   - It works through Robot `Capture Page Screenshot` and through `cms_web.shot()`.
   - Set env `SCREENSHOT_URL_BAR=0` to turn it off.
6. **Sharp report images:** report images are now lossless WebP at full 1920 px width, with a JPEG fallback.
7. **Cron email:**
   - It lists the tests that really failed, with their errors (stored in `cron_execution_history.failed_items`).
   - The sample row "TC_ET_DOC_001 Complete Device Ownership Change" was removed.
   - The "N of M test(s) did not run" banner was removed.
8. Committed `b469c50` and pushed it to Azure. The server already had the same code.
9. **E2E (Web + App) option in the Orchestrator:**
   - It runs E2E test cases that have a Robot suite on the PC the selected Android phone is plugged into: Chrome for the CMS, adb for the app.
   - The phone serial (`ANDROID_UDID`) and unlock PIN are passed to the suite, and the ticket ledger is copied back to the server.
   - With no phone selected or online, the tests SKIP with the reason.
   - Agent version bumped to 1.3.2.
   - Files: `execution_engine.py`, `device_api.py`, `admin_api.py` (`E2E_RUNNABLE`, `e2e_count`), `unified_server.py`, `super_admin.html`, `agent.py`.
   - Deployed (backup `~/bak_e2e_20261217`). **Not yet committed.**

---

## 7. Open items

- Commit and push the E2E Orchestrator change.
- Check the next cron #7 results: TC06 and the support tests 003–007 should pass, and the email should list only the real failures.
- Draft bugs for WEB_PUSH_013 and WEB_PUSH_014, if the user asks.
- E2E is not in the nightly cron yet; add it only if the user asks.
- The "E2E Onboarding Test" module (5 cases) has no script yet.
- Server disk is about 98% full.
- Azure DevOps CI/CD page: waiting for the user to pick option 1, 2 or 3.
- Rotate the secrets that are in git history. Untrack the DB file from git (needs a history rewrite and a force-push; never let the server pull a `git rm` of the live DB).
- TC16 (real push send) needs a safe CPO named by the user.
- Manage Subscriptions / Promocodes tests: waiting for screenshots.
