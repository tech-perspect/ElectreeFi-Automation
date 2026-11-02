# ElectreeFi & Charge_IN – Mobile Test Automation

**Location:** `D:\ElectreeFi\appium`  ·  **App Runner UI:** http://127.0.0.1:5050  ·  **Last updated:** 16 Oct 2026

This document describes the Appium-based automation built for the **ElectreeFi** (own product) and **Charge_IN by Mahindra** (client) mobile apps: what is covered, how it runs, what evidence each run produces, the latest results, and what is still open.

---

## 1. Status at a glance

| Area | Status |
|---|---|
| Test cases catalogued from `Documents\ElectreeFi_TestCases.xlsx` | **303** workbook cases + 1 runner case (app stability) = **304** |
| Cases with automation code (Android) | **304 / 304** – every case has a handler; Phase 4 runs through a step engine |
| Cases executed on a real device so far | **21** – the Basic Sanity suite on **Charge_IN · Android** (OnePlus 11R 5G, Android 16) |
| Latest complete sanity result (Charge_IN · Android, 15 Oct) | **17 passed · 2 failed · 3 blocked · 0 crashes** (see §7) |
| iOS | Framework built (go-ios + WebDriverAgent) and 1 case (CI-01 sign-up) written; **not yet executed** – waiting for a signed WebDriverAgent (see §10) |
| Phases 2-4 (CMS, payments, charging) | Built; **not yet executed** – need test accounts, stations, chargers, rates, QR images and the OCPP simulator |

> Honest scope note: "automated" here means the test logic exists and runs end-to-end through the App Runner. Only the 21 sanity cases have been executed and calibrated against the real Charge_IN Android app so far. The remaining cases will need a first calibration run (screen locators for screens not yet seen on a device).

---

## 2. Apps and environments

| Product | Platform | Package / Bundle | Version | CMS |
|---|---|---|---|---|
| **ElectreeFi** (own product) | Android | `com.electreefi.techperspect` | 8.9.4 (Build 124) | `https://web-chargein.m-devsecops.com` |
| ElectreeFi | iOS | *not provided yet* | – | same as above |
| **Charge_IN** (Mahindra, client) | Android | `com.mahendra.chargin` | 1.1.4 (Build 32) | `https://ev.electreefi.com` |
| Charge_IN | iOS | `com.chargein.techperspect` (`apps\Charge_IN.ipa`) | 1.0.7 | same as above |

All four are selectable in the App Runner (**Client** dropdown) and editable on the **⚙️ Config** page. CMS credentials are stored in `.env`, never in code.

**Devices used:** OnePlus 11R 5G (`a84e385b`, Android 16) · iPhone 15 Pro (`00008130-00162CC82230001C`, iOS 26.4).

---

## 3. Architecture

```
Browser ──► App Runner (Flask, runner_app.py, port 5050)
              │  Config page /config      Test Data page /test-data
              │  Suite: Basic Sanity (21) | Full Regression (304)
              ▼
      ┌───────────────── Android ─────────────────┐   ┌──────────── iOS ────────────┐
      │ android_suite_runner.py                    │   │ chargein_runner.py           │
      │  Phase 1-3: hand-written handlers          │   │  go-ios (USB, tunnel, install│
      │  Phase 4  : ef_step_engine.py (workbook    │   │  launch, screenshots)        │
      │             steps -> app / sim / verify)   │   │  WebDriverAgent client       │
      │  Appium 3 + UiAutomator2 ─► OnePlus phone  │   │  (wda_client.py) ─► iPhone   │
      └────────────────────────────────────────────┘   └──────────────────────────────┘
              │ evidence per test
              ▼
   screenshots · page source · logcat · API calls · crash/ANR log ─► HTML report (/reports, /report/<ID>)
```

- **Test catalog** is generated from the Excel workbook (`scripts\generate_catalog.py` → `utils\electreefi_catalog.py`). Test names, steps and expected results come straight from the workbook.
- **One code base for both apps:** ElectreeFi and Charge_IN Android share the same TechPerspect code base and screen IDs; differences (e.g. Charge_IN has a single PIN field and no Name field on sign-up) are handled in the helpers.
- **No simulated results.** The old dashboard behaviour that auto-passed tests without touching the device was removed. A test is PASSED only when its assertions held on the real device.

