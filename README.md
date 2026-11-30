# ElectreeFi Automation Framework

This directory contains the complete test automation suite and test orchestration infrastructure for the ElectreeFi platform.

## Test Coverage & Migration Status

- **Total Automated Test Inventory:** 693 Tests (100.0% Coverage)
- **Target Platform:** Python 3.12 + Appium + Pytest
- **Legacy Source:** Eclipse + Selenium/Appium Java Suite (`ElectreeFi_Android`)
- **Staging Suite:** 426 Tests across 13 modules in `Appium/tests/android/staging/`
- **Live Production Mirror Suite:** 267 Tests across 6 modules in `Appium/tests/android/live/`
- **Verification Status:** `pytest tests/android --collect-only -q` collects all 693 tests in 0.25s with 0 errors.

## Directory Structure

```
D:\ElectreeFi\Automation\
├── Appium\                  # Mobile App Automation (Android & iOS)
│   ├── apps\                # Target APKs & IPAs
│   ├── config\              # Desired Capabilities & Appium Configs
│   ├── pages\               # Mobile Page Object Model (POMs)
│   │   └── android\         # 15 Android POMs (Login, SignUp, PIN, Stations, Wallet, etc.)
│   ├── reports\             # HTML Test Execution Reports
│   ├── tests\
│   │   ├── android\
│   │   │   ├── staging\     # 13 Staging Modules (426 Automated Tests)
│   │   │   └── live\        # 6 Live Production Modules (267 Automated Tests)
│   │   └── archive_drafts\  # Preserved Early Prototypes
│   ├── utils\               # Mobile Runners & Driver Factory
│   ├── venv\                # Python Virtual Environment for Appium
│   └── start_appium.bat     # Launches Appium Server on Port 4723
│
├── RobotFramework\          # Web CMS Automation (Robot Framework)
│   ├── config\              # Multi-Client Portals (clients.py, test_config.robot)
│   ├── resources\           # Page Keywords & Locators
│   ├── results\             # Client Test Execution Artifacts & XML Logs
│   ├── tests\               # Robot Test Suites (chargein, electreefi, vida, mahindra)
│   ├── venv\                # Python Virtual Environment for Robot Framework
│   ├── generate_report.py   # Web Test Report Generator
│   └── run_tests.bat        # CLI Web Test Runner
│
├── Unified_Cockpit\         # ElectreeFi Unified Test Orchestrator v3.0
│   ├── static\              # Cockpit CSS, JS, Branding & Telemetry
│   ├── templates\           # Cockpit HTML Templates (cockpit.html)
│   └── unified_server.py    # Flask Orchestrator Server (Port 5050)
│
├── E2E_Workflows\           # End-to-End Pipeline & Hardware Simulation
│   ├── ocpp_simulator_runner.py  # Virtual Charger & OCPP 1.6J Server Simulator
│   ├── run_e2e_charger_flow.py   # Multi-Platform E2E Onboarding & Charging Pipeline
│   └── e2e_context.json          # Shared Session Context & Config
│
├── start_cockpit.bat        # 1-Click Launch for Unified Test Cockpit (Port 5050)
└── start_appium.bat         # 1-Click Launch for Appium Server (Port 4723)
```

## Quick Start

1. **Launch Unified Test Cockpit**: Run `start_cockpit.bat` or navigate to `http://127.0.0.1:5050` (or `http://192.168.1.181:5050` on LAN)
2. **Launch Appium Server**: Run `start_appium.bat` (listening on `http://127.0.0.1:4723`)
3. **Run All 693 Android Tests (Collect Only)**:
   ```bash
   pytest Appium/tests/android --collect-only -q
   ```
4. **Run Staging Suite**:
   ```bash
   pytest Appium/tests/android/staging -v -m regression
   ```
5. **Run Live Production Suite**:
   ```bash
   pytest Appium/tests/android/live -v -m live
   ```
