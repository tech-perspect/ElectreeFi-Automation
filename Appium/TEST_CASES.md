# 📋 Test Case Specification: Incharz / ElectreeFi Mobile Application

- **App Package**: `com.incharz.servotech`
- **Platform**: Android & iOS
- **Automation Engine**: Appium 3.x + UiAutomator2 / XCUITest + Pytest

---

## 1. 🟢 Basic Sanity Test Suite

| Test Case ID | Test Case Title | Pre-conditions | Test Steps | Expected Result | Priority | Automated? |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **TC_SANITY_001** | App Launch & Splash Screen Transition | App installed on device | 1. Launch app via Appium<br>2. Observe splash screen | Splash screen displays cleanly and transitions to main/home screen without crashing. | P0 | ✅ Yes |
| **TC_SANITY_002** | Bottom Navigation Bar Visibility | App launched and logged in | 1. Inspect bottom navigation bar | All 4 tabs (**Home**, **History**, **Scan QR**, **More**) are visible, properly labeled, and clickable. | P0 | ✅ Yes |
| **TC_SANITY_003** | Logged-in User Profile Verification | User logged in | 1. Open More screen<br>2. Verify user name & mobile | User name (e.g. `AMIT SHEORAN`) and registered 10-digit mobile number are displayed correctly. | P0 | ✅ Yes |
| **TC_SANITY_004** | App Version Display Verification | App on More screen | 1. Scroll to bottom of More screen | App version text is present and matches the current build (e.g. `App version 1.5.3`). | P1 | ✅ Yes |
| **TC_SANITY_005** | App Background & Resume Behavior | App in foreground | 1. Send app to background for 5s<br>2. Bring app back to foreground | App restores smoothly without restart or session termination. | P1 | ⏳ Manual / Scriptable |

---

## 2. 🧭 Screen Navigation Suite (Click Every Screen)

| Test Case ID | Test Case Title | Pre-conditions | Test Steps | Expected Result | Priority | Automated? |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **TC_NAV_001** | Navigate to Home Screen | App active on any screen | 1. Tap **Home** bottom tab | Home screen opens displaying charging station map/list, search bar, and filter options. | P0 | ✅ Yes |
| **TC_NAV_002** | Navigate to History Screen | App active | 1. Tap **History** bottom tab | History / Transactions screen opens displaying past charging sessions and wallet transactions. | P0 | ✅ Yes |
| **TC_NAV_003** | Navigate to Scan QR Screen | App active | 1. Tap **Scan QR** bottom tab<br>2. Verify scanner viewfinder | Camera / QR code scanner view opens with flashlight toggle and manual ID input option. | P0 | ✅ Yes |
| **TC_NAV_004** | Navigate to More / Settings Screen | App active | 1. Tap **More** bottom tab | Profile and settings screen opens with user header and menu options. | P0 | ✅ Yes |

---

## 3. 🔘 Button Click & Menu Actions Suite (Click Every Button)

| Test Case ID | Test Case Title | Pre-conditions | Test Steps | Expected Result | Priority | Automated? |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **TC_BTN_001** | Click Wallet Button | On More screen | 1. Tap **Wallet** button<br>2. Verify screen | Wallet screen loads showing balance, recharge option, and transaction history. | P1 | ✅ Yes |
| **TC_BTN_002** | Click Manage Vehicles Button | On More screen | 1. Tap **Manage vehicles** button | Vehicle management screen opens displaying registered EV vehicles and "Add Vehicle" button. | P1 | ✅ Yes |
| **TC_BTN_003** | Click Change PIN Button | On More screen | 1. Tap **Change PIN** button | PIN update screen opens requesting old PIN and new PIN entries. | P1 | ✅ Yes |
| **TC_BTN_004** | Click Legal Documents Button | On More screen | 1. Tap **Legal Documents** button | Legal Documents screen loads displaying Terms of Service and Privacy Policy links. | P2 | ✅ Yes |
| **TC_BTN_005** | Click Contact Us Button | On More screen | 1. Tap **Contact Us** button | Support page opens showing customer care phone number, email address, and ticket options. | P2 | ✅ Yes |
| **TC_BTN_006** | Click FAQ's Button | On More screen | 1. Tap **FAQ's** button | FAQ page opens with expandable accordion questions regarding charging and billing. | P2 | ✅ Yes |
| **TC_BTN_007** | Click Edit Profile Button | On More screen | 1. Tap Edit Profile icon next to user details | Edit profile form opens showing editable fields (Name, Email, Address). | P1 | ✅ Yes |
| **TC_BTN_008** | Verify Logout Button & Dialog | On More screen | 1. Verify Logout button presence<br>2. Tap Logout | Confirmation dialog appears asking: *"Are you sure you want to log out?"* with Cancel/Confirm options. | P1 | ✅ Yes |

---

## 4. ⚡ Charging Station & Map Suite

| Test Case ID | Test Case Title | Pre-conditions | Test Steps | Expected Result | Priority | Automated? |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **TC_CHG_001** | Search Charging Station by Name/City | On Home screen | 1. Tap Search bar<br>2. Type station name (e.g. "Delhi")<br>3. Submit search | Auto-suggest dropdown appears and map centers on relevant charging stations. | P1 | Planned |
| **TC_CHG_002** | Filter Stations (AC / DC / Available) | On Home screen | 1. Tap Filter chip (e.g. DC Fast)<br>2. Apply filter | Map and list view update to only display DC fast charging stations. | P1 | Planned |
| **TC_CHG_003** | View Charger Details Card | On Home screen | 1. Tap any station pin on map | Station bottom sheet opens showing tariff (₹/kWh), connector types, distance, and "Navigate" button. | P0 | Planned |
| **TC_CHG_004** | Manual Charger ID Entry in QR Screen | On Scan QR screen | 1. Tap "Enter Charger ID manually"<br>2. Type valid charger ID<br>3. Tap Proceed | Station and gun selection screen opens. | P0 | Planned |

---

## 5. 🔐 Authentication & Session Suite

| Test Case ID | Test Case Title | Pre-conditions | Test Steps | Expected Result | Priority | Automated? |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **TC_AUTH_001** | Login with Registered Mobile Number | Logged out state | 1. Enter 10-digit mobile number<br>2. Tap "Get OTP" / "Continue" | OTP verification screen opens with countdown timer. | P0 | Planned |
| **TC_AUTH_002** | Invalid Mobile Number Validation | Logged out state | 1. Enter less than 10 digits<br>2. Tap Continue | Validation error: "Please enter a valid 10-digit mobile number" appears. | P1 | Planned |
| **TC_AUTH_003** | MPIN Login Verification | On PIN entry screen | 1. Enter correct 4-digit PIN | User authenticated and redirected to Home dashboard. | P0 | Planned |
| **TC_AUTH_004** | Invalid MPIN Error Message | On PIN entry screen | 1. Enter incorrect 4-digit PIN | Error message: "Incorrect PIN. Please try again" displayed. | P1 | Planned |