---

## 4. Test coverage

### 4.1 By phase

| Phase | What it needs | Cases | How it runs |
|---|---|---|---|
| **1 – App only** | Phone + test data | **84** | Hand-written handlers (`utils\ef_phase1_tests.py`) |
| **2 – CMS (web)** | CMS login | **2** | Selenium/Chrome deletes the sign-up user in CMS, then confirms the app no longer accepts that number (`utils\cms_web.py`) |
| **3 – Payments** | Razorpay test mode / PhonePe | **7** | Wallet recharge via Razorpay Netbanking (Bank of Baroda → Success) with balance check; PhonePe via tester prompt; subscriptions |
| **4 – Charging** | OCPP/OCPI simulator, stations, QR images | **211** | Step engine executes every workbook step; simulator steps are shown to the tester as a "Tester action" panel (Done / Failed) |
| **Total** | | **304** | |

### 4.2 Phase 1 modules

Sign Up (31) · Change PIN (14) · Login (9) · Edit Profile (6) · Manage Vehicles (6) · Station page (5) · Forgot PIN (4) · Route Planner (3) · Complaint (3) · Corporate Login (2) · App Stability (1)

### 4.3 Phase 4 sheets (211 cases)

Station / Map / Search based charging (OCPP, OCPI, third-party, captive), Scan-QR charging (end user, corporate, new user, third-party, captive, post-payment, subscription), Plug & Charge, RFID, Scheduled Booking, Invoice checks (units × rate + 18 % GST), third-party payment gateway.

Step-engine coverage: **211 / 211** cases fully mapped (2,128 steps: 1,213 app, 243 verify, 33 calculation, 639 simulator). `TCAMW04` (refund) is intentionally **BLOCKED** – its workbook steps are too coarse to automate reliably.

### 4.4 Basic Sanity suite (21 cases, P0)

| ID | Test |
|---|---|
| TCAPP001 | App launch stability – 3 cold starts, no crash / ANR |
| TCSU009, TCSU014, TCSU023 | Sign-up validations (blank mobile, blank name, T&C not accepted) |
| TCSU025, TCSU026, TCSU027, TCSU029, TCSU033 | Registration page UI (placeholders, button, title, back) |
| TCLP001, TCLP002, TCLP004, TCLP005, TCLP009 | Login (valid, blank mobile, unregistered, wrong PIN, blank PIN) |
| TCEP002 | Edit Profile pre-filled data |
| TCCP002, TCCP004, TCCP005, TCCP008 | Change PIN screen and validations |
| TCMV002 | Manage Vehicles – manufacturer list |
| CPM-TCMBC03 | Notifications page |

---

## 5. Evidence produced by every test

| Evidence | Where | Notes |
|---|---|---|
| Before / after screenshots | `reports\screenshots\<ID>_before.png`, `_after.png` | Shown in the HTML report |
| Failure screen + page source | `reports\android_runs\<ID>\<timestamp>\NN_FAILED.png / .xml` | Lets locators be fixed quickly |
| **API calls (Android)** | `reports\api_capture\<ID>.json` | Parsed from the app's OkHttp logs in logcat: method, URL, status, latency, request/response headers and bodies, ready-to-paste Postman cURL |
| Raw device log | `reports\telemetry\...\android_logcat.txt` | Logcat slice for that test only |
| **API calls (iOS)** | `reports\chargein_runs\CI-01\...\api_capture.jsonl` | Captured with mitmproxy (phone Wi-Fi proxy → PC) |
| **Crash / ANR detection** | `reports\android_runs\<ID>\...\crash.txt` | After **every** test the logcat slice is scanned for `FATAL EXCEPTION`, `ANR in <package>` and native crashes, and "keeps stopping" dialogs are closed. Any hit fails the test as **APP CRASH** and the app is restarted |
| HTML report | `/reports` (latest run), `/report/<ID>` (single test) | Click **Passed / Failed / Blocked** cards to filter; "Copy Postman cURL" / "Export Postman Collection" per API call |
| Run console | App Runner terminal panel | Step-by-step log of every action, message and API count |

