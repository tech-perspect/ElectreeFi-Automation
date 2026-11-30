# ⚡ Playwright Automation Framework (Python)

Pure Python and Playwright-based test automation framework with Page Object Model (POM), multi-tenant CMS portal support (**VIDA**, **Mahindra Charge_IN**, **ElectreeFi**), and an integrated **Web Runner Cockpit UI** running on `http://127.0.0.1:8080`.

---

## 📁 Project Architecture

```
D:\Playwright_automation\
├── config/
│   ├── clients.py                # Multi-client registry, routes, credentials, and aliases
│   └── settings.py               # Timeouts, viewport, Chromium options
├── pages/                        # Page Object Model (POM)
│   ├── base_page.py              # Core Playwright helpers, modals, screenshots, alerts
│   ├── login_page.py             # Login, credentials, reCAPTCHA notice, dashboard check
│   ├── charging_station_page.py  # Step 1 Station creation, dynamic ID extraction, deletion workflow
│   ├── charger_page.py           # Step 2 Charger creation (EXICOM, OCPP, Booking) & Step 2B Connector
│   ├── price_page.py             # Step 3 Pricing configuration (Category, Fixed rate 15.00/kWh)
│   ├── station_settings_page.py  # Step 4 Operational settings (Booking Level, Quick Charge)
│   ├── load_management_page.py   # Step 5 Smart Load Management limits (50 kW)
│   └── tabs_page.py              # Steps 6-11 Informational tabs verification
├── tests/
│   ├── conftest.py               # Pytest fixtures, browser context, automatic failure screenshot hooks
│   ├── common/
│   │   ├── onboarding_flows.py   # Full 11-step onboarding lifecycle (Chained & Standalone)
│   │   └── charging_station_flows.py # Station CRUD & 24x7 creation flows
│   ├── vida/                     # VIDA (Hero MotoCorp) test suites
│   ├── chargein/                 # Mahindra (Charge_IN / M&M) test suites
│   └── electreefi/               # ElectreeFi test suites
├── runner/                       # Web Runner Cockpit UI (Port 8080)
│   ├── server.py                 # Flask server with SSE real-time streaming & test execution
│   ├── templates/index.html      # Dark-themed Cockpit dashboard
│   └── static/
│       ├── css/style.css
│       └── js/app.js
├── screenshots/                  # Captured screenshots on step verification & failure
├── reports/                      # HTML test execution reports
├── start_runner.bat              # One-click launcher script (Port 8080)
├── start_runner.ps1              # PowerShell launcher script (Port 8080)
├── pytest.ini                    # Pytest configuration & markers
└── requirements.txt              # Python dependencies
```

---

## 🚀 Quick Start - Launching the Runner UI

Double-click `start_runner.bat` or run in PowerShell:
```powershell
D:\Playwright_automation\start_runner.bat
```
This starts the local runner server on **`http://127.0.0.1:8080`** and opens your browser directly into the Cockpit.

---

## 🧪 CLI Test Execution

Run tests directly via pytest:

```powershell
# Run VIDA master 11-step complete onboarding
.\venv\Scripts\pytest tests\vida\test_complete_onboarding.py -k "test_tc04"

# Run Mahindra in visible Chrome mode
.\venv\Scripts\pytest tests\chargein\test_complete_onboarding.py --visible

# Run Station Deletion for specific station IDs
.\venv\Scripts\pytest tests\vida\test_station_deletion.py --station-ids="552"

# Run multiple station deletion (fails if active chargers exist)
.\venv\Scripts\pytest tests\vida\test_station_deletion.py --station-ids="300,304,399"
```

---

## ✨ Key Features & Strict Assertions
1. **11-Step Sequential Onboarding Flow**:
   - Step 1: Charging Station Creation
   - Step 2: Chargers Creation (EXICOM Model, OCPP 1.6, Booking config)
   - Step 2B: Connector Configuration (Type-2 AC 11kW)
   - Step 3: Price Configuration (Fixed 15.00/kWh Draft)
   - Step 4: Station Settings (Booking Level, Quick Charge)
   - Step 5: Load Management (Smart Load Limits 50 kW)
   - Steps 6–11: Upload Photos, Staff Details, Captive Permissions, Site Layout, Additional Details, Audit History tabs
2. **Station Deletion Error Detection**:
   - If the server alerts: `"Can not delete charging station, some chargers are in active state"`, the test is **instantly marked as FAILED** with an evidence screenshot.
3. **Multi-Tenant Support**:
   - Seamless switching between VIDA, Mahindra (Charge_IN), and ElectreeFi portals.
