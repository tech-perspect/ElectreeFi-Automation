# ElectreeFi QA Automation: Manual Robot Framework Server Execution Guide

This Knowledge Transfer (KT) guide documents the complete reference of manual terminal execution commands for running Robot Framework test suites directly on the dedicated Linux automation server `192.168.1.20`.

- **Dedicated Host:** `192.168.1.20` (Ubuntu 24.04.3 LTS, `build-server-01`)
- **SSH User:** `amit` (Password: `Tech@123`)
- **Remote Automation Root:** `/home/amit/automation-framework/Robo_and_Appium/`
- **Virtual Environment:** `/home/amit/automation-framework/Robo_and_Appium/venv/`
- **Python / Robot Runtime:** Python 3.12.3 with Robot Framework 7.5.1
- **Target Staging Environment:** strictly `Mahi-Staging` (https://ev.electreefi.com)
- **Local Framework Directory:** [D:\ElectreeFi\automation](file:///D:/ElectreeFi/automation)
- **KT Document Path:** [D:\Automation_KT\MANUAL_ROBOT_FRAMEWORK_SERVER_COMMANDS_GUIDE.md](file:///D:/Automation_KT/MANUAL_ROBOT_FRAMEWORK_SERVER_COMMANDS_GUIDE.md)

---

## 1. Server Environment & Connection Prerequisites

### Step 1.1: Connect via SSH
From any terminal (PowerShell, Command Prompt, or Linux bash):
```bash
ssh amit@192.168.1.20
# When prompted, enter password: Tech@123
```

### Step 1.2: Navigate to Automation Root
```bash
cd /home/amit/automation-framework/Robo_and_Appium
```

### Step 1.3: Activate Virtual Environment
You can activate the virtual environment so that the `robot` command is available directly in your shell:
```bash
source venv/bin/activate
```
Alternatively, you can call the Python executable directly without activating:
```bash
/home/amit/automation-framework/Robo_and_Appium/venv/bin/python -m robot <options>
```

---

## 2. Tag-Based Execution Commands

The test suites are categorized using three standardized tags:
- **`Smoke`**: 2-3 essential tests per functional module (and 10 in Menu Link Health) to rapidly verify baseline system health and page availability.
- **`Critical`**: Mission-critical business transactions (Valid Login, Station Creation, Master E2E Flow, Dynamic Tariff, Charger Load, POS Inventory).
- **`Regression`**: Marked on **100% of all web test cases** across all projects.

### 2.1 Running Smoke Tests Only (`--include Smoke`)
Executes the fast baseline health checks:

```bash
# ElectreeFi Core CMS Smoke Suite (39 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --include Smoke --outputdir results/manual_smoke_electreefi RobotFramework/tests/electreefi/

# Mahindra Charge_IN Smoke Suite (38 tests)
robot --variable CLIENT:chargein --variable HEADLESS:true --include Smoke --outputdir results/manual_smoke_chargein RobotFramework/tests/chargein/

# VIDA Hero MotoCorp Smoke Suite (36 tests)
robot --variable CLIENT:vida --variable HEADLESS:true --include Smoke --outputdir results/manual_smoke_vida RobotFramework/tests/vida/
```

### 2.2 Running Critical Tests Only (`--include Critical`)
Executes only the high-severity business workflows:

```bash
# ElectreeFi Core CMS Critical Workflows (28 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --include Critical --outputdir results/manual_critical_electreefi RobotFramework/tests/electreefi/

# Mahindra Charge_IN Critical Workflows (27 tests)
robot --variable CLIENT:chargein --variable HEADLESS:true --include Critical --outputdir results/manual_critical_chargein RobotFramework/tests/chargein/

# VIDA Hero MotoCorp Critical Workflows (25 tests)
robot --variable CLIENT:vida --variable HEADLESS:true --include Critical --outputdir results/manual_critical_vida RobotFramework/tests/vida/
```

### 2.3 Running Full Regression Suite (`--include Regression`)
Executes all test cases in the project:

```bash
# ElectreeFi Core CMS Full Regression (148 tests across 12 suites)
robot --variable CLIENT:electreefi --variable HEADLESS:true --include Regression --outputdir results/manual_regression_electreefi RobotFramework/tests/electreefi/

# Mahindra Charge_IN Full Regression (147 tests across 11 suites)
robot --variable CLIENT:chargein --variable HEADLESS:true --include Regression --outputdir results/manual_regression_chargein RobotFramework/tests/chargein/

# VIDA Hero MotoCorp Full Regression (139 tests across 10 suites)
robot --variable CLIENT:vida --variable HEADLESS:true --include Regression --outputdir results/manual_regression_vida RobotFramework/tests/vida/
```

### 2.4 Running Combined Tags (Boolean Tag Expressions)
Robot Framework supports boolean operators (`AND`, `OR`, `NOT`) in tag selectors:

```bash
# Run tests that have EITHER Smoke OR Critical tags
robot --variable CLIENT:electreefi --variable HEADLESS:true --include "SmokeORCritical" --outputdir results/manual_smoke_crit RobotFramework/tests/electreefi/

# Run Regression tests but EXCLUDE Negative validation tests
robot --variable CLIENT:electreefi --variable HEADLESS:true --include Regression --exclude negative --outputdir results/manual_positive_only RobotFramework/tests/electreefi/
```

---

## 3. Project-Wise Command Matrix

| Target Project / Ecosystem | Execution Scope | Full Shell Command |
| :--- | :--- | :--- |
| **ElectreeFi Core CMS** | Smoke (39 tests) | `robot --variable CLIENT:electreefi --variable HEADLESS:true --include Smoke --outputdir results/electreefi_smoke RobotFramework/tests/electreefi/` |
| **ElectreeFi Core CMS** | Critical (28 tests) | `robot --variable CLIENT:electreefi --variable HEADLESS:true --include Critical --outputdir results/electreefi_crit RobotFramework/tests/electreefi/` |
| **ElectreeFi Core CMS** | Regression (148 tests) | `robot --variable CLIENT:electreefi --variable HEADLESS:true --include Regression --outputdir results/electreefi_all RobotFramework/tests/electreefi/` |
| **Mahindra Charge_IN** | Smoke (38 tests) | `robot --variable CLIENT:chargein --variable HEADLESS:true --include Smoke --outputdir results/chargein_smoke RobotFramework/tests/chargein/` |
| **Mahindra Charge_IN** | Critical (27 tests) | `robot --variable CLIENT:chargein --variable HEADLESS:true --include Critical --outputdir results/chargein_crit RobotFramework/tests/chargein/` |
| **Mahindra Charge_IN** | Regression (147 tests) | `robot --variable CLIENT:chargein --variable HEADLESS:true --include Regression --outputdir results/chargein_all RobotFramework/tests/chargein/` |
| **VIDA Hero MotoCorp** | Smoke (36 tests) | `robot --variable CLIENT:vida --variable HEADLESS:true --include Smoke --outputdir results/vida_smoke RobotFramework/tests/vida/` |
| **VIDA Hero MotoCorp** | Critical (25 tests) | `robot --variable CLIENT:vida --variable HEADLESS:true --include Critical --outputdir results/vida_crit RobotFramework/tests/vida/` |
| **VIDA Hero MotoCorp** | Regression (139 tests) | `robot --variable CLIENT:vida --variable HEADLESS:true --include Regression --outputdir results/vida_all RobotFramework/tests/vida/` |
| **EVUAT Infrastructure** | Smoke & Deployment | `robot --variable HEADLESS:true --include Smoke --outputdir results/evuat_smoke RobotFramework/tests/evuat/` |

---

## 4. Suite-Level & Individual Test Case Execution

### 4.1 Running a Single Test Suite File
To run all test cases contained within one specific robot file:

```bash
# 1. Login & Authentication Suite (8 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_login RobotFramework/tests/electreefi/login_tests.robot

# 2. Charging Station Creation Suite (8 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_station RobotFramework/tests/electreefi/charging_station_creation_test.robot

# 3. Master Complete Onboarding Flow (10 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_onboarding RobotFramework/tests/electreefi/complete_onboarding_test.robot

# 4. Energy Management & Metering Suite (5 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_energy RobotFramework/tests/electreefi/energy_management_tests.robot

# 5. POS Payment Terminals Suite (5 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_pos RobotFramework/tests/electreefi/pos_management_tests.robot

# 6. Alert Management & Rules Suite (5 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_alerts RobotFramework/tests/electreefi/alert_management_tests.robot

# 7. Menu Link Health Audit Suite (92 tests)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_menu RobotFramework/tests/electreefi/menu_link_health_tests.robot

# 8. End User Edit Suite (1 test)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_enduser RobotFramework/tests/electreefi/end_user_edit_tests.robot

# 9. Station Deletion Suite (1 test)
robot --variable CLIENT:electreefi --variable HEADLESS:true --outputdir results/suite_deletion RobotFramework/tests/electreefi/station_deletion_test.robot
```

### 4.2 Running an Individual Test Case by Exact Name (`--test`)
Use `--test` (or `-t`) followed by the test case header in quotation marks:

```bash
# Run TC01 Valid Login only
robot --variable CLIENT:electreefi --variable HEADLESS:true \
  --test "TC01: Valid User Authentication (Positive)" \
  --outputdir results/tc01_login \
  RobotFramework/tests/electreefi/login_tests.robot

# Run TC04 Master End-to-End Onboarding only
robot --variable CLIENT:electreefi --variable HEADLESS:true \
  --test "TC04: Master End-to-End Onboarding - Complete 11 Steps Sequential Flow (Positive Chained)" \
  --outputdir results/tc04_onboarding \
  RobotFramework/tests/electreefi/complete_onboarding_test.robot

# Run TC02 Create Station 24x7 Hours
robot --variable CLIENT:electreefi --variable HEADLESS:true \
  --test "TC02: Create Charging Station With 24x7 Hours Enabled (Positive)" \
  --outputdir results/tc02_station \
  RobotFramework/tests/electreefi/charging_station_creation_test.robot
```

### 4.3 Running Test Cases Using Pattern Matching
You can use wildcards (`*`) with the `--test` option:

```bash
# Run all test cases in login suite starting with TC01
robot --variable CLIENT:electreefi --variable HEADLESS:true --test "TC01*" --outputdir results/tc01_all RobotFramework/tests/electreefi/login_tests.robot

# Run all test cases containing the word 'Positive'
robot --variable CLIENT:electreefi --variable HEADLESS:true --test "*Positive*" --outputdir results/all_positive RobotFramework/tests/electreefi/
```

---

## 5. Runtime Flags & Variables Reference

Below is the standard options reference for executing Robot Framework suites in this repository:

| Flag / Parameter | Purpose | Example Usage |
| :--- | :--- | :--- |
| `--variable CLIENT:<name>` | Sets the target client configuration | `--variable CLIENT:electreefi` |
| `--variable HEADLESS:<bool>` | Runs Chrome in headless mode on Linux server | `--variable HEADLESS:true` |
| `--include <tag>` | Filters tests containing the specified tag | `--include Smoke` or `--include Critical` |
| `--exclude <tag>` | Skips tests containing the specified tag | `--exclude negative` |
| `--test <name>` | Selects a single test case by exact or pattern name | `--test "TC01*"` |
| `--outputdir <path>` | Sets directory for output.xml, log.html, report.html | `--outputdir results/my_run` |
| `--loglevel <level>` | Sets verbosity (`INFO`, `DEBUG`, `TRACE`) | `--loglevel DEBUG` |
| `--timestampoutputs` | Adds timestamp suffix to report files to avoid overwriting | `--timestampoutputs` |
| `--dryrun` | Validates syntax and keywords without opening browsers | `--dryrun` |
| `--rerunfailed <xml>` | Re-runs only the test cases that failed in prior run | `--rerunfailed results/output.xml` |

---

## 6. Background Execution & Detached Runs

When running full regression suites (which take several minutes), you can run them in the background using `nohup` so that disconnecting from SSH does not terminate execution:

### 6.1 Launching in Background with nohup
```bash
nohup /home/amit/automation-framework/Robo_and_Appium/venv/bin/python -m robot \
  --variable CLIENT:electreefi \
  --variable HEADLESS:true \
  --include Regression \
  --outputdir results/bg_regression_run \
  RobotFramework/tests/electreefi/ > results/regression_stdout.log 2>&1 &
```

### 6.2 Monitoring the Running Background Job
```bash
# Check if robot process is active
ps aux | grep robot | grep -v grep

# Stream live terminal output in real-time
tail -f results/regression_stdout.log
```

---

## 7. Report Generation & Result Inspection

### 7.1 Robot Framework Built-In Reports
After execution finishes, Robot Framework produces three core files in `--outputdir`:
- **`report.html`**: Visual summary chart showing total passed, failed, duration, and pass rate.
- **`log.html`**: Comprehensive keyword-by-keyword execution trace, DOM snapshots, and locator timings.
- **`output.xml`**: Structured test execution output consumed by CI/CD pipelines and Super Admin UI.

### 7.2 Generating Executive HTML Delivery Report
To compile the branded TechPerspect executive report with charts and KPI widgets:
```bash
python generate_report.py \
  --results-dir results/manual_regression_electreefi \
  --output-dir Reports/electreefi_delivery
```

---

## 8. Server Troubleshooting Runbook

### Problem 1: "WebDriverException: Message: unknown error: Chrome failed to start"
**Cause:**
On Linux servers without an X11 display server, Google Chrome cannot launch in headed mode.
**Remediation:**
Always ensure `--variable HEADLESS:true` is included in your command line.

### Problem 2: "NoSuchWindowException or DevToolsActivePort file doesn't exist"
**Cause:**
Insufficient `/dev/shm` shared memory partition or orphaned Chrome processes.
**Remediation:**
Clean up any orphaned Chrome processes on the server:
```bash
pkill -f chrome || true
pkill -f chromedriver || true
```

### Problem 3: "Session Not Created: version mismatch between Chrome and Chromedriver"
**Cause:**
System Google Chrome updated via apt without updating chromedriver.
**Remediation:**
The framework utilizes `webdriver-manager` automatically. Re-triggering the command will fetch the matching driver release into cache.