Test results are **PASSED**, **FAILED** (assertion failed or app crashed) or **BLOCKED** (missing test data / not applicable – not a product defect). Pass rate = passed ÷ (passed + failed).

---

## 6. App Runner UI

| Control | Purpose |
|---|---|
| **Client** | ElectreeFi · Android / iOS, Charge_IN · Android / iOS |
| **Suite** | 🎯 Basic Sanity (21) – default · Full Regression (304) |
| **⚙️ Config** | Per product: CMS URL / login / password; Android package, launch activity, APK, version; iOS bundle, IPA, version, sign-up data. Shared device settings (Android serial, iPhone UDID, WebDriverAgent bundle, Appium URL) |
| **🧪 Test Data** | Per app (ElectreeFi `EF_*`, Charge_IN `CIA_*`): accounts per user type, sign-up numbers, stations, charger IDs, rates, recharge amount, promo code, QR image uploads. Validated before saving |
| KPI cards | Click Total / Passed / Failed / Blocked to filter the list |
| Filter pills | All, Basic Sanity, Phase 1-4, each module |
| **⏳ Waiting for OTP** panel | Appears when a test needs an OTP – type it on the phone or in the panel |
| **🙋 Tester action** panel | Appears for simulator / PhonePe steps – lists the exact workbook steps and charger ID; click Done or Failed |
| Results | Kept per app across runner restarts; **Clear / Reset** wipes them |

---

## 7. Latest results – Charge_IN · Android, Basic Sanity (15 Oct 2026)

Device: OnePlus 11R 5G (`a84e385b`, Android 16) · App: `com.mahendra.chargin` 1.1.4 · Account: 8824444866.
Result combines the full 21-case run at 17:44-17:52 with the re-run of TCMV002 and TCLP009 after fixing those two tests.

| Result | Count | Cases |
|---|---|---|
| ✅ Passed | **17** | TCAPP001 (3 cold starts, Home in 6-8 s, no crash), TCSU009, TCSU023, TCSU026, TCSU027, TCSU029, TCSU033, TCLP001, TCLP009*, TCEP002, TCCP002, TCCP004, TCCP005, TCCP008, TCMV002 (8 manufacturers listed), CPM-TCMBC03 |
| ❌ Failed | **2** | **TCLP002** – app shows *"Please enter mobile number"*, workbook expects *"Please enter valid mobile number"*. **TCLP005** – wrong PIN shows *"Incorrect loginId/Password."*, workbook expects *"Incorrect PIN"* |
| ⛔ Blocked | **3** | TCSU014, TCSU025 – not applicable (Charge_IN registration has no Name field); TCLP004 – unregistered mobile number not yet entered on Test Data |
| 💥 Crashes / ANRs | **0** | |

\* TCLP009 passes with a recorded difference: Charge_IN disables the Verify button for a blank PIN instead of showing *"Please enter your 4 digit PIN"*.

> A later sanity run on 15 Oct was **aborted after 4 tests** on request; its partial results (several "More screen not found" failures) are not representative. Run the suite again or use **Clear / Reset** before sharing the dashboard.

---

## 8. How to run

1. **Start the runner:** `D:\ElectreeFi\appium\start_runner_ui.bat` (or `venv\Scripts\python.exe runner_app.py`), open http://127.0.0.1:5050.
2. **Appium** is started automatically on the first Android run (first start ~40 s). It can also be started with `start_appium.bat`.
3. **Android phone:** USB debugging ON, "Always allow from this computer", `adb devices` must list it.
4. **iPhone:** connected by USB, trusted, Developer Mode ON; the runner starts the go-ios tunnel and WebDriverAgent itself.
5. Pick **Client** and **Suite**, fill **Config** / **Test Data** once, select tests and click **Run Selected** or **Run Entire … Suite**.
6. Open **📊 Latest Report** when the run finishes.

Rebuilding the catalog after the workbook changes:

