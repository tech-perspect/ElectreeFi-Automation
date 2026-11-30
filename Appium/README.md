# ElectreeFi Appium Mobile Automation Framework

Complete automation suite for Android and iOS using **Appium 3.x**, **UiAutomator2**, **XCUITest**, **Python**, and **Pytest**.

---

## 📁 Project Structure

```text
D:\ElectreeFi\appium\
├── apps/                    # Place your .apk (Android) or .ipa / .app (iOS) files here
├── config/                  # Capabilities and configuration settings
│   ├── config.py            # Global variables and environment loader
│   └── caps.py              # Android & iOS Desired Capabilities (UiAutomator2 / XCUITest)
├── pages/                   # Page Object Model (POM) classes
│   ├── base_page.py         # Common actions (click, enter_text, waits, screenshots)
│   ├── android/             # Android page objects
│   └── ios/                 # iOS page objects
├── tests/                   # Pytest test cases
│   ├── conftest.py          # Fixtures for driver initialization and teardown
│   ├── android/             # Android test suites
│   │   └── test_android_launch.py # Smoke test verification
│   └── ios/                 # iOS test suites
├── utils/                   # Utilities & drivers
│   └── driver_factory.py    # Remote Appium driver initializer
├── reports/                 # Test results
│   ├── report.html          # HTML execution report
│   └── screenshots/         # Automated screenshot captures on test steps/failure
├── venv/                    # Dedicated Python virtual environment
├── .env                     # Local configuration (Device names, UDID, APK path)
├── start_appium.bat         # 1-click launcher for Appium Server
├── run_android_tests.bat    # 1-click test runner (Batch)
├── run_android_tests.ps1    # PowerShell test runner
└── requirements.txt         # Python dependencies
```

---

## ⚙️ Environment Setup Summary

- **Node.js**: `v24.20.0`
- **Java JDK**: `21.0.11` (`C:\Program Files\Java\jdk-21.0.11`)
- **Android SDK**: `D:\Android\Sdk` (configured with `platform-tools`, `cmdline-tools`, `build-tools 34.0.0`, `emulator`)
- **Appium Server**: `v3.8.0`
- **Installed Drivers**:
  - `uiautomator2` (Android) - **Verified with 100% Doctor pass**
  - `xcuitest` (iOS)

---

## 🚀 Quick Start Guide

### Step 1: Connect your Android Device or Start an Emulator

#### Option A: Real Android Device (Recommended)
1. Enable **Developer Options** on your Android phone (Tap *Build Number* 7 times in Settings > About Phone).
2. Enable **USB Debugging** in Developer Options.
3. Connect your phone via USB cable and allow USB debugging when prompted on screen.
4. Verify by running in PowerShell:
   ```powershell
   adb devices
   ```
   You should see your device listed (e.g. `abcdef1234 device`).

#### Option B: Android Emulator
Launch an emulator from Android Studio or command line.

---

### Step 2: Start the Appium Server

Double-click `start_appium.bat` or run:
```cmd
D:\ElectreeFi\appium\start_appium.bat
```
The server will start listening at: `http://127.0.0.1:4723`. Leave this window open while tests run.

---

### Step 3: Run the Android Tests

Double-click `run_android_tests.bat` or run in terminal:
```cmd
D:\ElectreeFi\appium\run_android_tests.bat
```
Or with PowerShell:
```powershell
.\run_android_tests.ps1
```

Once execution finishes, open the generated HTML test report:
```text
D:\ElectreeFi\appium\reports\report.html
```

---

## 📱 Automating Your ElectreeFi APK

1. Copy your application APK into `D:\ElectreeFi\appium\apps\` (e.g., `electreefi.apk`).
2. Open `.env` and set:
   ```properties
   ANDROID_APP=D:\ElectreeFi\appium\apps\electreefi.apk
   ```
   *(Or specify `ANDROID_APP_PACKAGE` and `ANDROID_APP_ACTIVITY` if already installed on the phone).*
3. Create new Page Objects in `pages/android/` and test cases in `tests/android/`.

---

## 🍏 Notes on iOS Automation

- The Appium **XCUITest** driver is already installed.
- iOS automation requires an Apple macOS machine running Xcode to build and run the WebDriverAgent on real iOS devices or Simulators.
- When running from Windows, you can connect your framework to remote macOS execution nodes or cloud testing grids (SauceLabs, BrowserStack, LambdaTest) simply by updating `APPIUM_SERVER_URL` in `.env`.
