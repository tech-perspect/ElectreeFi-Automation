# Mahindra ChargeIN - Support Ticket Web Automation Framework
### Production-Grade Playwright + Python Automation Suite

> **Project Directory:** `D:\Support_Ticket`  
> **Platform:** CMS Web Portal (`https://web-chargein.m-devsecops.com`)  
> **Engine:** Playwright with Python & Pytest  
> **Architecture:** Enterprise Page Object Model (POM)  

---

## 📁 Directory Structure

```
D:\Support_Ticket\
│
├── config/                          # Configuration Layer
│   ├── settings.py                  # Standard timeouts, viewport (1920x1080), Chromium args
│   └── portal_config.py             # Mahindra ChargeIN credentials, URLs, the 8 statuses, 5 tabs
│
├── pages/                           # Page Object Model (POM) Layer
│   ├── base_page.py                 # Resilient waits, scroll-and-click, input fillers, modal handlers
│   ├── login_page.py                # Authentication, reCAPTCHA notice handler
│   ├── support_dashboard_page.py    # Left navigation (#SuperParent_343, #Parent_384), Status Metric Cards, Filter Grid, Export
│   └── ticket_detail_page.py        # 5 Detail Tabs:
│                                    #   Tab 1: Ticket Details & Click-to-Call
│                                    #   Tab 2: Attachments (Upload & S3 grid)
│                                    #   Tab 3: Tracker & SLA Engine (Countdown, Pause, Resume, Timeline)
│                                    #   Tab 4: Assignment History (Transfers audit)
│                                    #   Tab 5: Call Log (Telephony duration & status)
│
├── tests/                           # Pytest Test Automation Suites
│   ├── conftest.py                  # Fixtures: Browser lifecycle, authenticated_page, failure screenshot hook
│   ├── test_support_navigation.py   # TC-CMS-01: Menu navigation to Support Requests
│   ├── test_support_dashboard.py    # TC-CMS-02: Metric cards filtering & TC-CMS-10: Background export
│   ├── test_ticket_details.py       # TC-CMS-03: 5 Tabs loaded, TC-CMS-04: Demographics & Click-to-Call
│   ├── test_ticket_attachments.py   # TC-CMS-05: File upload & S3 grid validation
│   ├── test_ticket_tracker_sla.py   # TC-CMS-06: SLA countdown & Pause/Resume engine, TC-CMS-08: Beyond Target
│   ├── test_ticket_call_log.py      # TC-CMS-07: Assignment History & TC-CMS-09: Telephony record auditing
│   └── test_master_support_flow.py  # Master E2E lifecycle test across dashboard & all 5 tabs
│
├── screenshots/                     # Diagnostic & failure screenshots
├── reports/                         # Self-contained HTML execution reports
├── pytest.ini                       # Pytest test configuration and custom markers
├── requirements.txt                 # Project dependencies
├── run_tests.bat                    # One-click Windows runner batch script
└── run_tests.ps1                    # One-click PowerShell runner script
```

---

## 🧪 Test Case Coverage Matrix (10 Automated Tests)

| Test ID | Test Scenario | Module / File | Priority |
|---|---|---|:---:|
| **TC-CMS-01** | Verify navigation to Support Requests page via left menu hierarchy (`#SuperParent_343` -> `#Parent_384`) | `test_support_navigation.py` | **P0 (Blocker)** |
| **TC-CMS-02** | Verify top metric card counters (Open, Beyond Target, All) and table filtering | `test_support_dashboard.py` | **P1 (Critical)** |
| **TC-CMS-03** | Verify clicking `Edit \| View` loads the 5-Tab detail view | `test_ticket_details.py` | **P0 (Blocker)** |
| **TC-CMS-04** | Verify customer demographics card and green `[Click To Call]` telephony button | `test_ticket_details.py` | **P1 (Critical)** |
| **TC-CMS-05** | Verify Document Upload controls and file grid in Tab 2 (Attachments) | `test_ticket_attachments.py` | **P1 (Critical)** |
| **TC-CMS-06** | Verify SLA Countdown timer, Telemetry data, and Pause Ticket controls in Tab 3 (Tracker) | `test_ticket_tracker_sla.py` | **P0 (Blocker)** |
| **TC-CMS-07** | Verify Assignment History departmental transfer logging in Tab 4 | `test_ticket_call_log.py` | **P2 (Normal)** |
| **TC-CMS-09** | Verify Call Log telephony call records table auditing in Tab 5 | `test_ticket_call_log.py` | **P2 (Normal)** |
| **TC-CMS-10** | Verify Background Export functionality triggers asynchronous job | `test_support_dashboard.py` | **P2 (Normal)** |
| **MASTER-01** | Master End-to-End Support Ticket Lifecycle Flow (Navigation -> Filter -> 5 Tabs -> Return) | `test_master_support_flow.py` | **P0 (Master)** |

---

## 🚀 How to Run the Tests

### 1. One-Click Batch Runner (Windows):
Double-click:
```cmd
D:\Support_Ticket\run_tests.bat
```

### 2. PowerShell Runner:
Run all tests in visible browser mode:
```powershell
powershell -ExecutionPolicy Bypass -File .\run_tests.ps1
```

Run in headless mode:
```powershell
powershell -ExecutionPolicy Bypass -File .\run_tests.ps1 -Headless
```

Run only Critical P0 scenarios:
```powershell
powershell -ExecutionPolicy Bypass -File .\run_tests.ps1 -Marker p0
```

Run Master End-to-End flow:
```powershell
powershell -ExecutionPolicy Bypass -File .\run_tests.ps1 -Marker master
```

### 3. Direct Pytest CLI:
```bash
# Run all tests
pytest -v --visible

# Run specific suite
pytest -v --visible tests/test_support_navigation.py

# Run with HTML report
pytest -v --html=reports/support_ticket_report.html --self-contained-html
```

---

## 📊 Reports and Evidence
- **Interactive HTML Report:** Generated automatically at `reports/support_ticket_report.html` after every execution.
- **Screenshots:** Captured at every step and automatically on failure at `screenshots/`.
