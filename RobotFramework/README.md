# ElectreeFi Web Automation Framework

Robust, modular web test automation framework built using **Robot Framework**, **Python 3.12**, and **SeleniumLibrary**.

---

## 📁 Project Structure

```text
D:\ElectreeFi\automation\
│
├── venv\                        # Isolated Python virtual environment
│
├── config\                      # Configuration files
│   ├── clients.py               # Client registry: host, login, SharePoint mapping per client
│   └── test_config.robot        # Default browser, timeouts; loads clients.py for ${CLIENT}
│
├── resources\                   # Reusable components (Page Object Model), shared by every client
│   ├── common_keywords.robot    # Browser initialization, teardown, global helpers
│   ├── locators\                # Element locators (XPaths, CSS selectors, IDs), one file per page
│   └── pages\                   # Page-specific keywords & action methods, one file per page
│
├── tests\                       # Test suites, one folder per client (same suites in each)
│   ├── electreefi\              # ElectreeFi        https://ev.electreefi.com
│   ├── chargein\                # Charge_IN         https://web-chargein.m-devsecops.com
│   └── vida\                    # VIDA              https://charging-dev.vidaworld.com
│       ├── alert_management_tests.robot         # Alert Configuration & My Alerts
│       ├── charging_station_creation_test.robot # Station creation & CPO selection test
│       ├── login_tests.robot                    # Authentication & dashboard test
│       ├── energy_management_tests.robot        # Charger Load & Energy Consumption reports
│       ├── menu_link_health_tests.robot         # GENERATED: every sidebar menu page opens (tag: link_check)
│       ├── pos_management_tests.robot           # POS Device Inventory & Device Models
│       └── smoke_tests.robot                    # Fast sanity & library validation tests
│
├── results\<client>\            # Test execution artifacts per client (logs, reports, screenshots)
│   ├── report.html
│   ├── log.html
│   └── output.xml
│
├── requirements.txt             # Project Python dependencies
├── run_tests.bat                # 1-click Windows batch runner
├── run_tests.ps1                # PowerShell test runner with CLI parameters
└── README.md                    # Documentation
```

---

## 🏢 Clients

The same EVSP portal is tested for several clients. Each client is an entry in `config/clients.py`
(host, login, SharePoint mapping) and a folder `tests/<client>/` with its own copy of the suites,
so a client's tests can be changed without affecting the others. Page objects and locators in
`resources/` are shared.

| Key | Client | Portal |
|---|---|---|
| `electreefi` | ElectreeFi | https://ev.electreefi.com |
| `chargein` | Charge_IN (Mahindra) | https://web-chargein.m-devsecops.com (login has reCAPTCHA) |
| `vida` | VIDA | https://charging-dev.vidaworld.com |

Always run a client's folder with its `CLIENT` variable; a mismatch fails at once:

```powershell
.\venv\Scripts\robot.exe --variable CLIENT:vida --outputdir results\vida tests\vida
.\run_tests.ps1 -Client chargein -Suite all
```

To add a client: add an entry to `CLIENTS` in `config/clients.py`, copy `tests/electreefi` to
`tests/<key>`, and (for bugs) map its host in `bug_logger/config.json` → `environment_by_host`.
The runner UI picks it up on refresh.

---

## 🚀 Quick Start Guide

### 1. Activating the Virtual Environment

Open PowerShell or Command Prompt in `D:\ElectreeFi\automation`:

**PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt (cmd):**
```cmd
venv\Scripts\activate.bat
```

---

### 2. Running Tests

#### Option A: One-Click Execution (Batch Script)
Simply double-click `run_tests.bat` or run:
```cmd
run_tests.bat
```

#### Option B: PowerShell Runner (`run_tests.ps1`)
Run all tests:
```powershell
.\run_tests.ps1
```

Run in **Headless mode** (background, no browser popup):
```powershell
.\run_tests.ps1 -Headless true
```

Run with **Edge** browser:
```powershell
.\run_tests.ps1 -Browser edge
```

Run only specific tags (e.g., `smoke`):
```powershell
.\run_tests.ps1 -Tags smoke
```

Run with custom Environment and Trigger mode:
```powershell
# Default (Staging / Manual)
.\run_tests.ps1

# Scheduled Daily Cron Run
.\run_tests.ps1 -Trigger Cron -Env Staging

# Production run
.\run_tests.ps1 -Trigger Manual -Env Production
```

You can also regenerate the Executive Report at any time without re-running tests:
```powershell
.\venv\Scripts\python.exe generate_report.py --env Staging --trigger Manual
.\venv\Scripts\python.exe generate_report.py --env Staging --trigger Cron
```

#### Option C: Native Robot CLI
With the virtual environment activated:
```bash
robot --outputdir results tests/
```

Or directly using the virtual environment's executable:
```bash
.\venv\Scripts\robot.exe --outputdir results tests/
```

---

## 📊 Viewing Test Reports
After running tests, open the generated HTML files in any web browser:
- **`results/report.html`**: Executive high-level test summary and statistics.
- **`results/log.html`**: Detailed step-by-step logs with captured screenshots and execution timings.

---

## 🔗 Menu Link Health (tag `link_check`)

`tests/menu_link_health_tests.robot` has one test per sidebar menu page and fails when a page returns
HTTP 404/500, shows a server error page, or sends the user back to the login page.

```powershell
.\venv\Scripts\robot.exe --variable CLIENT:electreefi --include link_check --outputdir results\electreefi tests\electreefi     # all menu pages
.\venv\Scripts\robot.exe --variable CLIENT:electreefi --include menu_roaming --outputdir results\electreefi tests\electreefi   # one menu group
```

The last test also checks pages added to the menu later. Menu ids differ per client portal, so regenerate the
suite for each client (replace `vida` with the client key):

```powershell
.\venv\Scripts\robot.exe --variable CLIENT:vida --outputdir results\menu_vida tools\collect_menu_links.robot
.\venv\Scripts\python.exe tools\generate_menu_link_tests.py results\menu_vida\menu_links.json vida
```

---

## 🛠️ Adding New Tests & Pages

1. **Locators (`resources/locators/`)**:
   Add new element locators (IDs, CSS selectors, XPaths).
2. **Page Keywords (`resources/pages/`)**:
   Import your locators and encapsulate UI actions into readable, reusable keywords.
3. **Test Suites (`tests/`)**:
   Create a new `.robot` file, import `resources/common_keywords.robot` and your page keywords, and define your test scenarios.
