# ElectreeFi Automation Framework

This directory contains the complete test automation suite and test orchestration infrastructure for the ElectreeFi platform.

## Directory Structure

```
D:\ElectreeFi\Automation\
├── Appium\                  # Mobile App Automation (Android & iOS)
│   ├── apps\                # Target APKs & IPAs
│   ├── config\              # Desired Capabilities & Appium Configs
│   ├── pages\               # Mobile Page Object Model (POM)
│   ├── reports\             # HTML Test Execution Reports
│   ├── utils\               # Mobile Runners (chargein_phase3_runner.py, driver_factory.py)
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
│   ├── templates\           # Cockpit HTML Templates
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

1. **Launch Unified Test Cockpit**: Run `start_cockpit.bat` or navigate to `http://127.0.0.1:5050`
2. **Launch Appium Server**: Run `start_appium.bat` (listening on `http://127.0.0.1:4723`)
