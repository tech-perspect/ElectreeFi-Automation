"""Charge_IN by Mahindra (iOS) test catalog for the App Runner."""
from typing import Any, Dict, List

from config.clients import CLIENTS

_C = CLIENTS["chargein"]

CHARGEIN_TESTS: List[Dict[str, Any]] = [
    {
        "id": "CI-01",
        "key": "test_chargein_fresh_signup",
        "name": "Verify Fresh Sign-Up with Mobile Number, PIN Setup and OTP Verification",
        "module": "Onboarding & Sign-Up",
        "priority": "P0",
        "associated_api": "api-chargein.m-devsecops.com (all calls captured live)",
        "description": (
            "Fresh install of Charge_IN, enter mobile number, set a 4-digit PIN, dismiss the "
            "follow-up popup with 'Not Now', then complete OTP verification (OTP entered manually "
            "by the tester on the phone or in the runner OTP box). Every API call made by the app "
            "during the flow is captured through the mitmproxy capture proxy."
        ),
        "prerequisites": [
            "iPhone connected by USB, trusted, Developer Mode ON (go-ios sees it).",
            "WebDriverAgent signed with Sideloadly and installed on the iPhone.",
            "iPhone Wi-Fi HTTP proxy set to this PC on the capture port, and mitmproxy CA trusted.",
            f"Mobile number {_C['signup_mobile']} not yet registered (fresh sign-up).",
            "Tester available to enter the OTP when the runner asks for it.",
        ],
        "expected_result": (
            "Mobile number accepted, PIN set and confirmed, 'Not Now' popup dismissed, OTP accepted, "
            "user leaves the OTP screen, and no captured API call returns an HTTP 4xx/5xx."
        ),
        "actual_result": "Standing by for execution on iPhone 15 Pro.",
        "status": "READY",
        "duration": "--",
        "phase": 1,
    },
]

# iOS Basic Sanity (read-only: nothing is booked, paid, saved or changed). Implemented in utils/ios_sanity_tests.py
_SANITY = [
    ("IOS-01", "App launch stability - 3 cold starts, no crash", "App Stability",
     ["Force-stop the app", "Cold-start it", "Wait for Login or Home (max 25 s)", "Repeat 3 times", "Check iPhone crash logs"],
     "App reaches Login/Home on every cold start and no crash report is created."),
    ("IOS-02", "Login with registered mobile number and PIN", "Login",
     ["Log out if logged in", "Enter the registered mobile number and tap Login", "Enter the PIN and tap Verify"],
     "PIN screen opens after Login; correct PIN opens the Home map."),
    ("IOS-03", "More tab shows profile and menu items", "More",
     ["Open the More tab", "Check Change PIN, Manage vehicles, Logout and the registered mobile number"],
     "More screen shows the user's details and the menu items."),
    ("IOS-04", "PIN - Change PIN screen and blank-submit validation", "PIN",
     ["More -> Change PIN", "Check Current / New / Re-enter PIN fields", "Tap Submit with all fields blank"],
     "Change PIN screen shows 3 PIN fields; blank submit shows a validation message. PIN is not changed."),
    ("IOS-05", "Add new vehicle - form and manufacturer list (not submitted)", "Vehicles",
     ["More -> Manage vehicles", "Tap Add vehicle", "Check Vehicle Number, Manufacturer, Submit", "Open the manufacturer list", "Go back without submitting"],
     "Add Vehicle form opens and the manufacturer list shows manufacturers. No vehicle is created."),
    ("IOS-06", "Logout confirmation - Cancel keeps the user logged in", "More",
     ["More -> Logout", "Tap Cancel on the confirmation"],
     "Logout confirmation is shown; Cancel keeps the user logged in."),
    ("IOS-07", "History tab opens", "History", ["Tap the History tab"], "History screen opens (bookings list or empty state)."),
    ("IOS-08", "Scan QR tab opens", "Scan QR", ["Tap the Scan QR tab", "Allow camera access if asked"], "QR scanner screen opens without error."),
    ("IOS-09", "Wallet tab opens with balance", "Wallet", ["Tap the Wallet tab"], "Wallet screen opens and shows the wallet balance."),
    ("IOS-10", "Home map - search bar, Available, Nearby and tabs", "Home",
     ["Open the Home tab", "Check Search Location, Available, Nearby Stations and the five bottom tabs"],
     "All Home map controls are displayed."),
    ("IOS-11", "Filter screen - Radius, Connectors, Availability, Clear, Apply", "Filters",
     ["Tap the Filter icon on Home", "Check the Filter screen sections and buttons", "Go back"],
     "Filter screen opens with Radius, Connectors, Availability, Clear and Apply."),
    ("IOS-12", "Apply a filter on the Home page and clear it", "Filters",
     ["Open Filter", "Change an Availability switch", "Tap Apply", "Open Filter again and tap Clear"],
     "Filter applies and returns to the Home map without error; Clear resets the filters."),
    ("IOS-13", "Available stations filter", "Home", ["Tap Available on Home"], "Only available stations are shown."),
    ("IOS-14", "Nearby stations", "Home", ["Tap Nearby Stations on Home"], "Nearby stations are shown with their distance."),
    ("IOS-15", "Notifications page", "Home", ["Tap the Notifications icon on Home", "Go back"], "Notifications page opens."),
    ("IOS-16", "Charging Stations list", "Stations", ["Open the Charging Stations list from Home"], "Charging Stations list shows stations with distances."),
    ("IOS-17", "Station details from the list and Back", "Stations",
     ["Open the Charging Stations list", "Open the first station", "Check Connectors / Details", "Tap Back"],
     "Station details open with Connectors and Details; Back returns to the list."),
    ("IOS-18", "Type on the map search and search a station on Filter", "Search",
     ["Tap Search Location on Home and type 'Noida'", "Check suggestions", "Open Filter, type 'MP' in Search by Station", "Check suggestions"],
     "Both searches show suggestions."),
]
for _id, _name, _module, _steps, _exp in _SANITY:
    CHARGEIN_TESTS.append({
        "id": _id, "key": _id.lower(), "name": _name, "module": f"iOS Sanity · {_module}", "priority": "P0",
        "associated_api": "iOS app (WebDriverAgent)", "description": " -> ".join(_steps), "steps": _steps,
        "prerequisites": ["iPhone connected and trusted, Developer Mode ON", "Signed WebDriverAgent installed",
                          "iOS test user set on the Config page"],
        "expected_result": _exp, "actual_result": "Not executed yet.", "status": "READY", "duration": "--",
        "sanity": True, "phase": 1,
    })