```
venv\Scripts\python.exe scripts\generate_catalog.py "%USERPROFILE%\Documents\ElectreeFi_TestCases.xlsx"
```

---

## 9. Key fixes made during calibration

| Problem found | Fix |
|---|---|
| 22 of the original 26 tests auto-passed without checking the device; TC-06/06B always failed with hard-coded text; report "telemetry" was static sample data | Replaced with real assertions, live API capture and real results |
| Text matching on Android failed (UiSelector needs a full-string match; backslashes were double-escaped) | Selector helper rewritten and verified on the device |
| Toasts disappeared before their text could be read | Toast text now read from one page-source snapshot |
| Charge_IN uses a single PIN field and has no Name field on sign-up | Helpers detect both layouts; name cases marked not applicable |
| TCMV002 falsely passed by reading vehicle-type buttons as manufacturers | Now opens the real manufacturer dropdown (8 makes listed) |

---

## 10. iOS status

- **Done:** go-ios installed (`tools\go-ios\ios.exe`), iPhone paired, Developer Mode on, `Charge_IN.ipa` installed and launched from the PC, screenshots working, sign-up test CI-01 (fresh sign-up → PIN → "Not Now" → manual OTP, with mitmproxy API capture) written.
- **Blocker:** WebDriverAgent must be signed. Free Apple ID signing via Sideloadly failed (Apple server HTTP 503 from the office network). A request was prepared for the TechPerspect iOS team to sign WebDriverAgent with team H63BRKA323. Once the signed `.ipa` is received, it is installed with go-ios and its bundle ID set on the Config page.
- **ElectreeFi iOS:** no build provided yet (the `Electreefi.ipa` in Downloads is the Charge_IN build).

---

## 11. Open items / next steps

1. Re-run the Basic Sanity suite on Charge_IN · Android for a clean, shareable report.
2. Decide whether the 2 message-text differences (TCLP002, TCLP005) are bugs to log.
3. Fill Test Data for Charge_IN and ElectreeFi: unregistered number, sign-up numbers, no-PIN user, corporate / captive / subscription / post-payment accounts, stations, charger IDs, rates, QR images.
4. Run Phase 1 fully, then Phases 2-4 (Phase 4 needs the OCPP simulator; an API to the simulator would remove the manual Tester-action steps).
5. iOS: receive the signed WebDriverAgent, run CI-01, then extend iOS coverage.
6. Run the same sanity suite on ElectreeFi · Android.
7. Team access: allow port 5050 in Windows Firewall and add a login before sharing `http://192.168.1.181:5050` (the runner currently has no authentication).

---

## 12. File map

| Path | Purpose |
|---|---|
| `runner_app.py` | App Runner web server and dashboard |
| `config\clients.py`, `utils\app_config.py`, `utils\config_page.py` | Four apps, Config page |
| `utils\test_data_schema.py`, `utils\test_data_store.py`, `utils\test_data_page.py` | Test Data page, per-app data in `.env` |
| `scripts\generate_catalog.py` → `utils\electreefi_catalog.py` | Workbook → test catalog (phases, sanity flag) |
| `utils\android_suite_runner.py` | Android execution, evidence collection, crash check |
| `utils\ef_android.py` | Android app helper (login, PIN, menus, toasts, permissions) |
| `utils\ef_phase1_tests.py`, `utils\ef_phase23_tests.py` | Phase 1-3 test implementations |
| `utils\ef_step_engine.py` | Phase 4 step engine |
| `utils\crash_check.py` | Crash / ANR detection |
| `utils\cms_web.py` | CMS automation (Phase 2) |
| `utils\manual_action.py` | Tester-action prompts (simulator, PhonePe) |
| `utils\api_logger.py` | Logcat OkHttp API parser |
| `utils\ios_device.py`, `utils\wda_client.py`, `utils\chargein_runner.py`, `utils\api_capture.py` | iOS: go-ios, WebDriverAgent, sign-up test, mitmproxy capture |
| `report_generator.py` | HTML reports |
| `reports\` | Screenshots, run artifacts, API captures, telemetry, reports |
| `.env` | All configuration and test data (contains credentials – do not share) |
