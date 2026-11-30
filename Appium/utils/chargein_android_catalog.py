"""Charge_IN Phase 3 (Android) test catalog for the App Runner.
Extracted directly from Charge_IN_Phase3_App_TestCases.xlsx
"""
from typing import Any, Dict, List

CHARGEIN_PHASE3_TESTS: List[Dict[str, Any]] = [
    {
        "id": "P3-001",
        "key": "p3_001",
        "name": "App launcher icon is the standard Charge_iN icon",
        "module": "Phase 3 - F1 Title & Icon",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (Launcher)",
        "description": "1. View the app icon on the launcher.",
        "steps": [
            "1. View the app icon on the launcher."
        ],
        "prerequisites": [
            "App installed on home screen."
        ],
        "expected_result": "Icon is the official Charge_iN icon (correct art, not a placeholder/old icon).",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "Launcher",
        "remarks": ""
    },
    {
        "id": "P3-002",
        "key": "p3_002",
        "name": "App name/title is consistently 'Charge_iN' across screens",
        "module": "Phase 3 - F1 Title & Icon",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (header_txt (all activities))",
        "description": "1. Open Login, Home, and each More sub-screen header.\n2. Read every title/brand text.",
        "steps": [
            "1. Open Login, Home, and each More sub-screen header.",
            "2. Read every title/brand text."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "All screens spell the brand the same way ('Charge_iN'); no mixed casing like 'Charge_IN' / 'CHARGEIN' / 'ChargeiN' across headers.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "header_txt (all activities)",
        "remarks": ""
    },
    {
        "id": "P3-003",
        "key": "p3_003",
        "name": "Splash / login branding shows Charge_iN",
        "module": "Phase 3 - F1 Title & Icon",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin (login_logo)",
        "description": "1. Observe splash and login logo.",
        "steps": [
            "1. Observe splash and login logo."
        ],
        "prerequisites": [
            "App just launched."
        ],
        "expected_result": "Branding/logo reads Charge_iN by Mahindra, consistent with the standard.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "login_logo",
        "remarks": ""
    },
    {
        "id": "P3-010",
        "key": "p3_010",
        "name": "Active-filter indicator appears when a filter is applied",
        "module": "Phase 3 - F2 Filter Indicator",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin (filter_icon, filter_layout)",
        "description": "1. Open Filter.\n2. Change Radius / pick a Connector / set Availability.\n3. Apply.\n4. Return to Home and look at the Filter icon.",
        "steps": [
            "1. Open Filter.",
            "2. Change Radius / pick a Connector / set Availability.",
            "3. Apply.",
            "4. Return to Home and look at the Filter icon."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "The Filter icon (or Home) shows a clear 'filters active' indication (badge/dot/highlight) per the approved design.",
        "actual_result": "Filter icon shows a green active-filter count badge (e.g. 2) and a clear-filter button appears on the map.",
        "status": "PASS",
        "duration": "12s",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "filter_icon, filter_layout",
        "remarks": ""
    },
    {
        "id": "P3-011",
        "key": "p3_011",
        "name": "No indicator at default / after Clear",
        "module": "Phase 3 - F2 Filter Indicator",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (filter_icon, reset_btn)",
        "description": "1. Ensure no filter set (or open Filter > Clear > Apply).\n2. Look at the Filter icon.",
        "steps": [
            "1. Ensure no filter set (or open Filter > Clear > Apply).",
            "2. Look at the Filter icon."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "No active-filter indicator is shown when filters are at default or cleared.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "filter_icon, reset_btn",
        "remarks": ""
    },
    {
        "id": "P3-012",
        "key": "p3_012",
        "name": "Indicator persists while the filter is active",
        "module": "Phase 3 - F2 Filter Indicator",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin (filter_icon)",
        "description": "1. Apply a filter.\n2. Navigate to another tab and back to Home.",
        "steps": [
            "1. Apply a filter.",
            "2. Navigate to another tab and back to Home."
        ],
        "prerequisites": [
            "A filter is applied."
        ],
        "expected_result": "The active-filter indicator still shows while the filter remains applied.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "filter_icon",
        "remarks": ""
    },
    {
        "id": "P3-020",
        "key": "p3_020",
        "name": "Applying 'Available' shows ONLY available pins (bug fix 3.i)",
        "module": "Phase 3 - F3 Filter Sync",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin (available_constl, Map Marker)",
        "description": "1. Tap the 'Available' quick toggle on Home.\n2. Inspect the map pins.",
        "steps": [
            "1. Tap the 'Available' quick toggle on Home.",
            "2. Inspect the map pins."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "Map shows only AVAILABLE station pins; NO unavailable pins remain. (Regression for the reported bug.)",
        "actual_result": "Available quick toggle ALONE works: tapping Available removes all Unavailable pins (evidence P3-020_1). The earlier failure was caused by a modal filter applied on top - see P3-021.",
        "status": "PASS",
        "duration": "12s",
        "phase": 3,
        "platform": "Both",
        "type": "Regression",
        "locators": "available_constl, Map Marker",
        "remarks": ""
    },
    {
        "id": "P3-021",
        "key": "p3_021",
        "name": "Quick filter and modal Filter stay in sync",
        "module": "Phase 3 - F3 Filter Sync",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin (available_constl, availability_header_txt, apply_btn)",
        "description": "1. Set 'Available' via the quick toggle.\n2. Open the Filter screen and check Availability.\n3. Change Availability in the modal, Apply.\n4. Check the quick toggle state.",
        "steps": [
            "1. Set 'Available' via the quick toggle.",
            "2. Open the Filter screen and check Availability.",
            "3. Change Availability in the modal, Apply.",
            "4. Check the quick toggle state."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "The state matches both ways — quick selection is reflected in the modal, and modal changes reflect on the quick toggle/map.",
        "actual_result": "BUG (filter sync / 3.i): quick 'Available' and the modal Availability are NOT in sync. Repro: 1) tap Available -> unavailable pins hidden; 2) open Filter -> modal 'Availability' shows 'Show All stations' ON (does not reflect the Available toggle); 3) tap Apply -> Unavailable stations REAPPEAR on the map while the 'Available' toggle still shows active (filter badge 1). Confirmed pin 'M&M testing' = Unavailable. Evidence: P3-021_2/3/4.",
        "status": "FAIL",
        "duration": "12s",
        "phase": 3,
        "platform": "Both",
        "type": "Functional",
        "locators": "available_constl, availability_header_txt, apply_btn",
        "remarks": ""
    },
    {
        "id": "P3-022",
        "key": "p3_022",
        "name": "iOS: tapping 'Nearby Stations' zooms the map in (bug fix 3.ii)",
        "module": "Phase 3 - F3 Filter Sync",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin (nearby_station_constll)",
        "description": "1. Tap 'Nearby Stations (20 Km)'.",
        "steps": [
            "1. Tap 'Nearby Stations (20 Km)'."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "Map zooms in to the nearby stations area (iOS parity with Android). (Regression for the iOS no-zoom bug.)",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "iOS",
        "type": "Regression",
        "locators": "nearby_station_constll",
        "remarks": ""
    },
    {
        "id": "P3-023",
        "key": "p3_023",
        "name": "'Nearby' label shows distance in brackets (fix 3.iii)",
        "module": "Phase 3 - F3 Filter Sync",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin (nearby_station_txt)",
        "description": "1. Read the Nearby toggle label on Home.",
        "steps": [
            "1. Read the Nearby toggle label on Home."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "Label shows the distance in brackets, e.g. 'Nearby Stations (20 Km)', consistently on Android and iOS.",
        "actual_result": "Home shows 'Nearby Stations (20 Km)' with the distance in brackets.",
        "status": "PASS",
        "duration": "12s",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "nearby_station_txt",
        "remarks": ""
    },
    {
        "id": "P3-024",
        "key": "p3_024",
        "name": "Modal Availability filter result matches quick toggle",
        "module": "Phase 3 - F3 Filter Sync",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (availability_header_txt, apply_btn, available_constl)",
        "description": "1. Open Filter > set Availability = Available > Apply.\n2. Compare map with the quick 'Available' toggle result.",
        "steps": [
            "1. Open Filter > set Availability = Available > Apply.",
            "2. Compare map with the quick 'Available' toggle result."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "Both produce the same filtered set of available pins.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "Functional",
        "locators": "availability_header_txt, apply_btn, available_constl",
        "remarks": ""
    },
    {
        "id": "P3-025",
        "key": "p3_025",
        "name": "Clear resets both modal and quick filter state",
        "module": "Phase 3 - F3 Filter Sync",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (reset_btn, apply_btn)",
        "description": "1. Open Filter > Clear > Apply.\n2. Check quick toggles and map.",
        "steps": [
            "1. Open Filter > Clear > Apply.",
            "2. Check quick toggles and map."
        ],
        "prerequisites": [
            "A filter is applied."
        ],
        "expected_result": "Filters reset everywhere; map shows the default (all) pins; quick toggles return to default.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "Functional",
        "locators": "reset_btn, apply_btn",
        "remarks": ""
    },
    {
        "id": "P3-030",
        "key": "p3_030",
        "name": "Back from station detail returns to map with pins intact",
        "module": "Phase 3 - F4 Back / Pin",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin (Map Marker, backBtn)",
        "description": "1. Tap a station pin/marker to open its detail.\n2. Press Back (hardware/toolbar).",
        "steps": [
            "1. Tap a station pin/marker to open its detail.",
            "2. Press Back (hardware/toolbar)."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "Returns to the Home map with all pins still shown correctly; no blank map, no missing pins, no crash. (Pin-issue fix.)",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "Regression",
        "locators": "Map Marker, backBtn",
        "remarks": ""
    },
    {
        "id": "P3-031",
        "key": "p3_031",
        "name": "Back respects the screen stack (no unexpected exit)",
        "module": "Phase 3 - F4 Back / Pin",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (backBtn)",
        "description": "1. Navigate Home > Filter > station detail.\n2. Press Back repeatedly.",
        "steps": [
            "1. Navigate Home > Filter > station detail.",
            "2. Press Back repeatedly."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "Back steps through screens in order and does not skip screens or exit the app unexpectedly.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "Negative",
        "locators": "backBtn",
        "remarks": ""
    },
    {
        "id": "P3-032",
        "key": "p3_032",
        "name": "Applied filter is retained after Back from a station",
        "module": "Phase 3 - F4 Back / Pin",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (backBtn, filter_icon)",
        "description": "1. Apply a filter.\n2. Open a station detail.\n3. Press Back.",
        "steps": [
            "1. Apply a filter.",
            "2. Open a station detail.",
            "3. Press Back."
        ],
        "prerequisites": [
            "A filter is applied and the map is filtered."
        ],
        "expected_result": "The map returns still filtered (filter and pins preserved), not reset to all pins.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "Functional",
        "locators": "backBtn, filter_icon",
        "remarks": ""
    },
    {
        "id": "P3-040",
        "key": "p3_040",
        "name": "Busy stations render in Amber on the map",
        "module": "Phase 3 - F5 Amber (Busy)",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (Map Marker)",
        "description": "1. Locate a station in 'Busy' state on the map.",
        "steps": [
            "1. Locate a station in 'Busy' state on the map."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "The busy station pin uses the approved Amber colour (distinct from Available/Unavailable). Confirm hex against the design spec.",
        "actual_result": "Busy state renders in Amber (confirmed in map legend).",
        "status": "PASS",
        "duration": "12s",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "Map Marker",
        "remarks": ""
    },
    {
        "id": "P3-041",
        "key": "p3_041",
        "name": "Map legend shows Amber = Busy",
        "module": "Phase 3 - F5 Amber (Busy)",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin (information_legends)",
        "description": "1. Open the map legend (information/legend button).",
        "steps": [
            "1. Open the map legend (information/legend button)."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "Legend lists the 'Busy' state with the Amber swatch matching the pins.",
        "actual_result": "Legend shows Available=green, Busy=amber, Unavailable=red. Evidence: evidence/P3-041_legend_amber_busy.png",
        "status": "PASS",
        "duration": "12s",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "information_legends",
        "remarks": ""
    },
    {
        "id": "P3-042",
        "key": "p3_042",
        "name": "Amber used consistently for Busy in list/details",
        "module": "Phase 3 - F5 Amber (Busy)",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin (chargingStationBottom)",
        "description": "1. Open a busy station's details / connector status.",
        "steps": [
            "1. Open a busy station's details / connector status."
        ],
        "prerequisites": [
            "Charge_IN release build installed; user logged in; on Home map."
        ],
        "expected_result": "The Busy state uses the same Amber consistently across map, list and details.",
        "actual_result": "Standing by for execution on OnePlus 11R 5G.",
        "status": "READY",
        "duration": "--",
        "phase": 3,
        "platform": "Both",
        "type": "UI",
        "locators": "chargingStationBottom",
        "remarks": ""
    }
]

MANAGE_VEHICLES_TESTS: List[Dict[str, Any]] = [
    {
        "id": "MV-001",
        "key": "mv_001",
        "name": "My Vehicles list displays all registered vehicles with specifications",
        "module": "Manage Vehicles",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/vehicle_number_val (UserVehicleListActivity)",
        "description": "1. Navigate to More > Manage vehicles.\n2. Observe the MY VEHICLE(S) list.\n3. Verify vehicle cards display Vehicle Number, Manufacturer, Model, Capacity, and Connector Types.",
        "steps": [
            "1. More > Manage vehicles.",
            "2. Observe MY VEHICLE(S) card list."
        ],
        "prerequisites": [
            "Charge_IN Android installed; logged in as 8824444866 / PIN 1234."
        ],
        "expected_result": "MY VEHICLE(S) tab displays registered vehicle cards with all core attributes and 3-dots action menu.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "UI",
        "locators": "vehicle_number_val, vehicle_manufacture_name_val, vehicle_capicity_val",
        "remarks": "Core pre-production sanity check (SAN-070)."
    },
    {
        "id": "MV-002",
        "key": "mv_002",
        "name": "Add Vehicle (+) form opens with category selectors & dropdowns",
        "module": "Manage Vehicles",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/add_vehicle_btn (Add Vehicle Dialog)",
        "description": "1. In Manage vehicles, tap '+' FAB.\n2. Verify 'Add Vehicle' dialog opens with 2W/3W/LMV/HMV tabs, Vehicle Number, Manufacturer & Model dropdowns, Submit button.",
        "steps": [
            "1. In Manage vehicles, tap '+' FAB.",
            "2. Verify dialog components."
        ],
        "prerequisites": [
            "User on Manage Vehicles screen."
        ],
        "expected_result": "'Add Vehicle' dialog opens with all vehicle type buttons and mandatory field inputs.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "UI",
        "locators": "add_vehicle_btn, addVehicleText, submitvehiclebtn",
        "remarks": "Core pre-production sanity check (SAN-071)."
    },
    {
        "id": "MV-003",
        "key": "mv_003",
        "name": "Add Vehicle - Empty vehicle number displays validation error",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/submitvehiclebtn (Validation)",
        "description": "1. Open Add Vehicle dialog.\n2. Leave Vehicle Number blank.\n3. Tap Submit.\n4. Verify error validation is triggered.",
        "steps": [
            "1. Open Add Vehicle dialog.",
            "2. Leave Vehicle Number blank.",
            "3. Tap Submit."
        ],
        "prerequisites": [
            "Add Vehicle dialog open."
        ],
        "expected_result": "Validation error displayed on Vehicle Number; submission blocked.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Negative",
        "locators": "addregistrationnumbertxt, submitvehiclebtn",
        "remarks": "Negative validation check (SAN-072)."
    },
    {
        "id": "MV-004",
        "key": "mv_004",
        "name": "Add Vehicle - Unselected Model displays selection validation toast",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/modelSpinner (Validation)",
        "description": "1. Open Add Vehicle.\n2. Enter registration number.\n3. Select Manufacturer but leave Model as 'Select Model'.\n4. Tap Submit.",
        "steps": [
            "1. Enter vehicle number.",
            "2. Select Manufacturer.",
            "3. Leave Model as 'Select Model'.",
            "4. Tap Submit."
        ],
        "prerequisites": [
            "Add Vehicle dialog open."
        ],
        "expected_result": "Toast 'Please select Model' appears; submission blocked.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Negative",
        "locators": "manufacturerSpinner, modelSpinner, submitvehiclebtn",
        "remarks": "Mandatory dropdown check."
    },
    {
        "id": "MV-005",
        "key": "mv_005",
        "name": "Assigned Vehicles tab displays empty state and hides Add FAB",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/assign_vehicle (UserVehicleListActivity)",
        "description": "1. On Manage Vehicles, tap 'ASSIGNED VEHICLE(S)' tab.\n2. Verify 'You do not have any assigned vehicle(s)' warning is shown.\n3. Verify Add Vehicle FAB is hidden.",
        "steps": [
            "1. Tap ASSIGNED VEHICLE(S) tab.",
            "2. Verify empty state message."
        ],
        "prerequisites": [
            "User on Manage Vehicles screen."
        ],
        "expected_result": "Shows 'You do not have any assigned vehicle(s)' and hides Add FAB.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "UI",
        "locators": "assign_vehicle, not_vehicle_warning",
        "remarks": "Assigned vehicles sanity check (SAN-074)."
    },
    {
        "id": "MV-006",
        "key": "mv_006",
        "name": "Mark Preferred Vehicle toggle opens confirmation dialog",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "POST /api/ParkingStation/BookParkingStation/InsertVehicleDetail",
        "description": "1. Tap 3-dots menu on a non-preferred vehicle card.\n2. Tap 'Mark Preferred'.\n3. Verify confirmation dialog appears: 'Are you sure you want to mark this vehicle as preferred?'.",
        "steps": [
            "1. Tap 3-dots on card.",
            "2. Tap 'Mark Preferred'.",
            "3. Observe confirmation dialog."
        ],
        "prerequisites": [
            "At least one registered vehicle card visible."
        ],
        "expected_result": "Confirmation dialog appears with Cancel and OK buttons.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "vehicle_menu_img, alertMessage, okay, cancel",
        "remarks": "Preferred vehicle workflow verification."
    },
    {
        "id": "MV-007",
        "key": "mv_007",
        "name": "Assign Vehicle validates empty, short, and self mobile numbers",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "Assign Vehicle Modal (Validation)",
        "description": "1. Tap 3-dots on vehicle card > Assign.\n2. Submit empty -> Verify 'Please enter mobile number'.\n3. Submit '12345' -> Verify 'Please enter valid mobile number'.\n4. Submit self number '8824444866' -> Verify 'You cannot assign yourself'.",
        "steps": [
            "1. Tap 3-dots > Assign.",
            "2. Test empty mobile.",
            "3. Test invalid length mobile.",
            "4. Test self mobile number."
        ],
        "prerequisites": [
            "Vehicle card visible in My Vehicles."
        ],
        "expected_result": "Assign dialog enforces all mobile validation rules properly.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Negative",
        "locators": "vehicle_menu_img, assign_btn",
        "remarks": "Vehicle allocation security validation."
    },
    {
        "id": "MV-008",
        "key": "mv_008",
        "name": "Delete Vehicle flow opens confirmation dialog with Cancel/OK",
        "module": "Manage Vehicles",
        "priority": "P0",
        "associated_api": "POST /api/UserInformation/User/DeleteVehicleDetail",
        "description": "1. Tap 3-dots on vehicle card.\n2. Tap 'Delete'.\n3. Verify confirmation dialog appears: 'Are you sure you want to delete this vehicle from your profile?'.\n4. Tap Cancel to dismiss safely.",
        "steps": [
            "1. Tap 3-dots > Delete.",
            "2. Verify confirmation dialog.",
            "3. Tap Cancel."
        ],
        "prerequisites": [
            "Vehicle card visible in My Vehicles."
        ],
        "expected_result": "Delete confirmation dialog appears; Cancel safely dismisses without removing vehicle.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "vehicle_menu_img, alertMessage, cancel",
        "remarks": "Profile deletion protection check."
    },
    {
        "id": "MV-009",
        "key": "mv_009",
        "name": "Regression BUG-013: Prevent duplicate vehicle registration across manufacturers",
        "module": "Manage Vehicles",
        "priority": "P0",
        "associated_api": "POST /api/ParkingStation/BookParkingStation/InsertVehicleDetail",
        "description": "1. Attempt to add an already registered vehicle number with a different manufacturer or whitespace.\n2. Verify system rejects duplicate registration.",
        "steps": [
            "1. Tap '+' FAB.",
            "2. Enter existing vehicle registration number.",
            "3. Select different manufacturer.",
            "4. Submit."
        ],
        "prerequisites": [
            "Vehicle already registered in user account."
        ],
        "expected_result": "Duplicate registration is blocked across all manufacturers and whitespace variants.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Regression",
        "locators": "addregistrationnumbertxt, submitvehiclebtn",
        "remarks": "BUG-013 regression gate."
    },
    {
        "id": "MV-010",
        "key": "mv_010",
        "name": "Regression BUG-014: Battery Capacity displays energy unit 'kWh' (not power 'kW')",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/vehicle_capicity_val",
        "description": "1. Inspect 'Capacity' value on vehicle cards in My Vehicles.\n2. Assert that unit suffix is 'kWh' (energy storage) and not 'kW' (power).",
        "steps": [
            "1. More > Manage vehicles.",
            "2. Read vehicle_capicity_val text.",
            "3. Verify unit is kWh."
        ],
        "prerequisites": [
            "Vehicle cards loaded."
        ],
        "expected_result": "Capacity labeled with 'kWh' (e.g. '70.0 kWh').",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Regression",
        "locators": "vehicle_capicity_val",
        "remarks": "BUG-014 regression gate."
    },
    {
        "id": "MV-011",
        "key": "mv_011",
        "name": "Allocated Users button displays vehicle assignment popup dialog",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "POST /api/ParkingStation/BookParkingStation/GetAssignedUserList",
        "description": "1. On vehicle card, tap 'Allocated Users' button.\n2. Verify 'Allocated Users' dialog appears displaying assigned users or 'Vehicle is not assigned to any user'.\n3. Dismiss dialog via close button (cancle_dialog).",
        "steps": [
            "1. On vehicle card, tap 'Allocated Users'.",
            "2. Verify assignment popup dialog appears.",
            "3. Close dialog."
        ],
        "prerequisites": [
            "Vehicle cards loaded in My Vehicles."
        ],
        "expected_result": "Tapping 'Allocated Users' queries GetAssignedUserList API and displays the assignment dialog.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "allocated_user, no_user_assign_txt, cancle_dialog",
        "remarks": "Vehicle user allocation dialog verification."
    },
    {
        "id": "MV-012",
        "key": "mv_012",
        "name": "Regression BUG-016: Edit Vehicle modal inputs are enabled & editable",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "Edit Vehicle Modal (Input Elements)",
        "description": "1. Tap 3-dots on vehicle card > Edit.\n2. Inspect input fields in Edit Vehicle modal.\n3. Verify editable fields are enabled (enabled='true').",
        "steps": [
            "1. Tap 3-dots > Edit.",
            "2. Check input enabled states."
        ],
        "prerequisites": [
            "Vehicle cards loaded in My Vehicles."
        ],
        "expected_result": "Editable fields are active and enabled, allowing vehicle updates.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Vehicles",
        "platform": "Android",
        "type": "Regression",
        "locators": "addregistrationnumbertxt, manufacturerSpinner, modelSpinner",
        "remarks": "BUG-016 regression gate."
    }
]


# ---------------------------------------------------------------------------
# Change PIN Test Suite (CP-001 to CP-013)
# ---------------------------------------------------------------------------
CHANGE_PIN_TESTS: List[Dict[str, Any]] = [
    {
        "id": "CP-001",
        "key": "cp_001",
        "name": "Change PIN form structure & UI elements verification",
        "module": "Change PIN",
        "priority": "P1",
        "associated_api": "ChangePinActivity (UI Layout)",
        "description": "1. Navigate to More > Change PIN.\n2. Verify Header ('Change PIN'), 3 PIN input fields (Current PIN, New PIN, Re-enter New PIN), Clear button, and Submit button are visible and properly rendered.",
        "steps": [
            "1. Navigate to More > Change PIN.",
            "2. Verify header_txt, current_pin_txt_one, pin_txt_one, re_enter_pin_txt_one.",
            "3. Verify clearuserpinbtn and submituserpinbtn."
        ],
        "prerequisites": ["User is logged into Charge_IN app."],
        "expected_result": "All Change PIN UI input fields, buttons, and titles render properly.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Functional",
        "locators": "header_txt, current_pin_txt_one, pin_txt_one, re_enter_pin_txt_one, clearuserpinbtn, submituserpinbtn",
        "remarks": "Change PIN form UI verification."
    },
    {
        "id": "CP-002",
        "key": "cp_002",
        "name": "Clear button resets all PIN input fields to empty",
        "module": "Change PIN",
        "priority": "P1",
        "associated_api": "ChangePinActivity (Form Reset)",
        "description": "1. Enter PIN digits into Current, New, and Re-enter PIN fields.\n2. Tap 'Clear' button.\n3. Verify all 3 PIN input fields are cleared to empty.",
        "steps": [
            "1. Enter PIN digits into all 3 fields.",
            "2. Tap 'Clear' button.",
            "3. Verify all fields are empty."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Tapping Clear resets all 3 PIN inputs to empty.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Functional",
        "locators": "clearuserpinbtn, current_pin_txt_one, pin_txt_one, re_enter_pin_txt_one",
        "remarks": "Form reset behavior verification."
    },
    {
        "id": "CP-003",
        "key": "cp_003",
        "name": "Mandatory Current PIN validation (Empty submission blocked)",
        "module": "Change PIN",
        "priority": "P0",
        "associated_api": "Client Validation (Input Guard)",
        "description": "1. Leave all fields empty.\n2. Tap 'Submit' button.\n3. Verify submission is blocked with validation message 'Please enter current PIN'.",
        "steps": [
            "1. Leave fields empty.",
            "2. Tap Submit.",
            "3. Verify validation error toast and form remains open."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Submission blocked when Current PIN is empty.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Validation",
        "locators": "submituserpinbtn, current_pin_txt_one",
        "remarks": "Input guard verification."
    },
    {
        "id": "CP-004",
        "key": "cp_004",
        "name": "Current PIN minimum length validation (< 4 digits blocked)",
        "module": "Change PIN",
        "priority": "P1",
        "associated_api": "Client Validation (Length Guard)",
        "description": "1. Enter 2 digits in Current PIN.\n2. Tap 'Submit'.\n3. Verify submission is blocked with 'Please enter valid current PIN'.",
        "steps": [
            "1. Enter '12' in Current PIN.",
            "2. Tap Submit.",
            "3. Verify validation rejection."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Submission blocked when Current PIN is less than 4 digits.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Validation",
        "locators": "submituserpinbtn, current_pin_txt_one",
        "remarks": "Current PIN length boundary check."
    },
    {
        "id": "CP-005",
        "key": "cp_005",
        "name": "Mandatory New PIN validation (Empty New PIN blocked)",
        "module": "Change PIN",
        "priority": "P0",
        "associated_api": "Client Validation (Input Guard)",
        "description": "1. Enter valid Current PIN.\n2. Leave New PIN and Re-enter PIN empty.\n3. Tap 'Submit'.\n4. Verify submission is blocked with 'Please enter new PIN'.",
        "steps": [
            "1. Enter Current PIN.",
            "2. Leave New PIN empty.",
            "3. Tap Submit.",
            "4. Verify rejection."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Submission blocked when New PIN is empty.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Validation",
        "locators": "submituserpinbtn, pin_txt_one",
        "remarks": "New PIN requirement verification."
    },
    {
        "id": "CP-006",
        "key": "cp_006",
        "name": "New PIN minimum length validation (< 4 digits blocked)",
        "module": "Change PIN",
        "priority": "P1",
        "associated_api": "Client Validation (Length Guard)",
        "description": "1. Enter valid Current PIN.\n2. Enter 2 digits in New PIN.\n3. Tap 'Submit'.\n4. Verify submission is blocked with 'Please enter valid new PIN'.",
        "steps": [
            "1. Enter Current PIN.",
            "2. Enter '56' in New PIN.",
            "3. Tap Submit.",
            "4. Verify rejection."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Submission blocked when New PIN is less than 4 digits.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Validation",
        "locators": "submituserpinbtn, pin_txt_one",
        "remarks": "New PIN length boundary check."
    },
    {
        "id": "CP-007",
        "key": "cp_007",
        "name": "Mandatory Re-enter PIN validation (Empty Re-enter blocked)",
        "module": "Change PIN",
        "priority": "P0",
        "associated_api": "Client Validation (Input Guard)",
        "description": "1. Enter valid Current PIN and New PIN.\n2. Leave Re-enter PIN empty.\n3. Tap 'Submit'.\n4. Verify submission is blocked with 'Please enter valid re-enter new PIN'.",
        "steps": [
            "1. Enter Current PIN and New PIN.",
            "2. Leave Re-enter empty.",
            "3. Tap Submit.",
            "4. Verify rejection."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Submission blocked when Re-enter PIN is empty.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Validation",
        "locators": "submituserpinbtn, re_enter_pin_txt_one",
        "remarks": "Re-enter PIN requirement verification."
    },
    {
        "id": "CP-008",
        "key": "cp_008",
        "name": "New PIN and Re-enter PIN mismatch validation",
        "module": "Change PIN",
        "priority": "P0",
        "associated_api": "Client Validation (Match Guard)",
        "description": "1. Enter valid Current PIN.\n2. Enter New PIN '5678' and Re-enter PIN '8765'.\n3. Tap 'Submit'.\n4. Verify submission is blocked with 'New PIN is not matching.'.",
        "steps": [
            "1. Enter mismatched New and Re-enter PINs.",
            "2. Tap Submit.",
            "3. Verify mismatch error."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Submission blocked when New PIN does not match Re-enter PIN.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Validation",
        "locators": "submituserpinbtn, pin_txt_one, re_enter_pin_txt_one",
        "remarks": "PIN match guard verification."
    },
    {
        "id": "CP-009",
        "key": "cp_009",
        "name": "Same PIN validation (New PIN cannot be identical to Current PIN)",
        "module": "Change PIN",
        "priority": "P1",
        "associated_api": "Client Validation (Policy Guard)",
        "description": "1. Enter Current PIN '1234'.\n2. Enter New PIN '1234' and Re-enter PIN '1234'.\n3. Tap 'Submit'.\n4. Verify submission is blocked with 'New PIN and current PIN can not be same.'.",
        "steps": [
            "1. Enter identical Current and New PINs.",
            "2. Tap Submit.",
            "3. Verify policy rejection toast."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Submission blocked without server call when New PIN is identical to Current PIN.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Validation",
        "locators": "submituserpinbtn, current_pin_txt_one, pin_txt_one",
        "remarks": "Security policy enforcement."
    },
    {
        "id": "CP-010",
        "key": "cp_010",
        "name": "Server-side rejection on incorrect Current PIN",
        "module": "Change PIN",
        "priority": "P0",
        "associated_api": "POST /api/UserInformation/User/ResetUserPIN",
        "description": "1. Enter incorrect Current PIN '9999'.\n2. Enter New PIN '5678' and Re-enter PIN '5678'.\n3. Tap 'Submit'.\n4. Verify server rejects with ActionID: 0 / EmployeeId: -2 and toast 'Please enter correct current PIN.'.",
        "steps": [
            "1. Enter wrong Current PIN.",
            "2. Submit request to server.",
            "3. Verify server error toast and form remains open."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Server securely rejects invalid current credentials with appropriate error message.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Security",
        "locators": "submituserpinbtn, current_pin_txt_one",
        "remarks": "Server credential authentication check."
    },
    {
        "id": "CP-011",
        "key": "cp_011",
        "name": "PIN masking and visibility toggle (Eye icon toggle verification)",
        "module": "Change PIN",
        "priority": "P2",
        "associated_api": "ChangePinActivity (View Masking)",
        "description": "1. Enter PINs in all 3 fields.\n2. Tap eye toggle icons on each field.\n3. Verify input fields switch from masked (password=true) to plain text (password=false) and vice versa.",
        "steps": [
            "1. Enter PINs.",
            "2. Tap eye icons.",
            "3. Verify password attribute toggles."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Tapping eye icons toggles PIN visibility between masked and unmasked states.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Functional",
        "locators": "pinPasswordHideShow, current_pin_txt_one, pin_txt_one, re_enter_pin_txt_one",
        "remarks": "Show/Hide PIN toggle verification."
    },
    {
        "id": "CP-012",
        "key": "cp_012",
        "name": "PIN field max length boundary (Strict 4 digits cap)",
        "module": "Change PIN",
        "priority": "P2",
        "associated_api": "ChangePinActivity (Input Filter)",
        "description": "1. Attempt to enter 6 digits into each PIN input field.\n2. Verify input filter strictly truncates/caps input to exactly 4 digits.",
        "steps": [
            "1. Enter 6 digits in fields.",
            "2. Verify text length equals 4."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "All PIN input fields cap input to a maximum of 4 digits.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Functional",
        "locators": "current_pin_txt_one, pin_txt_one, re_enter_pin_txt_one",
        "remarks": "Max input length constraint verification."
    },
    {
        "id": "CP-013",
        "key": "cp_013",
        "name": "Back navigation from Change PIN screen returns to More menu",
        "module": "Change PIN",
        "priority": "P1",
        "associated_api": "ChangePinActivity (Back Navigation)",
        "description": "1. On ChangePinActivity, tap the Back button (backBtn).\n2. Verify the application gracefully returns to BottomNavigationBarActivity without crash.",
        "steps": [
            "1. Tap back button.",
            "2. Verify focus returns to BottomNavigationBarActivity."
        ],
        "prerequisites": ["On ChangePinActivity screen."],
        "expected_result": "Tapping back button exits Change PIN and returns to previous activity.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Security",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn",
        "remarks": "Navigation stack verification."
    }
]


# ---------------------------------------------------------------------------
# Legal Documents Test Suite (LD-001 to LD-009)
# ---------------------------------------------------------------------------
LEGAL_DOCUMENTS_TESTS: List[Dict[str, Any]] = [
    {
        "id": "LD-001",
        "key": "ld_001",
        "name": "Legal Documents menu UI elements & list items verification",
        "module": "Legal Documents",
        "priority": "P1",
        "associated_api": "LegalDocumentActivity (UI Layout)",
        "description": "1. Navigate to More > Legal Documents.\n2. Verify Header ('Legal Documents'), back button, and all 4 document list items (Privacy Policy, Refund And Cancellation Policy, Terms And Conditions, About Us) are displayed.",
        "steps": [
            "1. Navigate to More > Legal Documents.",
            "2. Verify header_txt and backBtn.",
            "3. Verify all 4 document entries: privacyPolicy, refundCancellationPolicyText, termsAndConditionsText, aboutUsText."
        ],
        "prerequisites": ["User is logged into Charge_IN app."],
        "expected_result": "Legal Documents menu renders with all 4 document entries properly visible and interactive.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Functional",
        "locators": "header_txt, backBtn, privacyPolicy, refundCancellationPolicyText, termsAndConditionsText, aboutUsText",
        "remarks": "Legal documents menu list verification."
    },
    {
        "id": "LD-002",
        "key": "ld_002",
        "name": "Privacy Policy document loading & word baseline verification",
        "module": "Legal Documents",
        "priority": "P1",
        "associated_api": "https://web-chargein.m-devsecops.com/.../PrivacyPolicy.html",
        "description": "1. Tap 'Privacy Policy' row.\n2. Verify WebViewActivity opens with header 'Privacy Policy'.\n3. Verify WebView loads target URL successfully (HTTP 200).\n4. Verify document word count matches baseline (3,245 words).\n5. Tap back to return to Legal Documents.",
        "steps": [
            "1. Tap Privacy Policy row.",
            "2. Verify WebViewActivity and header_txt.",
            "3. Verify live document content and word count match baseline.",
            "4. Return to menu."
        ],
        "prerequisites": ["On LegalDocumentActivity screen."],
        "expected_result": "Privacy Policy document loads via WebView with valid HTTP 200 response and verified text content.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Functional",
        "locators": "privecy_policy_constl, header_txt, webView, backBtn",
        "remarks": "Privacy Policy baseline verification (3,245 words)."
    },
    {
        "id": "LD-003",
        "key": "ld_003",
        "name": "Refund & Cancellation Policy document loading & word baseline verification",
        "module": "Legal Documents",
        "priority": "P1",
        "associated_api": "https://web-chargein.m-devsecops.com/.../RefundAndCancellationPolicy.html",
        "description": "1. Tap 'Refund And Cancellation Policy' row.\n2. Verify WebViewActivity opens with header 'Refund And Cancellation Policy'.\n3. Verify WebView loads target URL successfully (HTTP 200).\n4. Verify document word count matches baseline (1,383 words).\n5. Tap back to return to Legal Documents.",
        "steps": [
            "1. Tap Refund And Cancellation Policy row.",
            "2. Verify WebViewActivity and header_txt.",
            "3. Verify live document content and word count match baseline.",
            "4. Return to menu."
        ],
        "prerequisites": ["On LegalDocumentActivity screen."],
        "expected_result": "Refund & Cancellation Policy loads via WebView with valid HTTP 200 response and verified text content.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Functional",
        "locators": "refundCancellationPolicy, header_txt, webView, backBtn",
        "remarks": "Refund & Cancellation Policy baseline verification (1,383 words)."
    },
    {
        "id": "LD-004",
        "key": "ld_004",
        "name": "Terms & Conditions document loading & word baseline verification",
        "module": "Legal Documents",
        "priority": "P1",
        "associated_api": "https://web-chargein.m-devsecops.com/.../TermsAndConditions.html",
        "description": "1. Tap 'Terms And Conditions' row.\n2. Verify WebViewActivity opens with header 'Terms And Conditions'.\n3. Verify WebView loads target URL successfully (HTTP 200).\n4. Verify document word count matches baseline (3,643 words).\n5. Tap back to return to Legal Documents.",
        "steps": [
            "1. Tap Terms And Conditions row.",
            "2. Verify WebViewActivity and header_txt.",
            "3. Verify live document content and word count match baseline.",
            "4. Return to menu."
        ],
        "prerequisites": ["On LegalDocumentActivity screen."],
        "expected_result": "Terms & Conditions document loads via WebView with valid HTTP 200 response and verified text content.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Functional",
        "locators": "termsAndConditions, header_txt, webView, backBtn",
        "remarks": "Terms & Conditions baseline verification (3,643 words)."
    },
    {
        "id": "LD-005",
        "key": "ld_005",
        "name": "About Us document loading & word baseline verification",
        "module": "Legal Documents",
        "priority": "P1",
        "associated_api": "https://web-chargein.m-devsecops.com/.../about-us.html",
        "description": "1. Tap 'About Us' row.\n2. Verify WebViewActivity opens with header 'About Us'.\n3. Verify WebView loads target URL successfully (HTTP 200).\n4. Verify document word count matches baseline (108 words).\n5. Tap back to return to Legal Documents.",
        "steps": [
            "1. Tap About Us row.",
            "2. Verify WebViewActivity and header_txt.",
            "3. Verify live document content and word count match baseline.",
            "4. Return to menu."
        ],
        "prerequisites": ["On LegalDocumentActivity screen."],
        "expected_result": "About Us document loads via WebView with valid HTTP 200 response and verified text content.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Functional",
        "locators": "aboutUs, header_txt, webView, backBtn",
        "remarks": "About Us baseline verification (108 words)."
    },
    {
        "id": "LD-006",
        "key": "ld_006",
        "name": "Legal documents content integrity & single-word change regression gate",
        "module": "Legal Documents",
        "priority": "P0",
        "associated_api": "Content Drift & Checksum Gate (All 4 Documents)",
        "description": "1. Check content hashes and word counts for all 4 legal documents.\n2. All documents currently marked 100% correct.\n3. If any single word changes in future releases without client sign-off, the regression gate flags the delta.",
        "steps": [
            "1. Evaluate word counts and SHA-256 hashes of all 4 legal pages.",
            "2. Compare against established production baseline.",
            "3. Assert 0 unauthorized word changes."
        ],
        "prerequisites": ["Network connectivity to staging web server."],
        "expected_result": "All 4 legal documents match the established word-for-word baseline without unauthorized modifications.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Regression",
        "locators": "webView, StaticPages",
        "remarks": "Single-word change detection gate across all legal documents."
    },
    {
        "id": "LD-007",
        "key": "ld_007",
        "name": "Back navigation from Legal Documents menu returns to More menu",
        "module": "Legal Documents",
        "priority": "P1",
        "associated_api": "LegalDocumentActivity (Back Navigation)",
        "description": "1. On LegalDocumentActivity, tap the Back button (backBtn).\n2. Verify the application gracefully returns to BottomNavigationBarActivity (More tab) without crash.",
        "steps": [
            "1. Tap backBtn on LegalDocumentActivity.",
            "2. Verify focus returns to BottomNavigationBarActivity."
        ],
        "prerequisites": ["On LegalDocumentActivity screen."],
        "expected_result": "Tapping back button exits Legal Documents and returns to previous activity.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn",
        "remarks": "Navigation stack verification."
    },
    {
        "id": "LD-008",
        "key": "ld_008",
        "name": "In-document WebView back button navigation stack integrity",
        "module": "Legal Documents",
        "priority": "P1",
        "associated_api": "WebViewActivity (Back Navigation)",
        "description": "1. Open any legal document in WebViewActivity.\n2. Tap back button (backBtn).\n3. Verify the activity pops back cleanly to LegalDocumentActivity without closing the entire app.",
        "steps": [
            "1. Open document in WebViewActivity.",
            "2. Tap back button.",
            "3. Verify focus returns to LegalDocumentActivity."
        ],
        "prerequisites": ["On WebViewActivity screen."],
        "expected_result": "Back button pops WebViewActivity and returns to LegalDocumentActivity.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolBarWebView",
        "remarks": "WebView navigation stack verification."
    },
    {
        "id": "LD-009",
        "key": "ld_009",
        "name": "Regression BUG-019: List item chevron icons accessibility contentDescription",
        "module": "Legal Documents",
        "priority": "P2",
        "associated_api": "LegalDocumentActivity (Accessibility Attributes)",
        "description": "1. Inspect ImageView chevron icons on Refund Policy, Terms, and About Us rows.\n2. Verify chevron icons do not incorrectly report contentDescription='Privacy Policy'.",
        "steps": [
            "1. Inspect chevron icons in LegalDocumentActivity.",
            "2. Assert content-desc is not hardcoded to 'Privacy Policy' on non-privacy rows."
        ],
        "prerequisites": ["On LegalDocumentActivity screen."],
        "expected_result": "Chevron icons have distinct, correct accessibility descriptions or null.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Legal",
        "platform": "Android",
        "type": "Regression",
        "locators": "refundCancellationPolicy, termsAndConditions, aboutUs",
        "remarks": "BUG-019 regression gate."
    }
]


# ---------------------------------------------------------------------------
# Saved Routes Test Suite (SR-001 to SR-012)
# ---------------------------------------------------------------------------
SAVED_ROUTES_TESTS: List[Dict[str, Any]] = [
    {
        "id": "SR-001",
        "key": "sr_001",
        "name": "Saved Routes navigation entry point from Home Screen map overlay",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SavedRouteActivity (Route Planner Entry)",
        "description": "1. Launch Charge_IN and ensure on Home screen map.\n2. Tap the Route Plan details icon (routePlanner) on the right map overlay.\n3. Verify navigation transitions to SavedRouteActivity with header 'Saved Routes'.",
        "steps": [
            "1. From Home screen, locate routePlanner button at [1058, 1267][1198, 1407].",
            "2. Tap routePlanner button.",
            "3. Assert focus transitions to SavedRouteActivity and header_txt is 'Saved Routes'."
        ],
        "prerequisites": ["User is logged into Charge_IN app."],
        "expected_result": "App navigates to SavedRouteActivity showing 'Saved Routes' header.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Navigation",
        "locators": "routePlanner, header_txt",
        "remarks": "Homepage to Saved Routes entry point."
    },
    {
        "id": "SR-002",
        "key": "sr_002",
        "name": "Saved Routes initial empty state UI verification",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SavedRouteActivity (Empty State)",
        "description": "1. Navigate to SavedRouteActivity when no route is saved.\n2. Verify empty state message 'No saved route found' (noAvailablePoint).\n3. Verify 'ADD NEW ROUTE PLAN' CTA button (add_new_route) is visible and active.",
        "steps": [
            "1. Inspect SavedRouteActivity view hierarchy.",
            "2. Assert noAvailablePoint has text 'No saved route found'.",
            "3. Assert add_new_route button is displayed."
        ],
        "prerequisites": ["No route saved on account."],
        "expected_result": "Empty state message and 'ADD NEW ROUTE PLAN' button rendered correctly.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "UI Verification",
        "locators": "noAvailablePoint, add_new_route",
        "remarks": "Empty list state verification."
    },
    {
        "id": "SR-003",
        "key": "sr_003",
        "name": "Add Vehicle Details configuration screen & parameter defaults",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "RoutePlannerSettingActivity (Vehicle Configuration)",
        "description": "1. From SavedRouteActivity, tap 'ADD NEW ROUTE PLAN'.\n2. Verify RoutePlannerSettingActivity launches with header 'Add Vehicle Details'.\n3. Verify EV Model spinner, EV Range (default 200 Km), Current SOC (14.7%), End SOC (0%), and distance buffer (5 Km) inputs.",
        "steps": [
            "1. Tap add_new_route button.",
            "2. Verify focus is RoutePlannerSettingActivity.",
            "3. Verify ev_range_edtxt, current_soc_edtxt, end_soc_edtxt, left_right_distance_edtxt, and route_setting_btn."
        ],
        "prerequisites": ["On SavedRouteActivity."],
        "expected_result": "Vehicle details form loads with registered vehicle and default simulation parameters.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Functional",
        "locators": "ev_range_edtxt, current_soc_edtxt, route_setting_btn",
        "remarks": "EV route parameters setup."
    },
    {
        "id": "SR-004",
        "key": "sr_004",
        "name": "Plan Your Route screen loading & origin auto-population",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SelectRouteGoogleMapActivity (Route Planning Map)",
        "description": "1. On RoutePlannerSettingActivity, tap 'Submit'.\n2. Verify SelectRouteGoogleMapActivity loads with header 'Plan Your Route'.\n3. Verify origin field (start_loc) auto-populates with current GPS location.",
        "steps": [
            "1. Tap route_setting_btn (Submit).",
            "2. Assert focus is SelectRouteGoogleMapActivity.",
            "3. Assert start_loc contains valid address text."
        ],
        "prerequisites": ["On RoutePlannerSettingActivity."],
        "expected_result": "Google Map loads and start_loc is auto-populated with current address.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Functional",
        "locators": "start_loc, description_loc, header_txt",
        "remarks": "Origin GPS auto-detection."
    },
    {
        "id": "SR-005",
        "key": "sr_005",
        "name": "Destination search input & live Google Places autocomplete",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SelectRouteGoogleMapActivity (Places Autocomplete)",
        "description": "1. Tap destination field (description_loc) and enter search query (e.g. 'Agra').\n2. Verify live Google Places suggestions dropdown appears with matching locations.",
        "steps": [
            "1. Focus description_loc input.",
            "2. Type query 'Agra'.",
            "3. Assert suggestions list appears."
        ],
        "prerequisites": ["On SelectRouteGoogleMapActivity."],
        "expected_result": "Places autocomplete suggestions populate dynamically.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Functional",
        "locators": "description_loc",
        "remarks": "Autocomplete search verification."
    },
    {
        "id": "SR-006",
        "key": "sr_006",
        "name": "Route calculation & alternative route comparison card selection",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SelectRouteGoogleMapActivity (Route Matrix & EV Stations)",
        "description": "1. Select destination from suggestions.\n2. Wait for Google Directions calculation and EV charger waypoint mapping.\n3. Verify bottom route cards appear with distance, duration, station count, and 'Select' button.",
        "steps": [
            "1. Tap destination suggestion.",
            "2. Wait for route calculation.",
            "3. Verify route_name_txt, route_time_txt, route_distance_txt, and route_select_txt are visible."
        ],
        "prerequisites": ["Destination entered."],
        "expected_result": "Route polyline drawn on map and route summary cards display available charging stations.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Functional",
        "locators": "route_name_txt, route_distance_txt, route_select_txt",
        "remarks": "Route calculation with EV stations."
    },
    {
        "id": "SR-007",
        "key": "sr_007",
        "name": "Route Animation itinerary bottom sheet expansion & waypoint review",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "RouteAnimationGoogleMapActivity (Route Itinerary Bottom Sheet)",
        "description": "1. Tap 'Select' on preferred route card.\n2. Verify RouteAnimationGoogleMapActivity loads.\n3. Swipe up bottom sheet (route_list_bottom_sheet) and verify departure/arrival waypoints and action buttons.",
        "steps": [
            "1. Tap route_select_txt.",
            "2. Assert focus is RouteAnimationGoogleMapActivity.",
            "3. Swipe up bottom sheet and verify distance_txt, time_txt, save_later_btn, and save_start_btn."
        ],
        "prerequisites": ["Route selected."],
        "expected_result": "Bottom sheet expands smoothly with full itinerary details and action buttons.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Functional",
        "locators": "route_list_bottom_sheet, distance_txt, save_later_btn",
        "remarks": "Route itinerary review."
    },
    {
        "id": "SR-008",
        "key": "sr_008",
        "name": "Route naming dialog & 'Save for later' persistence flow",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "RouteAnimationGoogleMapActivity (Save Route Dialog)",
        "description": "1. In expanded bottom sheet, tap 'Save for later' (save_later_btn).\n2. Verify 'Route name' modal dialog appears with editable route name (route_name_edtxt).\n3. Tap 'SAVE' button and verify route is persisted and app returns to SavedRouteActivity.",
        "steps": [
            "1. Tap save_later_btn.",
            "2. Assert 'Route name' dialog with route_name_edtxt, cancel, and save buttons.",
            "3. Tap save button.",
            "4. Assert transition back to SavedRouteActivity."
        ],
        "prerequisites": ["Itinerary sheet expanded."],
        "expected_result": "Route name dialog opens and saving persists route to Saved Routes list.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Functional",
        "locators": "save_later_btn, route_name_edtxt, save",
        "remarks": "Route persistence verification."
    },
    {
        "id": "SR-009",
        "key": "sr_009",
        "name": "Saved route card display & metadata verification",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SavedRouteActivity (Saved Routes List)",
        "description": "1. Verify 'Your route plans' section header on SavedRouteActivity.\n2. Verify route card elements: trip_name, trip_time_distance, trip_date, last_navigated_date, modelName.\n3. Verify action icons: delete_route_img, navigateImg, shareRouteImg.",
        "steps": [
            "1. Inspect SavedRouteActivity with saved route.",
            "2. Assert trip_name, trip_date, and modelName are rendered.",
            "3. Assert delete_route_img, navigateImg, and shareRouteImg are present."
        ],
        "prerequisites": ["Route saved."],
        "expected_result": "Saved route card displays all metadata and action buttons.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "UI Verification",
        "locators": "trip_name, trip_time_distance, delete_route_img, navigateImg, shareRouteImg",
        "remarks": "Card layout verification."
    },
    {
        "id": "SR-010",
        "key": "sr_010",
        "name": "Share saved route via Android Intent Chooser",
        "module": "Saved Routes",
        "priority": "P2",
        "associated_api": "SavedRouteActivity (Share Route Intent)",
        "description": "1. On saved route card, tap share icon (shareRouteImg).\n2. Verify Android Intent Chooser launches containing valid Google Maps directions URL.",
        "steps": [
            "1. Tap shareRouteImg.",
            "2. Assert Intent Chooser opens with Google Maps URL.",
            "3. Dismiss share dialog."
        ],
        "prerequisites": ["Saved route displayed."],
        "expected_result": "System share sheet opens with complete origin and destination maps link.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Integration",
        "locators": "shareRouteImg",
        "remarks": "External share intent verification."
    },
    {
        "id": "SR-011",
        "key": "sr_011",
        "name": "Navigate saved route launch via Google Maps application",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SavedRouteActivity (Navigate Intent)",
        "description": "1. On saved route card, tap navigation icon (navigateImg).\n2. Verify Google Maps application (com.google.android.apps.maps) launches with active turn-by-turn route.",
        "steps": [
            "1. Tap navigateImg.",
            "2. Assert Google Maps activity launches.",
            "3. Return to Charge_IN app."
        ],
        "prerequisites": ["Saved route displayed."],
        "expected_result": "Google Maps launches with active navigation route.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Integration",
        "locators": "navigateImg",
        "remarks": "External navigation launch."
    },
    {
        "id": "SR-012",
        "key": "sr_012",
        "name": "Delete saved route confirmation modal & empty state restoration",
        "module": "Saved Routes",
        "priority": "P1",
        "associated_api": "SavedRouteActivity (Delete Route Lifecycle)",
        "description": "1. Tap delete icon (delete_route_img).\n2. Verify confirmation dialog 'Do you want to delete route' with CANCEL and OK.\n3. Test CANCEL preserves route; test OK deletes route and restores empty state ('No saved route found').",
        "steps": [
            "1. Tap delete_route_img.",
            "2. Assert confirmation dialog with cancel and okay buttons.",
            "3. Tap okay button.",
            "4. Assert route is deleted and noAvailablePoint ('No saved route found') appears."
        ],
        "prerequisites": ["Saved route displayed."],
        "expected_result": "Confirmation modal prevents accidental deletion; confirming deletion cleans up route and restores empty state.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes",
        "platform": "Android",
        "type": "Functional",
        "locators": "delete_route_img, alertMessage, okay, noAvailablePoint",
        "remarks": "Full delete lifecycle verification."
    }
]


PROFILE_TESTS: List[Dict[str, Any]] = [
    {
        "id": "PRF-001",
        "key": "prf_001",
        "name": "User Profile Header & Avatar Initials Verification on More Screen",
        "module": "Profile",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/user_name_txt (MoreFragment)",
        "description": "1. Navigate to More screen.\n2. Verify the profile card displays the user's avatar circle with initials ('AS').\n3. Verify the user full name ('amit sheoran') is rendered prominently.\n4. Verify the registered mobile number ('8824444866') is displayed.",
        "steps": [
            "1. Tap 'More' bottom navigation tab.",
            "2. Inspect profile card container (user_info_ly).",
            "3. Assert user_name_header contains initials ('AS').",
            "4. Assert user_name_txt displays registered customer name ('amit sheoran').",
            "5. Assert user_mobile_txt displays registered mobile ('8824444866')."
        ],
        "prerequisites": ["Charge_IN Android installed; logged in as 8824444866."],
        "expected_result": "Profile card displays correct initials badge 'AS', customer name 'amit sheoran', and registered mobile '8824444866'.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "UI",
        "locators": "user_info_ly, user_name_header, user_name_txt, user_mobile_txt",
        "remarks": "Core user identity and session persistence check."
    },
    {
        "id": "PRF-002",
        "key": "prf_002",
        "name": "Edit Profile Navigation via Pencil Icon",
        "module": "Profile",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. On More screen, locate the edit pencil icon (user_edit_txt) next to user credentials.\n2. Tap user_edit_txt.\n3. Verify Edit Profile activity opens and header title displays 'Edit Profile'.",
        "steps": [
            "1. On More screen, tap user_edit_txt edit pencil icon.",
            "2. Wait for Edit Profile activity transition.",
            "3. Assert screen header_txt displays 'Edit Profile'.",
            "4. Tap device back button to return safely to More screen."
        ],
        "prerequisites": ["User on More screen with profile card displayed."],
        "expected_result": "Edit Profile screen launches smoothly with 'Edit Profile' header.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "UI",
        "locators": "user_edit_txt, header_txt",
        "remarks": "Profile edit workflow entry point verification."
    },
    {
        "id": "PRF-003",
        "key": "prf_003",
        "name": "Pre-filled Form Data Verification in Edit Profile Screen",
        "module": "Profile",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/name_edtxt (EditProfileActivity)",
        "description": "1. Open Edit Profile screen.\n2. Verify all existing customer details are pre-filled:\n   - Name matches registered customer name ('amit sheoran').\n   - Mobile matches registered phone ('8824444866').\n   - Address text is loaded.\n   - State dropdown displays registered State (e.g. 'Rajasthan').\n   - City dropdown displays registered City (e.g. 'Pilani').\n   - PIN Code field displays registered 6-digit postal code (e.g. '333031').",
        "steps": [
            "1. Open Edit Profile screen.",
            "2. Assert name_edtxt text matches registered name.",
            "3. Assert mobile_edtxt text matches registered phone.",
            "4. Assert address_edtxt contains non-empty address.",
            "5. Assert state_txt / spinner displays selected state.",
            "6. Assert city_txt / spinner displays selected city.",
            "7. Assert zip_code_edtxt contains 6-digit PIN code."
        ],
        "prerequisites": ["User logged in with profile details existing on backend."],
        "expected_result": "All form inputs accurately pre-populate with backend profile data without blank fields.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Data Integrity",
        "locators": "name_edtxt, mobile_edtxt, address_edtxt, state_txt, city_txt, zip_code_edtxt",
        "remarks": "Data integrity test ensuring API pre-population is seamless."
    },
    {
        "id": "PRF-004",
        "key": "prf_004",
        "name": "Mobile Number Field Immutability Protection",
        "module": "Profile",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/mobile_edtxt (EditProfileActivity)",
        "description": "1. In Edit Profile form, attempt to edit or focus the Mobile Number input field.\n2. Verify the mobile number field is disabled / read-only to prevent unauthorized MSISDN re-binding without OTP re-verification.",
        "steps": [
            "1. On Edit Profile screen, inspect mobile_edtxt field attributes.",
            "2. Verify focusable is false or input is non-editable.",
            "3. Attempt to tap mobile_edtxt and verify registered number remains unchanged."
        ],
        "prerequisites": ["Edit Profile form open."],
        "expected_result": "Primary mobile number cannot be altered directly; remains read-only for security.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Security",
        "locators": "mobile_edtxt, mobile_txt",
        "remarks": "Security gate preventing phone hijacking without OTP verification."
    },
    {
        "id": "PRF-005",
        "key": "prf_005",
        "name": "Mandatory Name Field Validation (Blank Name Input)",
        "module": "Profile",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/name_edtxt (Validation Gate)",
        "description": "1. In Edit Profile, clear the Name input field.\n2. Tap 'Edit Profile' (update_profile) button.\n3. Verify form validation catches empty field and prompts user to enter a valid name.",
        "steps": [
            "1. Focus name_edtxt on Edit Profile screen.",
            "2. Clear existing name text.",
            "3. Tap update_profile button.",
            "4. Assert validation error or toast appears preventing empty name submission.",
            "5. Re-populate original name ('amit sheoran') to restore clean state."
        ],
        "prerequisites": ["Edit Profile form open with pre-filled name."],
        "expected_result": "Validation prevents empty submission; displays appropriate error message.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Functional",
        "locators": "name_edtxt, update_profile",
        "remarks": "Client-side validation boundary check."
    },
    {
        "id": "PRF-006",
        "key": "prf_006",
        "name": "Postal PIN Code Input & 6-Digit Format Validation",
        "module": "Profile",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/zip_code_edtxt (Validation Gate)",
        "description": "1. Inspect PIN Code (zip_code_edtxt) field.\n2. Verify the field enforces standard 6-digit numeric postal code format.\n3. Verify invalid lengths (e.g. 3 digits) trigger validation warnings.",
        "steps": [
            "1. Inspect zip_code_edtxt value on Edit Profile screen.",
            "2. Verify value length equals 6 numeric digits.",
            "3. Verify non-numeric input is masked or rejected."
        ],
        "prerequisites": ["Edit Profile form open."],
        "expected_result": "Postal code adheres strictly to 6-digit format.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Functional",
        "locators": "zip_code_edtxt, zip_code_txt",
        "remarks": "Address postal code boundary verification."
    },
    {
        "id": "PRF-007",
        "key": "prf_007",
        "name": "GSTIN Disclaimer & Support Contact Notice Display",
        "module": "Profile",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/gstin_disclaimber_txt (EditProfileActivity)",
        "description": "1. Scroll to the lower section of Edit Profile screen.\n2. Locate the GSTIN disclaimer label.\n3. Verify the disclaimer text states: 'Customers who wish to share their GSTIN details, please contact customer support.'",
        "steps": [
            "1. On Edit Profile screen, scroll to gstin_disclaimber_txt.",
            "2. Assert gstin_disclaimber_txt is visible.",
            "3. Assert text contains 'GSTIN details' and 'contact customer support'."
        ],
        "prerequisites": ["Edit Profile screen displayed."],
        "expected_result": "GSTIN support disclaimer renders clearly without truncation.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "UI",
        "locators": "gstin_disclaimber_txt",
        "remarks": "Statutory / tax advisory text verification."
    },
    {
        "id": "PRF-008",
        "key": "prf_008",
        "name": "Delete Profile Button Presence & Account Safety Guard",
        "module": "Profile",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/delete_profile (Account Lifecycle)",
        "description": "1. On Edit Profile screen, verify 'Delete Profile' action button (delete_profile) is visible.\n2. Tap 'Delete Profile' button.\n3. Verify confirmation safety dialog appears warning about irreversible account deletion.\n4. Cancel dialog to prevent account removal.",
        "steps": [
            "1. Verify delete_profile button is present on Edit Profile screen.",
            "2. Tap delete_profile button.",
            "3. Assert confirmation alert dialog appears.",
            "4. Tap Cancel / Back button to safely dismiss the dialog."
        ],
        "prerequisites": ["Edit Profile screen displayed."],
        "expected_result": "Delete Profile button renders; safety confirmation prevents inadvertent deletion.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Functional",
        "locators": "delete_profile, alertTitle, button2",
        "remarks": "Account deletion compliance and user safety guard check."
    }
]


LOGIN_TESTS: List[Dict[str, Any]] = [
    {
        "id": "LOG-001",
        "key": "log_001",
        "name": "Login with Registered Mobile and Valid PIN Verification",
        "module": "Login",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/login_btn (LoginActivity)",
        "description": "1. Launch app on login screen.\n2. Enter registered mobile number (8824444866).\n3. Enter valid security PIN.\n4. Assert user is authenticated and Home map screen loads.",
        "steps": [
            "1. Enter 10-digit registered mobile number.",
            "2. Tap Login button.",
            "3. Enter valid security PIN.",
            "4. Verify Home screen displays with user session active."
        ],
        "prerequisites": ["User registered with active credentials."],
        "expected_result": "Authentication completes successfully and navigates to Home screen.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Login",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, verify",
        "remarks": "Core user login verification."
    },
    {
        "id": "LOG-002",
        "key": "log_002",
        "name": "Empty Mobile Number Submission Validation",
        "module": "Login",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (Validation)",
        "description": "1. Leave mobile number field blank.\n2. Tap Login button.\n3. Assert validation warning prompts user to enter mobile number.",
        "steps": [
            "1. Leave mobile number field blank.",
            "2. Tap Login button.",
            "3. Assert validation error message appears."
        ],
        "prerequisites": ["Login screen open."],
        "expected_result": "Validation prevents proceeding with empty mobile number.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Login",
        "platform": "Android",
        "type": "Functional",
        "locators": "loginID_edtxt, login_btn",
        "remarks": "Empty input boundary check."
    },
    {
        "id": "LOG-003",
        "key": "log_003",
        "name": "Invalid Mobile Number Length Validation (< 10 Digits)",
        "module": "Login",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (Validation)",
        "description": "1. Enter mobile number with less than 10 digits (e.g. 5 digits).\n2. Tap Login button.\n3. Assert validation warning prompts for valid 10-digit number.",
        "steps": [
            "1. Enter less than 10 digits in mobile input.",
            "2. Tap Login button.",
            "3. Assert 10-digit mobile number error message."
        ],
        "prerequisites": ["Login screen open."],
        "expected_result": "Validation prevents proceeding with invalid length mobile number.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Login",
        "platform": "Android",
        "type": "Functional",
        "locators": "loginID_edtxt, login_btn",
        "remarks": "Length boundary check."
    },
    {
        "id": "LOG-004",
        "key": "log_004",
        "name": "Invalid PIN Entry & Authentication Error Notice",
        "module": "Login",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/verify (Auth API)",
        "description": "1. Enter valid registered mobile.\n2. Enter incorrect PIN on PIN entry screen.\n3. Assert invalid PIN error message is displayed.",
        "steps": [
            "1. Enter valid mobile number and proceed to PIN screen.",
            "2. Enter incorrect 4-digit PIN.",
            "3. Assert invalid PIN error alert."
        ],
        "prerequisites": ["User on PIN entry screen."],
        "expected_result": "Invalid credentials rejected; authentication fails safely.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Login",
        "platform": "Android",
        "type": "Security",
        "locators": "verify, alertMessage",
        "remarks": "Authentication negative security check."
    },
    {
        "id": "LOG-005",
        "key": "log_005",
        "name": "OTP Screen Layout & Resend Countdown Timer",
        "module": "Login",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/continueOTPValidation (OTP Gateway)",
        "description": "1. Trigger OTP verification flow.\n2. Verify OTP input fields and resend countdown timer are rendered.",
        "steps": [
            "1. Enter mobile and request OTP.",
            "2. Observe OTP input boxes and resend timer.",
            "3. Assert resend button activates upon timer expiration."
        ],
        "prerequisites": ["OTP flow initiated."],
        "expected_result": "OTP screen displays proper layout with active countdown timer.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Login",
        "platform": "Android",
        "type": "UI",
        "locators": "continueOTPValidation, resend_txt",
        "remarks": "OTP delivery UX check."
    },
    {
        "id": "LOG-006",
        "key": "log_006",
        "name": "User Logout and Session Cleardown",
        "module": "Login",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/logout (Session Teardown)",
        "description": "1. Navigate to More screen.\n2. Tap Logout button.\n3. Verify session tokens cleared and app returns cleanly to login/guest screen.",
        "steps": [
            "1. More screen > tap Logout.",
            "2. Confirm logout in modal dialog.",
            "3. Assert user is redirected to unauthenticated state."
        ],
        "prerequisites": ["User logged in."],
        "expected_result": "User session safely terminated and credentials cleared.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "Login",
        "platform": "Android",
        "type": "Lifecycle",
        "locators": "logout, confirm_btn",
        "remarks": "Session termination lifecycle test."
    }
]


HISTORY_BOOKING_TESTS: List[Dict[str, Any]] = [
    {
        "id": "HIST-001",
        "key": "hist_001",
        "name": "History Screen Launch & Three-Tab Navigation Layout Verification",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/header_txt (TransactionsFragment)",
        "description": "1. From bottom navigation bar, tap History tab.\n2. Verify screen title displays 'Charging History'.\n3. Verify presence of all three primary tabs: 'Ongoing', 'Cancelled', and 'Completed'.\n4. Verify active tab indicator default state.",
        "steps": [
            "1. Tap History bottom navigation item (id: transactions).",
            "2. Assert header_txt text equals 'Charging History'.",
            "3. Assert bookStatustabs contains 'Ongoing', 'Cancelled', and 'Completed'.",
            "4. Verify 'Ongoing' is selected by default."
        ],
        "prerequisites": ["Charge_IN Android active and logged in as 7310816868."],
        "expected_result": "Charging History screen loads with all three tabs visible and interactive.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "UI",
        "locators": "transactions, header_txt, bookStatustabs",
        "remarks": "Core module entry point verification."
    },
    {
        "id": "HIST-002",
        "key": "hist_002",
        "name": "Three-Tab Switching & State Persistence (Ongoing, Cancelled, Completed)",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/bookStatustabs (ViewPager/Tabs)",
        "description": "1. Switch from Ongoing to Cancelled tab and verify cancelled list renders.\n2. Switch from Cancelled to Completed tab and verify completed list renders.\n3. Switch back to Ongoing tab and verify ongoing state is intact.",
        "steps": [
            "1. Tap 'Cancelled' tab header.",
            "2. Assert Cancelled bookings list is displayed.",
            "3. Tap 'Completed' tab header.",
            "4. Assert Completed bookings list is displayed.",
            "5. Tap 'Ongoing' tab header.",
            "6. Assert Ongoing booking card is preserved without reload glitch."
        ],
        "prerequisites": ["User on Charging History screen."],
        "expected_result": "Smooth transition across all three tabs with zero data loss or layout tearing.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Functional",
        "locators": "bookStatustabs",
        "remarks": "Tab switching and fragment lifecycle test."
    },
    {
        "id": "HIST-003",
        "key": "hist_003",
        "name": "History Floating Action Refresh & API Synchronization",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/refresh (Sync API)",
        "description": "1. On History screen, locate floating Refresh button.\n2. Tap Refresh button.\n3. Verify app triggers backend synchronization and updates booking records.",
        "steps": [
            "1. Locate floating Refresh button at bottom.",
            "2. Tap Refresh button.",
            "3. Verify network sync indicator triggers and updated booking data loads."
        ],
        "prerequisites": ["User on Charging History screen."],
        "expected_result": "Refresh action triggers API re-fetch and updates session cards cleanly.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Functional",
        "locators": "refresh",
        "remarks": "Data synchronization test."
    },
    {
        "id": "HIST-004",
        "key": "hist_004",
        "name": "Ongoing Booking Card Mandatory Metadata Rendering",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/charging_station_name (ActiveSessionCard)",
        "description": "1. Under Ongoing tab, inspect active charging session card.\n2. Verify Station Name (charging_station_name).\n3. Verify Charger Code (charger_code).\n4. Verify Connector ID (connector_sequence_id).\n5. Verify Booking ID (booking_id).\n6. Verify Booked On Date (booking_on).\n7. Verify Booking Date and Time (booking_date, booking_time).\n8. Verify Payment Status (payment_status).\n9. Verify 'View Status' button (viewchargeprogress).",
        "steps": [
            "1. On Ongoing tab, locate active charging session card.",
            "2. Assert charging_station_name is displayed.",
            "3. Assert charger_code is displayed (e.g. 'IOCLMPAC5752').",
            "4. Assert connector_sequence_id is displayed (e.g. '1').",
            "5. Assert booking_id is displayed (e.g. '317').",
            "6. Assert booking_date and booking_time are displayed.",
            "7. Assert payment_status is 'Paid'.",
            "8. Assert viewchargeprogress button is rendered."
        ],
        "prerequisites": ["User logged in as 7310816868 with active ongoing booking."],
        "expected_result": "All mandatory ongoing booking parameters render completely without missing or truncated fields.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "UI",
        "locators": "charging_station_name, charger_code, connector_sequence_id, booking_id, booking_on, booking_date, booking_time, payment_status, viewchargeprogress",
        "remarks": "Primary Ongoing booking data contract verification."
    },
    {
        "id": "HIST-005",
        "key": "hist_005",
        "name": "Ongoing Booking Empty State Handling",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/no_upcoming_booking (EmptyStateView)",
        "description": "1. When user has no active charging sessions, inspect Ongoing tab.\n2. Verify clean empty state graphic.\n3. Verify descriptive message 'No upcoming booking in Progress' (no_upcoming_booking).",
        "steps": [
            "1. Switch to account with no ongoing session.",
            "2. Tap Ongoing tab.",
            "3. Assert no_upcoming_booking text view displays 'No upcoming booking in Progress'.",
            "4. Verify zero phantom cards or broken spinners appear."
        ],
        "prerequisites": ["User with zero ongoing sessions."],
        "expected_result": "Clean empty state illustration and message 'No upcoming booking in Progress' displayed.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "UI",
        "locators": "no_upcoming_booking",
        "remarks": "Empty state defensive verification."
    },
    {
        "id": "HIST-006",
        "key": "hist_006",
        "name": "View Status Transition: Initializing Charging Screen Handshake (2-4s)",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/viewchargeprogress (ChargingHandshakeActivity)",
        "description": "1. On Ongoing booking card, tap 'View Status' button (viewchargeprogress).\n2. Verify 'Initializing Charging' intermediate screen launches immediately.\n3. Verify guidance texts: 'Power Flowing Successfully', 'Final checks in progress', 'You can relax now'.\n4. Verify automatic transition to 'Charging Logs' screen occurs within 2 to 4 seconds.",
        "steps": [
            "1. Tap 'View Status' (viewchargeprogress) on Ongoing card.",
            "2. Assert header_txt displays 'Initializing Charging'.",
            "3. Assert user_guide_msg_txt ('Final checks in progress') and power_flowing_txt ('Power Flowing Successfully') are visible.",
            "4. Measure transition timer; assert screen automatically navigates to 'Charging Logs' within 2-4 seconds."
        ],
        "prerequisites": ["Ongoing booking active on user account."],
        "expected_result": "Initializing Charging screen opens, shows charging handshake feedback, and smoothly auto-transitions to Charging Logs.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Functional",
        "locators": "viewchargeprogress, header_txt, user_guide_msg_txt, power_flowing_txt, relax_txt",
        "remarks": "Live charging session telemetry handshake flow."
    },
    {
        "id": "HIST-007",
        "key": "hist_007",
        "name": "Charging Logs Screen: Real-Time Telemetry & Metric Gauges",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/status_txt (ChargingLogsActivity)",
        "description": "1. On Charging Logs screen, verify session telemetry:\n   - Status indicator ('Status : Charging in Progress').\n   - Battery percentage SoC gauge (battery_percentage_status).\n   - Station details (station_name_val, charger_id_val, connector_type_val).\n   - Charging Start Time (charging_start_time_value).\n   - Charging Duration (charging_complete_time_value).\n   - Energy Consumed (energy_consume_value, e.g. kW units).\n   - Amount excl. tax (total_amount_reading_value).\n   - Battery Charged In This Session (battery_charged_value).\n   - Emergency safety guidance note (emergency_note).",
        "steps": [
            "1. Navigate to Charging Logs screen.",
            "2. Assert status_txt contains 'Charging in Progress'.",
            "3. Assert battery_percentage_status SoC is displayed.",
            "4. Assert station_name_val, charger_id_val, and connector_type_val match booking.",
            "5. Assert charging_start_time_value and charging_complete_time_value are populated.",
            "6. Assert energy_consume_value displays numeric power with kW units.",
            "7. Assert total_amount_reading_value displays currency amount.",
            "8. Assert emergency_note displays 'In case of any emergency, please press the emergency button on the charger'."
        ],
        "prerequisites": ["User in active Charging Logs screen."],
        "expected_result": "Charging Logs displays accurate real-time telemetry gauges and safety advisories.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Data Integrity",
        "locators": "status_txt, battery_percentage_status, station_name_val, charger_id_val, connector_type_val, charging_start_time_value, charging_complete_time_value, energy_consume_value, total_amount_reading_value, emergency_note",
        "remarks": "Real-time IoT telemetry audit."
    },
    {
        "id": "HIST-008",
        "key": "hist_008",
        "name": "Stop Charging Action Button & Safety Confirmation Dialog",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/stop_charging_btn (SessionTermination)",
        "description": "1. On Charging Logs screen, locate 'STOP' action button (stop_charging_btn).\n2. Verify button styling and placement at bottom.\n3. Tap 'STOP' button.\n4. Verify confirmation modal dialog appears to prevent accidental charging termination.\n5. Cancel dialog to keep charging session active.",
        "steps": [
            "1. On Charging Logs screen, inspect stop_charging_btn.",
            "2. Assert stop_charging_btn text is 'STOP'.",
            "3. Tap stop_charging_btn.",
            "4. Assert confirmation alert dialog appears with confirm and cancel options.",
            "5. Tap Cancel button to safely maintain ongoing charging."
        ],
        "prerequisites": ["Active charging session displayed in Charging Logs."],
        "expected_result": "Stop Charging button triggers safety confirmation prompt preventing accidental shutoff.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Safety/Functional",
        "locators": "stop_charging_btn, alertTitle, cancelButton",
        "remarks": "Safety critical hardware shutoff action."
    },
    {
        "id": "HIST-009",
        "key": "hist_009",
        "name": "Charging Logs Direct Home Navigation Shortcut",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/backBtn (NavigationStack)",
        "description": "1. On Charging Logs screen, tap Back button (backBtn) or Home shortcut.\n2. Verify app returns directly to main Home map without dropping active session telemetry or wedging navigation stack.",
        "steps": [
            "1. On Charging Logs screen, tap backBtn.",
            "2. Assert app returns to main navigation stack (Charging History / Home).",
            "3. Tap Home tab.",
            "4. Assert Google Maps home screen renders cleanly."
        ],
        "prerequisites": ["User in Charging Logs screen."],
        "expected_result": "User can navigate smoothly between charging logs and Home map without session disruption.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Navigation",
        "locators": "backBtn, navigation_home",
        "remarks": "Navigation stack integrity."
    },
    {
        "id": "HIST-010",
        "key": "hist_010",
        "name": "Charger Navigation Map Icon & External Intent Redirection",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/routePlanner (NavigationIntent)",
        "description": "1. On Ongoing session view, tap navigation map icon.\n2. Verify app launches external Google Maps intent (com.google.android.apps.maps) with target station GPS coordinates.\n3. Return to Charge_IN app.",
        "steps": [
            "1. Locate navigation map icon on Ongoing card / screen.",
            "2. Tap navigation map icon.",
            "3. Assert Google Maps navigation activity intent launches.",
            "4. Press device back to return to Charge_IN app."
        ],
        "prerequisites": ["Ongoing booking active."],
        "expected_result": "Navigation icon redirects to turn-by-turn route to charger in Google Maps.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Integration",
        "locators": "routePlanner, maps_intent",
        "remarks": "Third-party navigation integration check."
    },
    {
        "id": "HIST-011",
        "key": "hist_011",
        "name": "Cancelled Bookings List Rendering & Status Tags",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/charging_station_name (CancelledListFragment)",
        "description": "1. Tap 'Cancelled' tab on Charging History screen.\n2. Verify chronological list of cancelled bookings loads.\n3. Verify card attributes: Station Name (charging_station_name), Transaction Date (transaction_date), Transaction Time (transaction_time), and Amount (transaction_amount, e.g. '₹0.0').",
        "steps": [
            "1. On History screen, tap 'Cancelled' tab.",
            "2. Assert cancelled session cards are rendered in list.",
            "3. Assert each card displays charging_station_name.",
            "4. Assert transaction_date and transaction_time are visible.",
            "5. Assert transaction_amount displays zero fee ('₹0.0')."
        ],
        "prerequisites": ["User account with cancelled booking records (7310816868)."],
        "expected_result": "Cancelled bookings list displays all cancelled entries with accurate date, time, and zero amount.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "UI",
        "locators": "charging_station_name, transaction_date, transaction_time, transaction_amount",
        "remarks": "Cancelled booking list data verification."
    },
    {
        "id": "HIST-012",
        "key": "hist_012",
        "name": "Cancelled Booking Card Accordion Expansion & Metadata Audit",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/booking_id_val (CancelledDetails)",
        "description": "1. On Cancelled tab, tap a specific cancelled booking card.\n2. Verify card expands to reveal detailed metadata.\n3. Verify Booking ID, Connector sequence, Cancellation reason, and Refund/Zero charge status.",
        "steps": [
            "1. Tap first cancelled booking card in list.",
            "2. Assert card expands accordion view.",
            "3. Verify Booking ID, connector type, and cancellation details.",
            "4. Tap card again to verify accordion collapses cleanly."
        ],
        "prerequisites": ["Cancelled bookings present in list."],
        "expected_result": "Tapping cancelled booking reveals detailed cancellation record and collapses on second tap.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Functional",
        "locators": "charging_station_name, booking_id_val, charger_type_val",
        "remarks": "Accordion drilldown for cancelled bookings."
    },
    {
        "id": "HIST-013",
        "key": "hist_013",
        "name": "Cancelled Bookings Empty State Display",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/no_upcoming_booking (CancelledEmptyState)",
        "description": "1. For user with zero cancelled bookings, open Cancelled tab.\n2. Verify clean empty state graphic and user guidance message.",
        "steps": [
            "1. Select Cancelled tab on clean account.",
            "2. Assert empty state illustration is displayed.",
            "3. Assert no broken cards or infinite spinner states."
        ],
        "prerequisites": ["User with zero cancelled bookings."],
        "expected_result": "Clean empty state illustration displayed without errors.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "UI",
        "locators": "no_upcoming_booking",
        "remarks": "Defensive empty state check."
    },
    {
        "id": "HIST-014",
        "key": "hist_014",
        "name": "Completed Bookings Historical List & Summary Cards",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/charging_station_name (CompletedListFragment)",
        "description": "1. Tap 'Completed' tab on Charging History screen.\n2. Verify chronological list of completed charging sessions loads.\n3. Verify each card displays Station Name (charging_station_name), Date (transaction_date), Time (transaction_time), and Billed Amount (transaction_amount, e.g. '₹0.59', '₹2.36').",
        "steps": [
            "1. On History screen, tap 'Completed' tab.",
            "2. Assert completed session cards render in chronological order.",
            "3. Assert station name (e.g. 'PMI Testingg', 'M&M testing') is visible.",
            "4. Assert transaction date (e.g. 'Oct 28, 2026') and time are visible.",
            "5. Assert non-negative billed amount with rupee symbol is displayed."
        ],
        "prerequisites": ["User account with completed sessions (7310816868)."],
        "expected_result": "Completed bookings list displays all historical sessions with correct dates and amounts.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "UI",
        "locators": "charging_station_name, transaction_date, transaction_time, transaction_amount",
        "remarks": "Completed history list audit."
    },
    {
        "id": "HIST-015",
        "key": "hist_015",
        "name": "Completed Booking Accordion Expansion & Transaction Breakdown",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/generate_invoice_btn (CompletedAccordion)",
        "description": "1. On Completed tab, tap a completed session card.\n2. Verify card expands accordion view showing detailed transaction fields:\n   - Booking ID (booking_id_val, e.g. '505').\n   - Connector Type (charger_type_val, e.g. 'CCS (DC) GUN A').\n   - Start Time (start_time_val, e.g. '28-10-2026 07:27 PM').\n   - End Time (end_time_val, e.g. '28-10-2026 07:27 PM').\n   - Payment Status (payment_status_val, 'Paid').\n   - 'View Invoice' button (generate_invoice_btn).",
        "steps": [
            "1. Tap first completed card in list.",
            "2. Assert card expands accordion view.",
            "3. Assert booking_id_val is displayed.",
            "4. Assert charger_type_val is displayed.",
            "5. Assert start_time_val and end_time_val timestamps are visible.",
            "6. Assert payment_status_val is 'Paid'.",
            "7. Assert 'View Invoice' (generate_invoice_btn) button is rendered and clickable."
        ],
        "prerequisites": ["Completed bookings present in list."],
        "expected_result": "Tapping completed card expands transaction breakdown and surfaces 'View Invoice' button.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Functional",
        "locators": "booking_id_val, charger_type_val, start_time_val, end_time_val, payment_status_val, generate_invoice_btn",
        "remarks": "Accordion transaction drilldown verification."
    },
    {
        "id": "HIST-016",
        "key": "hist_016",
        "name": "View Invoice WebView Screen Launch & Action Bar Header",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/charging_invoice_webView (ChargingDetailsInvoiceActivity)",
        "description": "1. In expanded completed card, tap 'View Invoice' button (generate_invoice_btn).\n2. Verify ChargingDetailsInvoiceActivity launches.\n3. Verify screen title displays 'Invoice' (header_txt).\n4. Verify Back button (backBtn).\n5. Verify side download action icon (menu_icon).\n6. Verify PDF viewing container (charging_invoice_webView).",
        "steps": [
            "1. Tap 'View Invoice' (generate_invoice_btn) on completed booking card.",
            "2. Assert ChargingDetailsInvoiceActivity opens.",
            "3. Assert header_txt displays 'Invoice'.",
            "4. Assert backBtn is visible and clickable.",
            "5. Assert menu_icon is visible on top right.",
            "6. Assert charging_invoice_webView container is loaded."
        ],
        "prerequisites": ["Completed booking card expanded."],
        "expected_result": "Invoice viewer opens with header, back button, download icon, and PDF webview container.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "UI",
        "locators": "header_txt, backBtn, menu_icon, charging_invoice_webView",
        "remarks": "Invoice viewer UI verification."
    },
    {
        "id": "HIST-017",
        "key": "hist_017",
        "name": "Invoice PDF Download via Android DownloadManager",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/menu_icon (Android DownloadManager)",
        "description": "1. On Invoice viewer screen, tap download icon (menu_icon).\n2. Verify app triggers Android DownloadManager request for PDF invoice.\n3. Verify downloaded .pdf file is saved in device Downloads directory with valid MIME type and non-zero byte size.",
        "steps": [
            "1. On Invoice viewer screen, tap download icon (menu_icon).",
            "2. Observe DownloadManager broadcast receiver / notification.",
            "3. Inspect device storage /sdcard/Download/ for generated invoice PDF.",
            "4. Assert downloaded file exists and has valid PDF magic header (%PDF)."
        ],
        "prerequisites": ["Invoice viewer screen displayed with valid invoice URI."],
        "expected_result": "Download button triggers Android DownloadManager and saves valid PDF invoice file.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Functional",
        "locators": "menu_icon, download_manager",
        "remarks": "Invoice download lifecycle and filesystem verification."
    },
    {
        "id": "HIST-018",
        "key": "hist_018",
        "name": "PDF Invoice URL Security Testing (IDOR, TLS & Scheme Validation)",
        "module": "History",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/charging_invoice_webView (Security Audit)",
        "description": "1. Security Audit: Inspect PDF Invoice URL parameters.\n2. IDOR Testing: Verify tampering booking_id parameter in invoice request rejects unauthorized access and does not expose another tenant's billing details.\n3. TLS Verification: Verify invoice endpoint enforces HTTPS encrypted transport.\n4. Scheme Validation: Verify app validates HTTP/HTTPS URI scheme before passing to DownloadManager to prevent java.lang.IllegalArgumentException crashes when backend returns error strings.",
        "steps": [
            "1. Intercept invoice PDF generation API endpoint.",
            "2. Test modifying booking ID parameter to foreign session ID (IDOR check).",
            "3. Assert server returns 401/403 Forbidden preventing unauthorized access.",
            "4. Verify URL scheme strictly uses HTTPS.",
            "5. Assert app gracefully handles non-URI error responses ('Something went wrong') without crashing DownloadManager."
        ],
        "prerequisites": ["Invoice API endpoint accessible."],
        "expected_result": "Invoice URL is protected against IDOR, enforces HTTPS TLS, and handles non-HTTP error strings safely.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Security",
        "locators": "charging_invoice_webView, menu_icon, DownloadManager",
        "remarks": "Critical security and crash prevention audit."
    },
    {
        "id": "HIST-019",
        "key": "hist_019",
        "name": "Network Interruption & Offline Resilience in History Module",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/bookStatustabs (OfflineResilience)",
        "description": "1. Disable device network (WiFi/Cellular) while on History screen.\n2. Attempt switching tabs or pulling to refresh.\n3. Verify app displays clean offline advisory banner instead of unhandled exceptions or ANR crashes.",
        "steps": [
            "1. Disconnect device network connection.",
            "2. Tap 'Completed' tab or refresh button.",
            "3. Assert app handles offline status gracefully with user-friendly retry prompt.",
            "4. Re-enable network and assert data refreshes successfully."
        ],
        "prerequisites": ["User on History screen."],
        "expected_result": "App gracefully handles network drops without freezing or crashing.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Resiliency",
        "locators": "refresh, no_internet_banner",
        "remarks": "Network edge case resilience testing."
    },
    {
        "id": "HIST-020",
        "key": "hist_020",
        "name": "Booking Time Stamp Formatting Audit (Redundant PM Suffix Detection)",
        "module": "History",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/transaction_time (FormattingAudit)",
        "description": "1. Inspect transaction_time and booking_time strings across Ongoing, Cancelled, and Completed cards.\n2. Audit for redundant 12-hour / 24-hour formatting bug (e.g. '16:51 PM', '19:27 PM', '18:12 PM').\n3. Assert time strings adhere to standard 12-hour ('07:27 PM') or 24-hour ('19:27') without duplicate period markers.",
        "steps": [
            "1. Query transaction_time on all visible history cards.",
            "2. Apply regex ^(?:[01]\\d|2[0-3]):[0-5]\\d\\s*(?:AM|PM)$ to detect 24h+PM format defect.",
            "3. Log defect report if hour > 12 is paired with AM/PM.",
            "4. Verify date format consistency across cards."
        ],
        "prerequisites": ["History cards displayed in list."],
        "expected_result": "Timestamps use valid consistent format without redundant 'PM' appended to 24-hour times.",
        "actual_result": "Standing by for pre-production run.",
        "status": "READY",
        "duration": "--",
        "phase": "History",
        "platform": "Android",
        "type": "Data Formatting",
        "locators": "booking_time, transaction_time",
        "remarks": "Formatting defect detection test."
    }
]


SIGNUP_TESTS: List[Dict[str, Any]] = [
    {
        "id": "SGN-001",
        "key": "sgn_001",
        "name": "User Registration with OTP and Set PIN",
        "module": "Sign Up & Registration",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up from Login screen.\n2. Fill valid registration inputs.\n3. Tap Register.\n4. Select Set PIN Now and enter 4-digit PIN twice.\n5. Complete OTP verification and confirm Home screen active.",
        "steps": ["Open Sign Up", "Enter inputs", "Tap Register", "Configure 4-digit PIN", "Verify OTP and Home screen"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Registration completes and Home screen is active.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "loginID_edtxt, signup_txt, continueButton, pinSelect, edt_1Txt",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-002",
        "key": "sgn_002",
        "name": "Login with Registered Mobile and Configured PIN",
        "module": "Sign Up & Registration",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Launch app on Login screen.\n2. Enter registered mobile number.\n3. Enter configured 4-digit PIN.\n4. Assert user successfully authenticates to Home screen.",
        "steps": ["Enter mobile", "Tap Login", "Enter PIN", "Verify Home screen"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "User logs in successfully with PIN.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-003",
        "key": "sgn_003",
        "name": "CMS Test Account Lifecycle Deletion",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Access portal user management.\n2. Query test user mobile.\n3. Delete user record to restore clean state for re-runs.",
        "steps": ["Query test mobile in CMS", "Execute delete", "Assert record removed"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Test user record successfully deleted from database.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "CMS API / User Delete",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-004",
        "key": "sgn_004",
        "name": "User Registration with Don't Set PIN Now (Set Later)",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Fill valid details and tap Register.\n3. Select Don't Set PIN Now.\n4. Verify progression directly to OTP verification.",
        "steps": ["Open Sign Up", "Enter details", "Tap Register", "Select Don't Set PIN Now", "Assert OTP screen appears"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "User advances to OTP verification without PIN setup.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "signup_txt, continueButton, otpSelect",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-005",
        "key": "sgn_005",
        "name": "Login using Mobile and OTP Verification",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Enter mobile without PIN.\n2. Tap Login.\n3. Complete OTP verification.\n4. Assert Home screen reached.",
        "steps": ["Enter mobile", "Tap Login", "Verify OTP prompt", "Complete OTP", "Verify Home screen"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "User successfully logs in via OTP without PIN.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "loginID_edtxt, login_btn, otpSelect",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-006",
        "key": "sgn_006",
        "name": "CMS OTP User Lifecycle Deletion",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Access portal user management.\n2. Query OTP test mobile.\n3. Delete record.",
        "steps": ["Query mobile in CMS", "Delete record", "Confirm removal"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "OTP test user record removed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "CMS API",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-007",
        "key": "sgn_007",
        "name": "Registration with Short Mobile Number (<10 Digits)",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter short mobile number (e.g. 98765).\n3. Tap Register.\n4. Assert validation error appears and user stays on Registration.",
        "steps": ["Enter 5-digit mobile", "Tap Register", "Assert error dialog / message", "Assert still on Registration"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Rejection message displayed and registration blocked.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText, continueButton, message",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-008",
        "key": "sgn_008",
        "name": "Registration with Long Mobile Number (>10 Digits)",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter 14-digit mobile number.\n3. Assert input is truncated to 10 digits or rejected upon Register.",
        "steps": ["Enter 14-digit mobile", "Verify field length <= 10 or error on submit"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Long mobile input restricted to 10 digits or rejected.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText, continueButton",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-009",
        "key": "sgn_009",
        "name": "Registration with Blank Mobile Number",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Leave mobile field blank.\n3. Tap Register.\n4. Assert 'Mobile number is required' validation.",
        "steps": ["Leave mobile empty", "Tap Register", "Assert validation message"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Validation error displayed for blank mobile number.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText, continueButton, message",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-010",
        "key": "sgn_010",
        "name": "Registration with Alphanumeric Mobile Number",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter alphanumeric characters in mobile field.\n3. Assert non-numeric characters blocked or rejected.",
        "steps": ["Enter alphanumeric string", "Verify non-numeric input blocked or rejected"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Non-numeric characters blocked from mobile field.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-011",
        "key": "sgn_011",
        "name": "Registration with Mobile Containing Middle Whitespace",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter mobile with middle space (98765 43210).\n3. Assert space is sanitized or input rejected.",
        "steps": ["Enter mobile with middle space", "Assert space stripped or rejected"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Mobile number sanitized or rejected.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-012",
        "key": "sgn_012",
        "name": "Registration with Mobile Containing Trailing Whitespace",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter mobile with trailing space.\n3. Assert auto-trimmed.",
        "steps": ["Enter mobile with trailing space", "Assert auto-trimmed"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Trailing space automatically trimmed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-013",
        "key": "sgn_013",
        "name": "Registration with Mobile Containing Leading Whitespace",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter mobile with leading space.\n3. Assert auto-trimmed.",
        "steps": ["Enter mobile with leading space", "Assert auto-trimmed"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Leading space automatically trimmed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-014",
        "key": "sgn_014",
        "name": "Registration with Blank Name",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Leave Name field blank.\n3. Enter valid mobile.\n4. Tap Register.\n5. Assert 'Name is required' error.",
        "steps": ["Leave Name empty", "Enter valid mobile", "Tap Register", "Assert validation error"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Name is required validation displayed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText, enterMobileNumberEditText, continueButton",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-015",
        "key": "sgn_015",
        "name": "Registration with Single Character Name",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter single character name ('A').\n3. Tap Register.\n4. Assert min-length validation.",
        "steps": ["Enter single character name", "Tap Register", "Assert validation error"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Minimum length validation triggered.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText, continueButton",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-016",
        "key": "sgn_016",
        "name": "Registration with Name Exceeding 20 Characters",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter name > 20 characters.\n3. Assert truncated or error.",
        "steps": ["Enter >20 char name", "Assert length capped at 20 or rejected"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Max length restriction enforced.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-017",
        "key": "sgn_017",
        "name": "Registration with Numeric Name",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter numeric digits in Name field.\n3. Tap Register.\n4. Assert non-numeric validation error.",
        "steps": ["Enter numeric name", "Tap Register", "Assert error dialog"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Numeric name rejected.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText, continueButton",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-018",
        "key": "sgn_018",
        "name": "Registration with Alphanumeric Name",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter alphanumeric name ('Amit123').\n3. Tap Register.\n4. Assert special/alphanumeric rejected.",
        "steps": ["Enter alphanumeric name", "Tap Register", "Assert error dialog"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Alphanumeric name rejected.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText, continueButton",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-019",
        "key": "sgn_019",
        "name": "Registration with Valid Name Containing Middle Whitespace",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter 'Amit Kumar'.\n3. Assert valid space in name accepted.",
        "steps": ["Enter 'Amit Kumar'", "Verify accepted"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Name with space accepted.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-020",
        "key": "sgn_020",
        "name": "Registration with Name Containing Leading Whitespace",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter name with leading space.\n3. Assert trimmed.",
        "steps": ["Enter name with leading space", "Verify trimmed"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Leading space trimmed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-021",
        "key": "sgn_021",
        "name": "Registration with Name Containing Trailing Whitespace",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter name with trailing space.\n3. Assert trimmed.",
        "steps": ["Enter name with trailing space", "Verify trimmed"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Trailing space trimmed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-022",
        "key": "sgn_022",
        "name": "Registration with Full Compound Name with Spaces",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter full compound name ('Amit Kumar Sheoran').\n3. Assert accepted.",
        "steps": ["Enter compound name", "Verify accepted"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Compound name accepted.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-023",
        "key": "sgn_023",
        "name": "Registration Without Accepting Terms & Conditions",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Fill inputs but leave Terms checkbox unchecked.\n3. Tap Register.\n4. Assert agreement required error.",
        "steps": ["Leave Terms unchecked", "Tap Register", "Assert validation error"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Terms & Conditions acceptance required.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "checkBox, continueButton, message",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-024",
        "key": "sgn_024",
        "name": "Rapid Multi-Click Debouncing on Register Button",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Fill valid inputs.\n3. Tap Register 4 times rapidly.\n4. Assert only 1 submission request dispatched.",
        "steps": ["Tap Register rapidly 4 times", "Verify no duplicate request / crash"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Debouncing prevents duplicate registrations.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "continueButton",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-025",
        "key": "sgn_025",
        "name": "Name Field Placeholder and Hint Verification",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Read hint / placeholder on Name field.\n3. Assert matches 'Enter your Name'.",
        "steps": ["Inspect Name hint attribute", "Assert matches expected"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Placeholder displays 'Enter your Name'.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "appCompatEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-026",
        "key": "sgn_026",
        "name": "Mobile Field Placeholder and Hint Verification",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Read hint / placeholder on Mobile field.\n3. Assert matches 'Enter mobile number'.",
        "steps": ["Inspect Mobile hint attribute", "Assert matches expected"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Placeholder displays 'Enter mobile number'.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "enterMobileNumberEditText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-027",
        "key": "sgn_027",
        "name": "Register Button Text Verification",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Read text on action button.\n3. Assert equals 'Register' or 'Continue'.",
        "steps": ["Inspect button text", "Assert equals 'Register'"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Button text is verified.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "continueButton",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-028",
        "key": "sgn_028",
        "name": "Terms & Conditions Consent Label Text Verification",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Read consent label.\n3. Assert contains privacy policy, terms & conditions.",
        "steps": ["Inspect agreement text", "Assert contains terms keywords"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Consent text verified.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "checkBoxText",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-029",
        "key": "sgn_029",
        "name": "Registration Screen Page Title Verification",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Read toolbar title.\n3. Assert matches 'Registration' or 'Sign Up'.",
        "steps": ["Inspect toolbar title", "Assert matches 'Registration'"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Screen title verified.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "toolbarTitle",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-030",
        "key": "sgn_030",
        "name": "Privacy Policy Webview Navigation Verification",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Tap Privacy Policy link.\n3. Assert Privacy Policy page opens.",
        "steps": ["Tap Privacy Policy link", "Assert webview / page displays", "Tap back"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Privacy Policy page opened successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "privacyPolicyLink",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-031",
        "key": "sgn_031",
        "name": "Terms & Conditions Webview Navigation Verification",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Tap Terms & Conditions link.\n3. Assert Terms page opens.",
        "steps": ["Tap Terms link", "Assert terms page displays", "Tap back"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Terms & Conditions page opened successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "termsLink",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-032",
        "key": "sgn_032",
        "name": "Policy Documentation Direct Link Verification",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Assert Policy and Agreement links are clickable.",
        "steps": ["Assert link elements enabled and clickable"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Policy links accessible.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "privacyPolicyLink, termsLink",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-033",
        "key": "sgn_033",
        "name": "Registration Back Toolbar Button Returns to Login Screen",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Tap toolbar Back button.\n3. Assert app returns to Login screen.",
        "steps": ["Tap Back button", "Assert Login screen elements visible"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Back button navigates to Login.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "backToolBarButton, loginID_edtxt",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-034",
        "key": "sgn_034",
        "name": "Duplicate Email Validation with Don't Set PIN Now",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter existing registered email.\n3. Select Don't Set PIN Now.\n4. Assert 'EmailId already exist' error.",
        "steps": ["Enter existing email", "Tap Register", "Assert duplicate email error"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Duplicate email error displayed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "emailCompatEditText, message",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-035",
        "key": "sgn_035",
        "name": "Duplicate Email Validation with Set PIN Now",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Enter existing registered email.\n3. Select Set PIN Now.\n4. Assert 'EmailId already exist' error.",
        "steps": ["Enter existing email", "Select Set PIN Now", "Assert duplicate email error"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Duplicate email error displayed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "emailCompatEditText, message",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-036",
        "key": "sgn_036",
        "name": "Registration with PIN Set but OTP Verification Abandoned",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Enter PIN.\n2. On OTP prompt, abandon or timeout.\n3. Assert graceful cancellation.",
        "steps": ["Enter PIN", "Wait on OTP", "Cancel / timeout"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Registration safely paused / abandoned.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "otpSelect, backBtn",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-037",
        "key": "sgn_037",
        "name": "Corporate Account Type Selection Verification",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Open Sign Up.\n2. Toggle account type radio to Corporate.\n3. Assert Corporate mode selected.",
        "steps": ["Select Corporate radio", "Assert Corporate mode active"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Corporate registration mode enabled.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "radioButtonCorporate",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-038",
        "key": "sgn_038",
        "name": "Registration Flow with Immediate Vehicle Onboarding Prompt",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Complete registration.\n2. Assert immediate prompt to add vehicle details.",
        "steps": ["Complete registration", "Assert Add Vehicle modal opens"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Vehicle onboarding prompt displayed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "addVehicleDialog",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-039",
        "key": "sgn_039",
        "name": "Login Verification Following Vehicle Prompt Registration",
        "module": "Sign Up & Registration",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Authenticate registered vehicle user.\n2. Assert vehicles listed under user profile.",
        "steps": ["Login", "Navigate to Manage Vehicles", "Assert vehicle registered"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Vehicle displayed under profile.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "manageVehiclesBtn",
        "remarks": "User Registration test ported from legacy Java suite."
    },
    {
        "id": "SGN-040",
        "key": "sgn_040",
        "name": "CMS Cleanup of Vehicle Onboarded Test User",
        "module": "Sign Up & Registration",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/signup_txt (SignUpActivity)",
        "description": "1. Delete vehicle user from portal to restore test bed.",
        "steps": ["Delete user in CMS", "Confirm vehicle and user purged"],
        "prerequisites": ["User on Login or Sign Up screen."],
        "expected_result": "Test data cleaned up.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sign Up",
        "platform": "Android",
        "type": "Registration",
        "locators": "CMS API",
        "remarks": "User Registration test ported from legacy Java suite."
    },
]


PROFILE_EXTRA_TESTS: List[Dict[str, Any]] = [
    {
        "id": "PRF-009",
        "key": "prf_009",
        "name": "Profile Screen Re-authentication and Session Check",
        "module": "Profile & Settings",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. Authenticate user.\n2. Navigate to More -> Edit Profile.\n3. Assert active session loads profile data.",
        "steps": ["Login", "Navigate to Edit Profile", "Verify profile session"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Profile screen loads with active user session.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Profile",
        "locators": "user_edit_txt, header_txt",
        "remarks": "Edit Profile test ported from legacy Java suite."
    },
    {
        "id": "PRF-010",
        "key": "prf_010",
        "name": "Pre-filled Data Integrity Across Navigation",
        "module": "Profile & Settings",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. Open Edit Profile.\n2. Verify pre-filled Name and Mobile number match account.\n3. Navigate back and re-enter to assert persistence.",
        "steps": ["Open Edit Profile", "Verify Name and Mobile", "Re-enter and assert match"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Pre-filled data persists across screen navigations.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Profile",
        "locators": "name_edtxt, mobile_edtxt",
        "remarks": "Edit Profile test ported from legacy Java suite."
    },
    {
        "id": "PRF-011",
        "key": "prf_011",
        "name": "Full Form Element Existence and Accessibility Audit",
        "module": "Profile & Settings",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. Open Edit Profile.\n2. Audit presence of Name, Email, Mobile, Address, State, City, Zip, and Save buttons.",
        "steps": ["Inspect all fields", "Verify labels and inputs visible"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "All profile form elements are present and accessible.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Profile",
        "locators": "name_edtxt, email_edtxt, mobile_edtxt, update_profile",
        "remarks": "Edit Profile test ported from legacy Java suite."
    },
    {
        "id": "PRF-012",
        "key": "prf_012",
        "name": "Secondary Name Field Boundary and Character Restriction",
        "module": "Profile & Settings",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. Open Edit Profile.\n2. Enter name with special characters and boundary lengths.\n3. Assert field enforces character rules.",
        "steps": ["Enter boundary name", "Verify sanitization"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Name field enforces validation rules.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Profile",
        "locators": "name_edtxt",
        "remarks": "Edit Profile test ported from legacy Java suite."
    },
    {
        "id": "PRF-013",
        "key": "prf_013",
        "name": "Secondary Email Input Validation and Sanitization",
        "module": "Profile & Settings",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. Open Edit Profile.\n2. Enter invalid email formats.\n3. Assert validation rejects invalid domains.",
        "steps": ["Enter invalid email", "Tap Update", "Assert rejection message"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Invalid email format rejected.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Profile",
        "locators": "email_edtxt, message",
        "remarks": "Edit Profile test ported from legacy Java suite."
    },
    {
        "id": "PRF-014",
        "key": "prf_014",
        "name": "Profile Update Confirmation and Toast Message Verification",
        "module": "Profile & Settings",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. Update profile details.\n2. Tap Update Profile.\n3. Assert confirmation message displayed.",
        "steps": ["Edit profile details", "Tap Update Profile", "Assert confirmation message"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Confirmation alert / toast displayed.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Profile",
        "locators": "update_profile, message",
        "remarks": "Edit Profile test ported from legacy Java suite."
    },
    {
        "id": "PRF-015",
        "key": "prf_015",
        "name": "Secondary Business Profile and Tax ID Verification",
        "module": "Profile & Settings",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/user_edit_txt (EditProfileActivity)",
        "description": "1. Navigate to Business tab on Edit Profile.\n2. Enter GST identification number.\n3. Assert GST format validation.",
        "steps": ["Open Business tab", "Enter GST", "Verify validation"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Business profile and GST validation enforced.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Profile",
        "platform": "Android",
        "type": "Profile",
        "locators": "bussiness_profile_btn, gst_edtxt",
        "remarks": "Edit Profile test ported from legacy Java suite."
    },
]


SETTINGS_TESTS: List[Dict[str, Any]] = [
    {
        "id": "SET-001",
        "key": "set_001",
        "name": "Login and Open Application Settings Screen",
        "module": "Profile & Settings",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/header_txt (SettingsActivity)",
        "description": "1. Launch app and log in.\n2. Navigate to More / Settings.\n3. Assert Settings screen loads with categories.",
        "steps": ["Open Login", "Authenticate", "Navigate to Settings", "Verify categories visible"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Settings screen loaded successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings",
        "platform": "Android",
        "type": "Settings",
        "locators": "header_txt, charging_station_visibility_constly",
        "remarks": "Settings test ported from legacy Java suite."
    },
    {
        "id": "SET-002",
        "key": "set_002",
        "name": "Charging Station Visibility Preference and Captive Toggle",
        "module": "Profile & Settings",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/header_txt (SettingsActivity)",
        "description": "1. Open Settings.\n2. Tap Charging Station Visibility.\n3. Toggle Captive station switch.\n4. Verify switch state persists.",
        "steps": ["Tap Station Visibility", "Toggle captive switch", "Verify state"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Station visibility switch toggled successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings",
        "platform": "Android",
        "type": "Settings",
        "locators": "charging_station_visibility_constly, captive_station_switch",
        "remarks": "Settings test ported from legacy Java suite."
    },
    {
        "id": "SET-003",
        "key": "set_003",
        "name": "Notification Preferences and Alert Toggle Configuration",
        "module": "Profile & Settings",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/header_txt (SettingsActivity)",
        "description": "1. Open Settings.\n2. Tap Notification Settings.\n3. Toggle notification alert switches.\n4. Assert state updated.",
        "steps": ["Tap Notification Settings", "Toggle notification switch", "Verify state"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Notification preferences updated.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings",
        "platform": "Android",
        "type": "Settings",
        "locators": "notification_setting_constly, switch_notification",
        "remarks": "Settings test ported from legacy Java suite."
    },
    {
        "id": "SET-004",
        "key": "set_004",
        "name": "Language Preference Menu Navigation and Options Audit",
        "module": "Profile & Settings",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/header_txt (SettingsActivity)",
        "description": "1. Open Settings.\n2. Tap Language Settings.\n3. Audit available language options (English, Hindi, Arabic).",
        "steps": ["Tap Language Settings", "Inspect language options", "Assert English visible"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Language options displayed correctly.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings",
        "platform": "Android",
        "type": "Settings",
        "locators": "language_setting_constly, englishLayout",
        "remarks": "Settings test ported from legacy Java suite."
    },
    {
        "id": "SET-005",
        "key": "set_005",
        "name": "Location Preference and Radius Selection Configuration",
        "module": "Profile & Settings",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/header_txt (SettingsActivity)",
        "description": "1. Open Settings.\n2. Tap Location Preference.\n3. Verify GPS radius and distance unit preferences.",
        "steps": ["Tap Location Preference", "Inspect radius options", "Assert settings saved"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Location preferences verified.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings",
        "platform": "Android",
        "type": "Settings",
        "locators": "location_preference_constly",
        "remarks": "Settings test ported from legacy Java suite."
    },
    {
        "id": "SET-006",
        "key": "set_006",
        "name": "Localization Verification for Hindi Language Selection",
        "module": "Profile & Settings",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/header_txt (SettingsActivity)",
        "description": "1. Open Language Settings.\n2. Select Hindi language.\n3. Assert UI headers update to Hindi.\n4. Revert to English.",
        "steps": ["Select Hindi", "Assert Hindi text", "Revert to English"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Hindi localization applied successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings",
        "platform": "Android",
        "type": "Settings",
        "locators": "hindiLayout, englishLayout",
        "remarks": "Settings test ported from legacy Java suite."
    },
    {
        "id": "SET-007",
        "key": "set_007",
        "name": "International Language Selection and Reset to English",
        "module": "Profile & Settings",
        "priority": "P2",
        "associated_api": "com.mahendra.chargin:id/header_txt (SettingsActivity)",
        "description": "1. Open Language Settings.\n2. Select Arabic language if present.\n3. Verify RTL/text.\n4. Revert to English.",
        "steps": ["Select Arabic", "Verify locale update", "Revert to English"],
        "prerequisites": ["User logged in on Home or More screen."],
        "expected_result": "Language switch and reset verified.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings",
        "platform": "Android",
        "type": "Settings",
        "locators": "arabicLayout, englishLayout",
        "remarks": "Settings test ported from legacy Java suite."
    },
]

CHARGEIN_ANDROID_TESTS = SIGNUP_TESTS + LOGIN_TESTS + PROFILE_TESTS + PROFILE_EXTRA_TESTS + SETTINGS_TESTS + HISTORY_BOOKING_TESTS + MANAGE_VEHICLES_TESTS + CHANGE_PIN_TESTS + LEGAL_DOCUMENTS_TESTS + SAVED_ROUTES_TESTS + CHARGEIN_PHASE3_TESTS

# =====================================================================
# Login (41 extra), Scan QR (87), Map Station (135) for Charge_IN Android
# =====================================================================
LOGIN_EXTRA_TESTS = [
    {
        "id": "LOG-007",
        "key": "log_007",
        "name": "Loginfunctionality",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLogin)",
        "description": "Automated test case for Loginfunctionality in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginfunctionality under TestLogin.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginfunctionality completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLogin in test_login_auth.py"
    },
    {
        "id": "LOG-008",
        "key": "log_008",
        "name": "Addnewvehiclelogin Tcmv001",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLogin)",
        "description": "Automated test case for Addnewvehiclelogin Tcmv001 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Addnewvehiclelogin Tcmv001 under TestLogin.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Addnewvehiclelogin Tcmv001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLogin in test_login_auth.py"
    },
    {
        "id": "LOG-009",
        "key": "log_009",
        "name": "Signupwithotpandpinforpaymentgatewaycharging Tccwpgu01",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Signupwithotpandpinforpaymentgatewaycharging Tccwpgu01 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Signupwithotpandpinforpaymentgatewaycharging Tccwpgu01 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Signupwithotpandpinforpaymentgatewaycharging Tccwpgu01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-010",
        "key": "log_010",
        "name": "Addvehicletest Tccwpgu02",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Addvehicletest Tccwpgu02 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Addvehicletest Tccwpgu02 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Addvehicletest Tccwpgu02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-011",
        "key": "log_011",
        "name": "Amountbasedchargingwithpaymentgateway Tccwpgu03",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Amountbasedchargingwithpaymentgateway Tccwpgu03 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Amountbasedchargingwithpaymentgateway Tccwpgu03 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Amountbasedchargingwithpaymentgateway Tccwpgu03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-012",
        "key": "log_012",
        "name": "Amountbasedcharginginvoice Tccwpgu04",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Amountbasedcharginginvoice Tccwpgu04 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Amountbasedcharginginvoice Tccwpgu04 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Amountbasedcharginginvoice Tccwpgu04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-013",
        "key": "log_013",
        "name": "Timebasedchargingwithpaymentgateway Tccwpgu05",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Timebasedchargingwithpaymentgateway Tccwpgu05 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Timebasedchargingwithpaymentgateway Tccwpgu05 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Timebasedchargingwithpaymentgateway Tccwpgu05 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-014",
        "key": "log_014",
        "name": "Timebasedcharginginvoice Tccwpgu06",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Timebasedcharginginvoice Tccwpgu06 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Timebasedcharginginvoice Tccwpgu06 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Timebasedcharginginvoice Tccwpgu06 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-015",
        "key": "log_015",
        "name": "Socbasedchargingwithpaymentgateway Tccwpgu07",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Socbasedchargingwithpaymentgateway Tccwpgu07 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Socbasedchargingwithpaymentgateway Tccwpgu07 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Socbasedchargingwithpaymentgateway Tccwpgu07 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-016",
        "key": "log_016",
        "name": "Socbasedcharginginvoice Tccwpgu08",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Socbasedcharginginvoice Tccwpgu08 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Socbasedcharginginvoice Tccwpgu08 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Socbasedcharginginvoice Tccwpgu08 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-017",
        "key": "log_017",
        "name": "Unitbasedchargingwithpaymentgateway Tccwpgu09",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Unitbasedchargingwithpaymentgateway Tccwpgu09 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Unitbasedchargingwithpaymentgateway Tccwpgu09 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Unitbasedchargingwithpaymentgateway Tccwpgu09 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-018",
        "key": "log_018",
        "name": "Unitbasedcharginginvoice Tccwpgu10",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithPaymentGateway)",
        "description": "Automated test case for Unitbasedcharginginvoice Tccwpgu10 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Unitbasedcharginginvoice Tccwpgu10 under TestLoginAndChargeWithPaymentGateway.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Unitbasedcharginginvoice Tccwpgu10 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithPaymentGateway in test_login_auth.py"
    },
    {
        "id": "LOG-019",
        "key": "log_019",
        "name": "Loginforchargingwithwallet Tcct01",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Loginforchargingwithwallet Tcct01 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginforchargingwithwallet Tcct01 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginforchargingwithwallet Tcct01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-020",
        "key": "log_020",
        "name": "Amountbasedchargingwithwallet Tcct02",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Amountbasedchargingwithwallet Tcct02 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Amountbasedchargingwithwallet Tcct02 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Amountbasedchargingwithwallet Tcct02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-021",
        "key": "log_021",
        "name": "Amountbasedcharginginvoice Tcct03",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Amountbasedcharginginvoice Tcct03 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Amountbasedcharginginvoice Tcct03 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Amountbasedcharginginvoice Tcct03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-022",
        "key": "log_022",
        "name": "Timebasedchargingwithwallet Tcct04",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Timebasedchargingwithwallet Tcct04 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Timebasedchargingwithwallet Tcct04 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Timebasedchargingwithwallet Tcct04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-023",
        "key": "log_023",
        "name": "Timebasedcharginginvoice Tcct05",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Timebasedcharginginvoice Tcct05 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Timebasedcharginginvoice Tcct05 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Timebasedcharginginvoice Tcct05 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-024",
        "key": "log_024",
        "name": "Socbasedchargingwithwallet Tcct006",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Socbasedchargingwithwallet Tcct006 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Socbasedchargingwithwallet Tcct006 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Socbasedchargingwithwallet Tcct006 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-025",
        "key": "log_025",
        "name": "Socbasedcharginginvoice Tcct07",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Socbasedcharginginvoice Tcct07 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Socbasedcharginginvoice Tcct07 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Socbasedcharginginvoice Tcct07 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-026",
        "key": "log_026",
        "name": "Unitbasedchargingwithwallet Tcct008",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Unitbasedchargingwithwallet Tcct008 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Unitbasedchargingwithwallet Tcct008 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Unitbasedchargingwithwallet Tcct008 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-027",
        "key": "log_027",
        "name": "Unitbasedcharginginvoice Tcct09",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Unitbasedcharginginvoice Tcct09 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Unitbasedcharginginvoice Tcct09 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Unitbasedcharginginvoice Tcct09 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-028",
        "key": "log_028",
        "name": "Unitwalletchargingwithpendingpayment Tcct10",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Unitwalletchargingwithpendingpayment Tcct10 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Unitwalletchargingwithpendingpayment Tcct10 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Unitwalletchargingwithpendingpayment Tcct10 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-029",
        "key": "log_029",
        "name": "Unitwalletchargingwithpendingpaymentnextchargingsession Tcct11",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginAndChargeWithWallet)",
        "description": "Automated test case for Unitwalletchargingwithpendingpaymentnextchargingsession Tcct11 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Unitwalletchargingwithpendingpaymentnextchargingsession Tcct11 under TestLoginAndChargeWithWallet.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Unitwalletchargingwithpendingpaymentnextchargingsession Tcct11 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginAndChargeWithWallet in test_login_auth.py"
    },
    {
        "id": "LOG-030",
        "key": "log_030",
        "name": "Loginpermissiondontallow Tclp001",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginSecurityTest)",
        "description": "Automated test case for Loginpermissiondontallow Tclp001 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginpermissiondontallow Tclp001 under TestLoginSecurityTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginpermissiondontallow Tclp001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginSecurityTest in test_login_auth.py"
    },
    {
        "id": "LOG-031",
        "key": "log_031",
        "name": "Loginsecuritywithwrongpin1 Tclps01",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginSecurityTest)",
        "description": "Automated test case for Loginsecuritywithwrongpin1 Tclps01 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginsecuritywithwrongpin1 Tclps01 under TestLoginSecurityTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginsecuritywithwrongpin1 Tclps01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginSecurityTest in test_login_auth.py"
    },
    {
        "id": "LOG-032",
        "key": "log_032",
        "name": "Loginsecuritywithwrongpin2 Tclps02",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginSecurityTest)",
        "description": "Automated test case for Loginsecuritywithwrongpin2 Tclps02 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginsecuritywithwrongpin2 Tclps02 under TestLoginSecurityTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginsecuritywithwrongpin2 Tclps02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginSecurityTest in test_login_auth.py"
    },
    {
        "id": "LOG-033",
        "key": "log_033",
        "name": "Loginsecuritywithwrongpin3 Tclps03",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginSecurityTest)",
        "description": "Automated test case for Loginsecuritywithwrongpin3 Tclps03 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginsecuritywithwrongpin3 Tclps03 under TestLoginSecurityTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginsecuritywithwrongpin3 Tclps03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginSecurityTest in test_login_auth.py"
    },
    {
        "id": "LOG-034",
        "key": "log_034",
        "name": "Loginsecuritywithwrongpin4 Tclps04",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginSecurityTest)",
        "description": "Automated test case for Loginsecuritywithwrongpin4 Tclps04 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginsecuritywithwrongpin4 Tclps04 under TestLoginSecurityTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginsecuritywithwrongpin4 Tclps04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginSecurityTest in test_login_auth.py"
    },
    {
        "id": "LOG-035",
        "key": "log_035",
        "name": "Loginsecuritywithwrongpin5 Tclps05",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginSecurityTest)",
        "description": "Automated test case for Loginsecuritywithwrongpin5 Tclps05 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginsecuritywithwrongpin5 Tclps05 under TestLoginSecurityTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginsecuritywithwrongpin5 Tclps05 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginSecurityTest in test_login_auth.py"
    },
    {
        "id": "LOG-036",
        "key": "log_036",
        "name": "Loginsecuritywithwrongpin6 Tclps06",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginSecurityTest)",
        "description": "Automated test case for Loginsecuritywithwrongpin6 Tclps06 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginsecuritywithwrongpin6 Tclps06 under TestLoginSecurityTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginsecuritywithwrongpin6 Tclps06 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginSecurityTest in test_login_auth.py"
    },
    {
        "id": "LOG-037",
        "key": "log_037",
        "name": "Loginwithvalidcredentials Tclp001",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginwithvalidcredentials Tclp001 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginwithvalidcredentials Tclp001 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginwithvalidcredentials Tclp001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-038",
        "key": "log_038",
        "name": "Blankmobilelogin Tclp002",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Blankmobilelogin Tclp002 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Blankmobilelogin Tclp002 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Blankmobilelogin Tclp002 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-039",
        "key": "log_039",
        "name": "Loginpermissiondontallow Tclp003",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginpermissiondontallow Tclp003 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginpermissiondontallow Tclp003 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginpermissiondontallow Tclp003 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-040",
        "key": "log_040",
        "name": "Loginunregistereduser Tclp004",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginunregistereduser Tclp004 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginunregistereduser Tclp004 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginunregistereduser Tclp004 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-041",
        "key": "log_041",
        "name": "Loginwithwrongpin1 Tclp005",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginwithwrongpin1 Tclp005 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginwithwrongpin1 Tclp005 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginwithwrongpin1 Tclp005 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-042",
        "key": "log_042",
        "name": "Loginwithwrongpin2 Tclp006",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginwithwrongpin2 Tclp006 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginwithwrongpin2 Tclp006 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginwithwrongpin2 Tclp006 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-043",
        "key": "log_043",
        "name": "Loginwithwrongpin3 Tclp007",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginwithwrongpin3 Tclp007 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginwithwrongpin3 Tclp007 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginwithwrongpin3 Tclp007 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-044",
        "key": "log_044",
        "name": "Loginwithwrongpin4 Tclp008",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginwithwrongpin4 Tclp008 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginwithwrongpin4 Tclp008 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginwithwrongpin4 Tclp008 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-045",
        "key": "log_045",
        "name": "Loginunregistereduserforkuwait Tclp09",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginunregistereduserforkuwait Tclp09 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginunregistereduserforkuwait Tclp09 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginunregistereduserforkuwait Tclp09 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-046",
        "key": "log_046",
        "name": "Loginunregistereduserforuae Tclp10",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginunregistereduserforuae Tclp10 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginunregistereduserforuae Tclp10 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginunregistereduserforuae Tclp10 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    },
    {
        "id": "LOG-047",
        "key": "log_047",
        "name": "Loginwithblankpin Tclp011",
        "module": "Login & Authentication",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/login_btn (TestLoginTest)",
        "description": "Automated test case for Loginwithblankpin Tclp011 in Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginwithblankpin Tclp011 under TestLoginTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "User on Login or relevant authenticated screen."
        ],
        "expected_result": "Loginwithblankpin Tclp011 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Login & Authentication",
        "platform": "Android",
        "type": "Auth",
        "locators": "loginID_edtxt, login_btn, edt_1Txt, verify",
        "remarks": "Ported from TestLoginTest in test_login_auth.py"
    }
]

SCAN_QR_CHARGING_TESTS = [
    {
        "id": "SQC-001",
        "key": "sqc_001",
        "name": "Loginforscanqrandchargewithsubscription Tcsqcsub01",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeChargeWithSubscriptionOCPP)",
        "description": "Scan QR charging test Loginforscanqrandchargewithsubscription Tcsqcsub01 under TestScanQRandChargeChargeWithSubscriptionOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandchargewithsubscription Tcsqcsub01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandchargewithsubscription Tcsqcsub01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeChargeWithSubscriptionOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-002",
        "key": "sqc_002",
        "name": "Chargingwithsubscription Tcsqcsub02",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeChargeWithSubscriptionOCPP)",
        "description": "Scan QR charging test Chargingwithsubscription Tcsqcsub02 under TestScanQRandChargeChargeWithSubscriptionOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Chargingwithsubscription Tcsqcsub02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Chargingwithsubscription Tcsqcsub02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeChargeWithSubscriptionOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-003",
        "key": "sqc_003",
        "name": "Verifyinvoicepricecalculationwithsubscription Tcsqcsub03",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeChargeWithSubscriptionOCPP)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationwithsubscription Tcsqcsub03 under TestScanQRandChargeChargeWithSubscriptionOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationwithsubscription Tcsqcsub03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationwithsubscription Tcsqcsub03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeChargeWithSubscriptionOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-004",
        "key": "sqc_004",
        "name": "Scanqrchargewithsubscription Tcsq04",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeChargeWithSubscriptionOCPP)",
        "description": "Scan QR charging test Scanqrchargewithsubscription Tcsq04 under TestScanQRandChargeChargeWithSubscriptionOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrchargewithsubscription Tcsq04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrchargewithsubscription Tcsq04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeChargeWithSubscriptionOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-005",
        "key": "sqc_005",
        "name": "Corporateloginforscanqrandcharge Tcsqc01",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeCorporateUserCMSBasedSetting)",
        "description": "Scan QR charging test Corporateloginforscanqrandcharge Tcsqc01 under TestScanQRandChargeCorporateUserCMSBasedSetting for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateloginforscanqrandcharge Tcsqc01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateloginforscanqrandcharge Tcsqc01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeCorporateUserCMSBasedSetting in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-006",
        "key": "sqc_006",
        "name": "Corporateuserbookinglimitexceeded Tccusq02",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeCorporateUserCMSBasedSetting)",
        "description": "Scan QR charging test Corporateuserbookinglimitexceeded Tccusq02 under TestScanQRandChargeCorporateUserCMSBasedSetting for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateuserbookinglimitexceeded Tccusq02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateuserbookinglimitexceeded Tccusq02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeCorporateUserCMSBasedSetting in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-007",
        "key": "sqc_007",
        "name": "Corporateusercponotassigned Tccusq03",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeCorporateUserCMSBasedSetting)",
        "description": "Scan QR charging test Corporateusercponotassigned Tccusq03 under TestScanQRandChargeCorporateUserCMSBasedSetting for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateusercponotassigned Tccusq03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateusercponotassigned Tccusq03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeCorporateUserCMSBasedSetting in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-008",
        "key": "sqc_008",
        "name": "Corporateuserinsufficientbalance Tccusq04",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeCorporateUserCMSBasedSetting)",
        "description": "Scan QR charging test Corporateuserinsufficientbalance Tccusq04 under TestScanQRandChargeCorporateUserCMSBasedSetting for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateuserinsufficientbalance Tccusq04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateuserinsufficientbalance Tccusq04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeCorporateUserCMSBasedSetting in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-009",
        "key": "sqc_009",
        "name": "Corporateuserlimitavailablebutcorbalanceislow Tccusq05",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeCorporateUserCMSBasedSetting)",
        "description": "Scan QR charging test Corporateuserlimitavailablebutcorbalanceislow Tccusq05 under TestScanQRandChargeCorporateUserCMSBasedSetting for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateuserlimitavailablebutcorbalanceislow Tccusq05.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateuserlimitavailablebutcorbalanceislow Tccusq05 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeCorporateUserCMSBasedSetting in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-010",
        "key": "sqc_010",
        "name": "Corporateusermonthlypaymentflow Tccusq06",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeCorporateUserCMSBasedSetting)",
        "description": "Scan QR charging test Corporateusermonthlypaymentflow Tccusq06 under TestScanQRandChargeCorporateUserCMSBasedSetting for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateusermonthlypaymentflow Tccusq06.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateusermonthlypaymentflow Tccusq06 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeCorporateUserCMSBasedSetting in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-011",
        "key": "sqc_011",
        "name": "Loginforscanqrandchargeocpiendusersocpi Tcsqocpi01",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Loginforscanqrandchargeocpiendusersocpi Tcsqocpi01 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandchargeocpiendusersocpi Tcsqocpi01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandchargeocpiendusersocpi Tcsqocpi01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-012",
        "key": "sqc_012",
        "name": "Scanqrandchargefromgalaryocpi Tcsqocpi02",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryocpi Tcsqocpi02 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryocpi Tcsqocpi02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryocpi Tcsqocpi02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-013",
        "key": "sqc_013",
        "name": "Scanqrandchargerwhenchargerofflineocpi Tcsqocpi03",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargerwhenchargerofflineocpi Tcsqocpi03 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargerwhenchargerofflineocpi Tcsqocpi03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargerwhenchargerofflineocpi Tcsqocpi03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-014",
        "key": "sqc_014",
        "name": "Scanqrandchargerinvalidqrocpi Tcsqocpi04",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargerinvalidqrocpi Tcsqocpi04 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargerinvalidqrocpi Tcsqocpi04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargerinvalidqrocpi Tcsqocpi04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-015",
        "key": "sqc_015",
        "name": "Scanqrandchargewhengunisnotconnectedwiththevehicleocpi Tcsqocpi05",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargewhengunisnotconnectedwiththevehicleocpi Tcsqocpi05 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargewhengunisnotconnectedwiththevehicleocpi Tcsqocpi05.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargewhengunisnotconnectedwiththevehicleocpi Tcsqocpi05 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-016",
        "key": "sqc_016",
        "name": "Scanqrandchargegettingrejectedresponsefromchargerocpi Tcsqocpi06",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargegettingrejectedresponsefromchargerocpi Tcsqocpi06 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargegettingrejectedresponsefromchargerocpi Tcsqocpi06.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargegettingrejectedresponsefromchargerocpi Tcsqocpi06 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-017",
        "key": "sqc_017",
        "name": "Scanqrandchargenostartrequestreceivedafteracceptanceofremotestartocpi Tcsqocpi07",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargenostartrequestreceivedafteracceptanceofremotestartocpi Tcsqocpi07 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargenostartrequestreceivedafteracceptanceofremotestartocpi Tcsqocpi07.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargenostartrequestreceivedafteracceptanceofremotestartocpi Tcsqocpi07 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-018",
        "key": "sqc_018",
        "name": "Scanqrandchargemetervaluenotincreasingocpi Tcsqocpi08",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargemetervaluenotincreasingocpi Tcsqocpi08 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargemetervaluenotincreasingocpi Tcsqocpi08.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargemetervaluenotincreasingocpi Tcsqocpi08 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-019",
        "key": "sqc_019",
        "name": "Verifyinvoicepricecalculationinvalidocpi Tcsqocpi09",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationinvalidocpi Tcsqocpi09 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationinvalidocpi Tcsqocpi09.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationinvalidocpi Tcsqocpi09 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-020",
        "key": "sqc_020",
        "name": "Verifyinvoicegenerationocpi Tcsqocpi10",
        "module": "Scan QR & Charging",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Verifyinvoicegenerationocpi Tcsqocpi10 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicegenerationocpi Tcsqocpi10.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicegenerationocpi Tcsqocpi10 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-021",
        "key": "sqc_021",
        "name": "Verifyinvoicepricecalculationvalidocpi Tcsqocpi011",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationvalidocpi Tcsqocpi011 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationvalidocpi Tcsqocpi011.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalidocpi Tcsqocpi011 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-022",
        "key": "sqc_022",
        "name": "Faultedchargerwithemergencybuttonpressedocpi Tcsqocpi012",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Faultedchargerwithemergencybuttonpressedocpi Tcsqocpi012 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Faultedchargerwithemergencybuttonpressedocpi Tcsqocpi012.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Faultedchargerwithemergencybuttonpressedocpi Tcsqocpi012 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-023",
        "key": "sqc_023",
        "name": "Scanqrandchargefromgalaryocpiwithoutunderscore Tcsqocpi13",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryocpiwithoutunderscore Tcsqocpi13 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryocpiwithoutunderscore Tcsqocpi13.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryocpiwithoutunderscore Tcsqocpi13 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-024",
        "key": "sqc_024",
        "name": "Scanqrandchargeimageinjectionocpi Tcsq12",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPI)",
        "description": "Scan QR charging test Scanqrandchargeimageinjectionocpi Tcsq12 under TestScanQRandChargeOCPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargeimageinjectionocpi Tcsq12.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargeimageinjectionocpi Tcsq12 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-025",
        "key": "sqc_025",
        "name": "Corporateloginforscanqrandcharge Tcsqc01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPICorporateUser)",
        "description": "Scan QR charging test Corporateloginforscanqrandcharge Tcsqc01 under TestScanQRandChargeOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateloginforscanqrandcharge Tcsqc01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateloginforscanqrandcharge Tcsqc01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPICorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-026",
        "key": "sqc_026",
        "name": "Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPICorporateUser)",
        "description": "Scan QR charging test Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02 under TestScanQRandChargeOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPICorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-027",
        "key": "sqc_027",
        "name": "Addnewvehiclefromscanforcorporateuser Tcsqcnu02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPICorporateUser)",
        "description": "Scan QR charging test Addnewvehiclefromscanforcorporateuser Tcsqcnu02 under TestScanQRandChargeOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Addnewvehiclefromscanforcorporateuser Tcsqcnu02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Addnewvehiclefromscanforcorporateuser Tcsqcnu02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPICorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-028",
        "key": "sqc_028",
        "name": "Corporatescanqrandchargefromgalary Tcsqc04",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPICorporateUser)",
        "description": "Scan QR charging test Corporatescanqrandchargefromgalary Tcsqc04 under TestScanQRandChargeOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporatescanqrandchargefromgalary Tcsqc04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporatescanqrandchargefromgalary Tcsqc04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPICorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-029",
        "key": "sqc_029",
        "name": "Verifyinvoicepricecalculationcorporate Tcsqcc03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPICorporateUser)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationcorporate Tcsqcc03 under TestScanQRandChargeOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationcorporate Tcsqcc03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationcorporate Tcsqcc03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPICorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-030",
        "key": "sqc_030",
        "name": "Loginforscanqrandchargefornewuserocpi Tcsqcnuocpi01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Loginforscanqrandchargefornewuserocpi Tcsqcnuocpi01 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandchargefornewuserocpi Tcsqcnuocpi01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandchargefornewuserocpi Tcsqcnuocpi01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-031",
        "key": "sqc_031",
        "name": "Newuseraddnewvehiclefromscanqrocpi Tcsqcnuocpi02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Newuseraddnewvehiclefromscanqrocpi Tcsqcnuocpi02 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Newuseraddnewvehiclefromscanqrocpi Tcsqcnuocpi02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Newuseraddnewvehiclefromscanqrocpi Tcsqcnuocpi02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-032",
        "key": "sqc_032",
        "name": "Scanqrandchargefromgalaryaddamountocpi Tcsqcnuocpi03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryaddamountocpi Tcsqcnuocpi03 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryaddamountocpi Tcsqcnuocpi03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryaddamountocpi Tcsqcnuocpi03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-033",
        "key": "sqc_033",
        "name": "Scanqrandchargefromgalaryfornewuserocpi Tcsqcnuocpi04",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryfornewuserocpi Tcsqcnuocpi04 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryfornewuserocpi Tcsqcnuocpi04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryfornewuserocpi Tcsqcnuocpi04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-034",
        "key": "sqc_034",
        "name": "Walletrechargetestwithrazorpayocpi Tcsqcnuocpi05",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Walletrechargetestwithrazorpayocpi Tcsqcnuocpi05 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Walletrechargetestwithrazorpayocpi Tcsqcnuocpi05.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Walletrechargetestwithrazorpayocpi Tcsqcnuocpi05 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-035",
        "key": "sqc_035",
        "name": "Pendingpaymentnextchargingsessionocpi Tcct06",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Pendingpaymentnextchargingsessionocpi Tcct06 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Pendingpaymentnextchargingsessionocpi Tcct06.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Pendingpaymentnextchargingsessionocpi Tcct06 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-036",
        "key": "sqc_036",
        "name": "Verifyinvoicepricecalculationocpi Tcsqcnuocpi07",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationocpi Tcsqcnuocpi07 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationocpi Tcsqcnuocpi07.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationocpi Tcsqcnuocpi07 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-037",
        "key": "sqc_037",
        "name": "Verifyinvoiceisgenerationocpi Tcsqcnuocpi08",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Verifyinvoiceisgenerationocpi Tcsqcnuocpi08 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoiceisgenerationocpi Tcsqcnuocpi08.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoiceisgenerationocpi Tcsqcnuocpi08 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-038",
        "key": "sqc_038",
        "name": "Vehicledeleteocpi Tcsqcnu08",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPINewUser)",
        "description": "Scan QR charging test Vehicledeleteocpi Tcsqcnu08 under TestScanQRandChargeOCPINewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Vehicledeleteocpi Tcsqcnu08.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Vehicledeleteocpi Tcsqcnu08 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPINewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-039",
        "key": "sqc_039",
        "name": "Loginforscanqrandcharge Tcsqc01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Loginforscanqrandcharge Tcsqc01 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandcharge Tcsqc01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandcharge Tcsqc01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-040",
        "key": "sqc_040",
        "name": "Scanqrandchargefromgalary Tcsqc02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargefromgalary Tcsqc02 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalary Tcsqc02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalary Tcsqc02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-041",
        "key": "sqc_041",
        "name": "Scanqrandchargerwhenchargeroffline Tcsqc03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargerwhenchargeroffline Tcsqc03 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargerwhenchargeroffline Tcsqc03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargerwhenchargeroffline Tcsqc03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-042",
        "key": "sqc_042",
        "name": "Scanqrandchargerinvalidqr Tcsqc04",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargerinvalidqr Tcsqc04 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargerinvalidqr Tcsqc04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargerinvalidqr Tcsqc04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-043",
        "key": "sqc_043",
        "name": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcsqc05",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargewhengunisnotconnectedwiththevehicle Tcsqc05 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargewhengunisnotconnectedwiththevehicle Tcsqc05.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcsqc05 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-044",
        "key": "sqc_044",
        "name": "Scanqrandchargegettingrejectedresponsefromcharger Tcsqc06",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargegettingrejectedresponsefromcharger Tcsqc06 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargegettingrejectedresponsefromcharger Tcsqc06.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargegettingrejectedresponsefromcharger Tcsqc06 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-045",
        "key": "sqc_045",
        "name": "Scanqrandchargenostartrequestreceivedafteracceptanceofremotestart Tcsqc07",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargenostartrequestreceivedafteracceptanceofremotestart Tcsqc07 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargenostartrequestreceivedafteracceptanceofremotestart Tcsqc07.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargenostartrequestreceivedafteracceptanceofremotestart Tcsqc07 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-046",
        "key": "sqc_046",
        "name": "Scanqrandchargemetervaluenotincreasing Tcsqc08",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargemetervaluenotincreasing Tcsqc08 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargemetervaluenotincreasing Tcsqc08.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargemetervaluenotincreasing Tcsqc08 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-047",
        "key": "sqc_047",
        "name": "Verifyinvoicepricecalculationinvalid Tcsqc09",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationinvalid Tcsqc09 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationinvalid Tcsqc09.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationinvalid Tcsqc09 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-048",
        "key": "sqc_048",
        "name": "Verifyinvoicegeneration Tcsqc10",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Verifyinvoicegeneration Tcsqc10 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicegeneration Tcsqc10.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcsqc10 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-049",
        "key": "sqc_049",
        "name": "Verifyinvoicepricecalculationvalid Tcsqc011",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationvalid Tcsqc011 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationvalid Tcsqc011.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcsqc011 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-050",
        "key": "sqc_050",
        "name": "Faultedchargerwithemergencybuttonpressed Tcsqc012",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Faultedchargerwithemergencybuttonpressed Tcsqc012 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Faultedchargerwithemergencybuttonpressed Tcsqc012.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Faultedchargerwithemergencybuttonpressed Tcsqc012 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-051",
        "key": "sqc_051",
        "name": "Scanqrandchargefromgalarywithoutunderscore Tcsqc13",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargefromgalarywithoutunderscore Tcsqc13 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalarywithoutunderscore Tcsqc13.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalarywithoutunderscore Tcsqc13 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-052",
        "key": "sqc_052",
        "name": "Scanqrandchargefromgalarywhenscanqrisdisabled Tcsqc14",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPP)",
        "description": "Scan QR charging test Scanqrandchargefromgalarywhenscanqrisdisabled Tcsqc14 under TestScanQRandChargeOCPP for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalarywhenscanqrisdisabled Tcsqc14.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalarywhenscanqrisdisabled Tcsqc14 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPP in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-053",
        "key": "sqc_053",
        "name": "Corporateloginforscanqrandcharge Tcsqc01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPCorporateUser)",
        "description": "Scan QR charging test Corporateloginforscanqrandcharge Tcsqc01 under TestScanQRandChargeOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateloginforscanqrandcharge Tcsqc01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateloginforscanqrandcharge Tcsqc01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-054",
        "key": "sqc_054",
        "name": "Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPCorporateUser)",
        "description": "Scan QR charging test Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02 under TestScanQRandChargeOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporatescanqrandchargefromgalarywithoutvehicle Tcsqc02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-055",
        "key": "sqc_055",
        "name": "Addnewvehiclefromscanforcorporateuser Tcsqcnu02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPCorporateUser)",
        "description": "Scan QR charging test Addnewvehiclefromscanforcorporateuser Tcsqcnu02 under TestScanQRandChargeOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Addnewvehiclefromscanforcorporateuser Tcsqcnu02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Addnewvehiclefromscanforcorporateuser Tcsqcnu02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-056",
        "key": "sqc_056",
        "name": "Corporatescanqrandchargefromgalary Tcsqc04",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPCorporateUser)",
        "description": "Scan QR charging test Corporatescanqrandchargefromgalary Tcsqc04 under TestScanQRandChargeOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporatescanqrandchargefromgalary Tcsqc04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporatescanqrandchargefromgalary Tcsqc04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-057",
        "key": "sqc_057",
        "name": "Verifyinvoicepricecalculationcorporate Tcsqcc03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPCorporateUser)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationcorporate Tcsqcc03 under TestScanQRandChargeOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationcorporate Tcsqcc03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationcorporate Tcsqcc03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-058",
        "key": "sqc_058",
        "name": "Corporatescanqrandchargefromgalarywithoutunderscore Tcsqc05",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPCorporateUser)",
        "description": "Scan QR charging test Corporatescanqrandchargefromgalarywithoutunderscore Tcsqc05 under TestScanQRandChargeOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporatescanqrandchargefromgalarywithoutunderscore Tcsqc05.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporatescanqrandchargefromgalarywithoutunderscore Tcsqc05 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-059",
        "key": "sqc_059",
        "name": "Loginforscanqrandchargefornewuser Tcsqcnu01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Loginforscanqrandchargefornewuser Tcsqcnu01 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandchargefornewuser Tcsqcnu01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandchargefornewuser Tcsqcnu01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-060",
        "key": "sqc_060",
        "name": "Newuseraddnewvehiclefromscanqr Tcsqcnu02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Newuseraddnewvehiclefromscanqr Tcsqcnu02 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Newuseraddnewvehiclefromscanqr Tcsqcnu02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Newuseraddnewvehiclefromscanqr Tcsqcnu02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-061",
        "key": "sqc_061",
        "name": "Scanqrandchargefromgalaryaddamount Tcsqcnu03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryaddamount Tcsqcnu03 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryaddamount Tcsqcnu03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryaddamount Tcsqcnu03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-062",
        "key": "sqc_062",
        "name": "Scanqrandchargefromgalaryfornewuser Tcsqcnu04",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryfornewuser Tcsqcnu04 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryfornewuser Tcsqcnu04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryfornewuser Tcsqcnu04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-063",
        "key": "sqc_063",
        "name": "Walletrechargetestwithrazorpay Tcsqcnu05",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Walletrechargetestwithrazorpay Tcsqcnu05 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Walletrechargetestwithrazorpay Tcsqcnu05.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Walletrechargetestwithrazorpay Tcsqcnu05 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-064",
        "key": "sqc_064",
        "name": "Pendingpaymentnextchargingsession Tcct06",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Pendingpaymentnextchargingsession Tcct06 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Pendingpaymentnextchargingsession Tcct06.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Pendingpaymentnextchargingsession Tcct06 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-065",
        "key": "sqc_065",
        "name": "Verifyinvoicepricecalculation Tcsqcnu07",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Verifyinvoicepricecalculation Tcsqcnu07 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculation Tcsqcnu07.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculation Tcsqcnu07 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-066",
        "key": "sqc_066",
        "name": "Verifyinvoiceisgeneration Tcsqcnu08",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Verifyinvoiceisgeneration Tcsqcnu08 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoiceisgeneration Tcsqcnu08.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoiceisgeneration Tcsqcnu08 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-067",
        "key": "sqc_067",
        "name": "Vehicledelete Tcsqcnu08",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeOCPPNewUser)",
        "description": "Scan QR charging test Vehicledelete Tcsqcnu08 under TestScanQRandChargeOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Vehicledelete Tcsqcnu08.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Vehicledelete Tcsqcnu08 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeOCPPNewUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-068",
        "key": "sqc_068",
        "name": "Loginforscanqrandchargeforthirdpartycharger Tcsqcnu01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeThirdParty)",
        "description": "Scan QR charging test Loginforscanqrandchargeforthirdpartycharger Tcsqcnu01 under TestScanQRandChargeThirdParty for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandchargeforthirdpartycharger Tcsqcnu01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandchargeforthirdpartycharger Tcsqcnu01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeThirdParty in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-069",
        "key": "sqc_069",
        "name": "Scanqrandchargefromgalaryforthirdpartycharger Tcsqcnu02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeThirdParty)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryforthirdpartycharger Tcsqcnu02 under TestScanQRandChargeThirdParty for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryforthirdpartycharger Tcsqcnu02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryforthirdpartycharger Tcsqcnu02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeThirdParty in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-070",
        "key": "sqc_070",
        "name": "Verifyinvoicepricecalculationvalid Tcsqc03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeThirdParty)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationvalid Tcsqc03 under TestScanQRandChargeThirdParty for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationvalid Tcsqc03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcsqc03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeThirdParty in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-071",
        "key": "sqc_071",
        "name": "Scanqrandchargefromgalaryforthirdpartychargerwithoutunderscoreqr Tcsqcnu04",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeThirdParty)",
        "description": "Scan QR charging test Scanqrandchargefromgalaryforthirdpartychargerwithoutunderscoreqr Tcsqcnu04 under TestScanQRandChargeThirdParty for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalaryforthirdpartychargerwithoutunderscoreqr Tcsqcnu04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalaryforthirdpartychargerwithoutunderscoreqr Tcsqcnu04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeThirdParty in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-072",
        "key": "sqc_072",
        "name": "Vehicledelete Tc003",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeThirdParty)",
        "description": "Scan QR charging test Vehicledelete Tc003 under TestScanQRandChargeThirdParty for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Vehicledelete Tc003.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Vehicledelete Tc003 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeThirdParty in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-073",
        "key": "sqc_073",
        "name": "Loginforscanqrandchargewithsubscription Tcsqcsub01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeWithSubscriptionCorporateUser)",
        "description": "Scan QR charging test Loginforscanqrandchargewithsubscription Tcsqcsub01 under TestScanQRandChargeWithSubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandchargewithsubscription Tcsqcsub01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandchargewithsubscription Tcsqcsub01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeWithSubscriptionCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-074",
        "key": "sqc_074",
        "name": "Scanqrandchargefromgalarywithsubscription Tcsqcsub02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeWithSubscriptionCorporateUser)",
        "description": "Scan QR charging test Scanqrandchargefromgalarywithsubscription Tcsqcsub02 under TestScanQRandChargeWithSubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalarywithsubscription Tcsqcsub02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalarywithsubscription Tcsqcsub02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeWithSubscriptionCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-075",
        "key": "sqc_075",
        "name": "Verifyinvoicepricecalculationwithsubscription Tcsqcsub03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRandChargeWithSubscriptionCorporateUser)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationwithsubscription Tcsqcsub03 under TestScanQRandChargeWithSubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationwithsubscription Tcsqcsub03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationwithsubscription Tcsqcsub03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRandChargeWithSubscriptionCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-076",
        "key": "sqc_076",
        "name": "Loginforcmssettingbasedcharging Tccmssc01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRCaptiveSettingBasedCharging)",
        "description": "Scan QR charging test Loginforcmssettingbasedcharging Tccmssc01 under TestScanQRCaptiveSettingBasedCharging for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforcmssettingbasedcharging Tccmssc01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforcmssettingbasedcharging Tccmssc01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRCaptiveSettingBasedCharging in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-077",
        "key": "sqc_077",
        "name": "Captivesettingchargersearchstation Tccmssh02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRCaptiveSettingBasedCharging)",
        "description": "Scan QR charging test Captivesettingchargersearchstation Tccmssh02 under TestScanQRCaptiveSettingBasedCharging for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Captivesettingchargersearchstation Tccmssh02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Captivesettingchargersearchstation Tccmssh02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRCaptiveSettingBasedCharging in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-078",
        "key": "sqc_078",
        "name": "Loginforcmssettingbasedchargingnoncaptiveuser Tccmssc03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRCaptiveSettingBasedCharging)",
        "description": "Scan QR charging test Loginforcmssettingbasedchargingnoncaptiveuser Tccmssc03 under TestScanQRCaptiveSettingBasedCharging for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforcmssettingbasedchargingnoncaptiveuser Tccmssc03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforcmssettingbasedchargingnoncaptiveuser Tccmssc03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRCaptiveSettingBasedCharging in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-079",
        "key": "sqc_079",
        "name": "Negativecaptivesettingcharger Tccmssh04",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRCaptiveSettingBasedCharging)",
        "description": "Scan QR charging test Negativecaptivesettingcharger Tccmssh04 under TestScanQRCaptiveSettingBasedCharging for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Negativecaptivesettingcharger Tccmssh04.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Negativecaptivesettingcharger Tccmssh04 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRCaptiveSettingBasedCharging in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-080",
        "key": "sqc_080",
        "name": "Captivesettingchargersearchstation Tccmssh05",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRCaptiveSettingBasedCharging)",
        "description": "Scan QR charging test Captivesettingchargersearchstation Tccmssh05 under TestScanQRCaptiveSettingBasedCharging for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Captivesettingchargersearchstation Tccmssh05.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Captivesettingchargersearchstation Tccmssh05 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRCaptiveSettingBasedCharging in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-081",
        "key": "sqc_081",
        "name": "Loginforcmssettingbasedcharging Tccmssc01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRPostPaymentSettingBasedCharging)",
        "description": "Scan QR charging test Loginforcmssettingbasedcharging Tccmssc01 under TestScanQRPostPaymentSettingBasedCharging for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforcmssettingbasedcharging Tccmssc01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforcmssettingbasedcharging Tccmssc01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRPostPaymentSettingBasedCharging in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-082",
        "key": "sqc_082",
        "name": "Postpaymentcharging Tccmssh02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRPostPaymentSettingBasedCharging)",
        "description": "Scan QR charging test Postpaymentcharging Tccmssh02 under TestScanQRPostPaymentSettingBasedCharging for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Postpaymentcharging Tccmssh02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Postpaymentcharging Tccmssh02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRPostPaymentSettingBasedCharging in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-083",
        "key": "sqc_083",
        "name": "Corporateloginforscanqrandchargethirdpartycharger Tcsqcpi01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRThirdPartyChargerCorporateUser)",
        "description": "Scan QR charging test Corporateloginforscanqrandchargethirdpartycharger Tcsqcpi01 under TestScanQRThirdPartyChargerCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporateloginforscanqrandchargethirdpartycharger Tcsqcpi01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporateloginforscanqrandchargethirdpartycharger Tcsqcpi01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRThirdPartyChargerCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-084",
        "key": "sqc_084",
        "name": "Corporatescanqrandchargefromgalarythirdpartycharger Tcsqcpi02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRThirdPartyChargerCorporateUser)",
        "description": "Scan QR charging test Corporatescanqrandchargefromgalarythirdpartycharger Tcsqcpi02 under TestScanQRThirdPartyChargerCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Corporatescanqrandchargefromgalarythirdpartycharger Tcsqcpi02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Corporatescanqrandchargefromgalarythirdpartycharger Tcsqcpi02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRThirdPartyChargerCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-085",
        "key": "sqc_085",
        "name": "Verifyinvoicepricecalculationcorporatethirdpartycharger Tcsqcpic03",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRThirdPartyChargerCorporateUser)",
        "description": "Scan QR charging test Verifyinvoicepricecalculationcorporatethirdpartycharger Tcsqcpic03 under TestScanQRThirdPartyChargerCorporateUser for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Verifyinvoicepricecalculationcorporatethirdpartycharger Tcsqcpic03.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationcorporatethirdpartycharger Tcsqcpic03 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRThirdPartyChargerCorporateUser in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-086",
        "key": "sqc_086",
        "name": "Loginforscanqrandcharge Tcsqc01",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRWITHAPI)",
        "description": "Scan QR charging test Loginforscanqrandcharge Tcsqc01 under TestScanQRWITHAPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Loginforscanqrandcharge Tcsqc01.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Loginforscanqrandcharge Tcsqc01 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRWITHAPI in test_scan_qr_charging.py"
    },
    {
        "id": "SQC-087",
        "key": "sqc_087",
        "name": "Scanqrandchargefromgalary Tcsqc02",
        "module": "Scan QR & Charging",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_scan_qr (TestScanQRWITHAPI)",
        "description": "Scan QR charging test Scanqrandchargefromgalary Tcsqc02 under TestScanQRWITHAPI for Charge_IN.",
        "steps": [
            "1. Navigate to Scan QR screen.",
            "2. Perform Scanqrandchargefromgalary Tcsqc02.",
            "3. Verify charging status, telemetry, or invoice response."
        ],
        "prerequisites": [
            "Charge_IN installed, camera and location permissions granted."
        ],
        "expected_result": "Scanqrandchargefromgalary Tcsqc02 executes without error and matches expected state.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Scan QR & Charging",
        "platform": "Android",
        "type": "Charging",
        "locators": "navigation_scan_qr, flash_btn, gallery_btn, charger_id_input, submit_btn",
        "remarks": "Ported from TestScanQRWITHAPI in test_scan_qr_charging.py"
    }
]

MAP_STATION_CHARGING_TESTS = [
    {
        "id": "MSC-001",
        "key": "msc_001",
        "name": "Loginforallchargingstation Tccs001",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestChargingStationTest)",
        "description": "Map station charging test Loginforallchargingstation Tccs001 under TestChargingStationTest for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginforallchargingstation Tccs001.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginforallchargingstation Tccs001 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestChargingStationTest in test_map_station_charging.py"
    },
    {
        "id": "MSC-002",
        "key": "msc_002",
        "name": "Allchargingstation Tccs 002",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestChargingStationTest)",
        "description": "Map station charging test Allchargingstation Tccs 002 under TestChargingStationTest for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Allchargingstation Tccs 002.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Allchargingstation Tccs 002 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestChargingStationTest in test_map_station_charging.py"
    },
    {
        "id": "MSC-003",
        "key": "msc_003",
        "name": "Loginforchargingstationvisibilitysettingchangetest Tcst01",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestChargingstationvisibilitySettingChangeTest)",
        "description": "Map station charging test Loginforchargingstationvisibilitysettingchangetest Tcst01 under TestChargingstationvisibilitySettingChangeTest for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginforchargingstationvisibilitysettingchangetest Tcst01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginforchargingstationvisibilitysettingchangetest Tcst01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestChargingstationvisibilitySettingChangeTest in test_map_station_charging.py"
    },
    {
        "id": "MSC-004",
        "key": "msc_004",
        "name": "Chargingstationvisibility Tcst02",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestChargingstationvisibilitySettingChangeTest)",
        "description": "Map station charging test Chargingstationvisibility Tcst02 under TestChargingstationvisibilitySettingChangeTest for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Chargingstationvisibility Tcst02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Chargingstationvisibility Tcst02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestChargingstationvisibilitySettingChangeTest in test_map_station_charging.py"
    },
    {
        "id": "MSC-005",
        "key": "msc_005",
        "name": "Changecpativesettingtest Tcccs03",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestChargingstationvisibilitySettingChangeTest)",
        "description": "Map station charging test Changecpativesettingtest Tcccs03 under TestChargingstationvisibilitySettingChangeTest for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Changecpativesettingtest Tcccs03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Changecpativesettingtest Tcccs03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestChargingstationvisibilitySettingChangeTest in test_map_station_charging.py"
    },
    {
        "id": "MSC-006",
        "key": "msc_006",
        "name": "Loginformapbasedcharging Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Loginformapbasedcharging Tcmbc01 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedcharging Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedcharging Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-007",
        "key": "msc_007",
        "name": "Mapstationchargintestamountbased Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintestamountbased Tcmbc02 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbased Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbased Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-008",
        "key": "msc_008",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-009",
        "key": "msc_009",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-010",
        "key": "msc_010",
        "name": "Mapstationchargintesttimebased Tcmbc05",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintesttimebased Tcmbc05 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintesttimebased Tcmbc05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintesttimebased Tcmbc05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-011",
        "key": "msc_011",
        "name": "Mapstationchargintestunitbased Tcmbc06",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintestunitbased Tcmbc06 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestunitbased Tcmbc06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestunitbased Tcmbc06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-012",
        "key": "msc_012",
        "name": "Mapstationchargintestwhenchargerisoffline Tcmbc07",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintestwhenchargerisoffline Tcmbc07 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestwhenchargerisoffline Tcmbc07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestwhenchargerisoffline Tcmbc07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-013",
        "key": "msc_013",
        "name": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-014",
        "key": "msc_014",
        "name": "Faultedchargerwithemergencybuttonpressed Tcmbc09",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Faultedchargerwithemergencybuttonpressed Tcmbc09 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Faultedchargerwithemergencybuttonpressed Tcmbc09.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Faultedchargerwithemergencybuttonpressed Tcmbc09 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-015",
        "key": "msc_015",
        "name": "Mapstationchargintestamountbasedextendbooking Tcmbc10",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintestamountbasedextendbooking Tcmbc10 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbasedextendbooking Tcmbc10.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbasedextendbooking Tcmbc10 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-016",
        "key": "msc_016",
        "name": "Mapstationchargintestamountbasedwithpromo Tcmbc11",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintestamountbasedwithpromo Tcmbc11 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbasedwithpromo Tcmbc11.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbasedwithpromo Tcmbc11 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-017",
        "key": "msc_017",
        "name": "Mapstationchargintestfreecharging Tcmbc12",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintestfreecharging Tcmbc12 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestfreecharging Tcmbc12.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestfreecharging Tcmbc12 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-018",
        "key": "msc_018",
        "name": "Mapstationchargintestsocbased Tcmbc13",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Mapstationchargintestsocbased Tcmbc13 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestsocbased Tcmbc13.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestsocbased Tcmbc13 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-019",
        "key": "msc_019",
        "name": "Stopchargingtest Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapBasedChargingWhenEmailIDisWrong)",
        "description": "Map station charging test Stopchargingtest Tcmbc04 under TestMapBasedChargingWhenEmailIDisWrong for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Stopchargingtest Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Stopchargingtest Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapBasedChargingWhenEmailIDisWrong in test_map_station_charging.py"
    },
    {
        "id": "MSC-020",
        "key": "msc_020",
        "name": "Loginformapbasedchargingcaptivesetting Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Loginformapbasedchargingcaptivesetting Tcmbc01 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingcaptivesetting Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingcaptivesetting Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-021",
        "key": "msc_021",
        "name": "Mapstationcaptivesettingchargintestamountbased Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Mapstationcaptivesettingchargintestamountbased Tcmbc02 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationcaptivesettingchargintestamountbased Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationcaptivesettingchargintestamountbased Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-022",
        "key": "msc_022",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-023",
        "key": "msc_023",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-024",
        "key": "msc_024",
        "name": "Mapstationcaptivesettingchargintesttimebased Tcmbc05",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Mapstationcaptivesettingchargintesttimebased Tcmbc05 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationcaptivesettingchargintesttimebased Tcmbc05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationcaptivesettingchargintesttimebased Tcmbc05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-025",
        "key": "msc_025",
        "name": "Mapstationcaptivesettingchargintestunitbased Tcmbc06",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Mapstationcaptivesettingchargintestunitbased Tcmbc06 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationcaptivesettingchargintestunitbased Tcmbc06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationcaptivesettingchargintestunitbased Tcmbc06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-026",
        "key": "msc_026",
        "name": "Mapstationcaptivesettingchargintestsocbased Tcmbc07",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Mapstationcaptivesettingchargintestsocbased Tcmbc07 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationcaptivesettingchargintestsocbased Tcmbc07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationcaptivesettingchargintestsocbased Tcmbc07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-027",
        "key": "msc_027",
        "name": "Mapstationchargintestwhencaptivechargerisoffline Tcmbc08",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Mapstationchargintestwhencaptivechargerisoffline Tcmbc08 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestwhencaptivechargerisoffline Tcmbc08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestwhencaptivechargerisoffline Tcmbc08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-028",
        "key": "msc_028",
        "name": "Loginformapbasedchargingnoncaptivesetting Tcmbc09",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Loginformapbasedchargingnoncaptivesetting Tcmbc09 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingnoncaptivesetting Tcmbc09.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingnoncaptivesetting Tcmbc09 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-029",
        "key": "msc_029",
        "name": "Mapstationfornoncaptivesettingcharging Tcmbc10",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingCaptiveSetting)",
        "description": "Map station charging test Mapstationfornoncaptivesettingcharging Tcmbc10 under TestMapStationBasedChargingCaptiveSetting for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationfornoncaptivesettingcharging Tcmbc10.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationfornoncaptivesettingcharging Tcmbc10 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingCaptiveSetting in test_map_station_charging.py"
    },
    {
        "id": "MSC-030",
        "key": "msc_030",
        "name": "Loginformapbasedchargingocpicorporateuser Tcmbcocpicu01",
        "module": "Map & Station Discovery",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Loginformapbasedchargingocpicorporateuser Tcmbcocpicu01 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingocpicorporateuser Tcmbcocpicu01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingocpicorporateuser Tcmbcocpicu01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-031",
        "key": "msc_031",
        "name": "Mapstationocpichargintestamountbased Tcmbocpic02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Mapstationocpichargintestamountbased Tcmbocpic02 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintestamountbased Tcmbocpic02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintestamountbased Tcmbocpic02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-032",
        "key": "msc_032",
        "name": "Mapstationocpichargintesttimebased Tcmbocpi03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Mapstationocpichargintesttimebased Tcmbocpi03 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintesttimebased Tcmbocpi03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintesttimebased Tcmbocpi03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-033",
        "key": "msc_033",
        "name": "Mapstationocpichargintestunitbased Tcmbocpic04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Mapstationocpichargintestunitbased Tcmbocpic04 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintestunitbased Tcmbocpic04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintestunitbased Tcmbocpic04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-034",
        "key": "msc_034",
        "name": "Mapstationocpichargintestsocbased Tcmbocpic05",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Mapstationocpichargintestsocbased Tcmbocpic05 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintestsocbased Tcmbocpic05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintestsocbased Tcmbocpic05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-035",
        "key": "msc_035",
        "name": "Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-036",
        "key": "msc_036",
        "name": "Verifyinvoicepricecalculationvalid Tcmbocpic07",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbocpic07 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbocpic07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbocpic07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-037",
        "key": "msc_037",
        "name": "Verifyinvoicegeneration Tcmbocpic08",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPICorporateUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbocpic08 under TestMapStationBasedChargingOCPICorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbocpic08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbocpic08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPICorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-038",
        "key": "msc_038",
        "name": "Loginformapbasedchargingocpienduser Tcmbocpic01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Loginformapbasedchargingocpienduser Tcmbocpic01 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingocpienduser Tcmbocpic01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingocpienduser Tcmbocpic01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-039",
        "key": "msc_039",
        "name": "Mapstationocpichargintestamountbased Tcmbocpic02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Mapstationocpichargintestamountbased Tcmbocpic02 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintestamountbased Tcmbocpic02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintestamountbased Tcmbocpic02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-040",
        "key": "msc_040",
        "name": "Mapstationocpichargintesttimebased Tcmbocpi03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Mapstationocpichargintesttimebased Tcmbocpi03 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintesttimebased Tcmbocpi03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintesttimebased Tcmbocpi03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-041",
        "key": "msc_041",
        "name": "Mapstationocpichargintestunitbased Tcmbocpic04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Mapstationocpichargintestunitbased Tcmbocpic04 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintestunitbased Tcmbocpic04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintestunitbased Tcmbocpic04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-042",
        "key": "msc_042",
        "name": "Mapstationocpichargintestsocbased Tcmbocpic05",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Mapstationocpichargintestsocbased Tcmbocpic05 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintestsocbased Tcmbocpic05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintestsocbased Tcmbocpic05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-043",
        "key": "msc_043",
        "name": "Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestwhenocpichargerisoffline Tcmbocpic06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-044",
        "key": "msc_044",
        "name": "Verifyinvoicepricecalculationvalid Tcmbocpic07",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbocpic07 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbocpic07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbocpic07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-045",
        "key": "msc_045",
        "name": "Verifyinvoicegeneration Tcmbocpic08",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbocpic08 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbocpic08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbocpic08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-046",
        "key": "msc_046",
        "name": "Mapstationocpichargintesttaxcalculation Tcmbocpic09",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPIEndUsers)",
        "description": "Map station charging test Mapstationocpichargintesttaxcalculation Tcmbocpic09 under TestMapStationBasedChargingOCPIEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationocpichargintesttaxcalculation Tcmbocpic09.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationocpichargintesttaxcalculation Tcmbocpic09 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPIEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-047",
        "key": "msc_047",
        "name": "Loginformapbasedchargingnewuser Tcmbcnu01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Loginformapbasedchargingnewuser Tcmbcnu01 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingnewuser Tcmbcnu01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingnewuser Tcmbcnu01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-048",
        "key": "msc_048",
        "name": "Mapstationchargingnovehicletest Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Mapstationchargingnovehicletest Tcmbc02 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargingnovehicletest Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargingnovehicletest Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-049",
        "key": "msc_049",
        "name": "Mapstationchargingaddvehicletest Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Mapstationchargingaddvehicletest Tcmbc03 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargingaddvehicletest Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargingaddvehicletest Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-050",
        "key": "msc_050",
        "name": "Mapstationamountbasedchargingpayusingrazorpay Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Mapstationamountbasedchargingpayusingrazorpay Tcmbc04 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationamountbasedchargingpayusingrazorpay Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationamountbasedchargingpayusingrazorpay Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-051",
        "key": "msc_051",
        "name": "Verifyinvoicepricecalculationvalid Tcsqcnu05",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcsqcnu05 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcsqcnu05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcsqcnu05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-052",
        "key": "msc_052",
        "name": "Verifyinvoicegeneration Tcsqcnu06",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcsqcnu06 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcsqcnu06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcsqcnu06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-053",
        "key": "msc_053",
        "name": "Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-054",
        "key": "msc_054",
        "name": "Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-055",
        "key": "msc_055",
        "name": "Mapstationsocbasedchargingpayusingrazorpay Tcmbcnu09",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Mapstationsocbasedchargingpayusingrazorpay Tcmbcnu09 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationsocbasedchargingpayusingrazorpay Tcmbcnu09.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationsocbasedchargingpayusingrazorpay Tcmbcnu09 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-056",
        "key": "msc_056",
        "name": "Vehicledelete Tcsqcnu10",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPINewUser)",
        "description": "Map station charging test Vehicledelete Tcsqcnu10 under TestMapStationBasedChargingOCPINewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Vehicledelete Tcsqcnu10.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Vehicledelete Tcsqcnu10 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPINewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-057",
        "key": "msc_057",
        "name": "Loginformapbasedchargingcorporateuser Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Loginformapbasedchargingcorporateuser Tcmbc01 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingcorporateuser Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingcorporateuser Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-058",
        "key": "msc_058",
        "name": "Mapstationchargintestamountbasedcorporateuser Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Mapstationchargintestamountbasedcorporateuser Tcmbc02 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbasedcorporateuser Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbasedcorporateuser Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-059",
        "key": "msc_059",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-060",
        "key": "msc_060",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-061",
        "key": "msc_061",
        "name": "Mapstationchargintesttimebased Tcmbc05",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Mapstationchargintesttimebased Tcmbc05 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintesttimebased Tcmbc05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintesttimebased Tcmbc05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-062",
        "key": "msc_062",
        "name": "Mapstationchargintestunitbased Tcmbc06",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Mapstationchargintestunitbased Tcmbc06 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestunitbased Tcmbc06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestunitbased Tcmbc06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-063",
        "key": "msc_063",
        "name": "Mapstationchargintestwhenchargerisoffline Tcmbc07",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Mapstationchargintestwhenchargerisoffline Tcmbc07 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestwhenchargerisoffline Tcmbc07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestwhenchargerisoffline Tcmbc07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-064",
        "key": "msc_064",
        "name": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-065",
        "key": "msc_065",
        "name": "Faultedchargerwithemergencybuttonpressed Tcmbc09",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Faultedchargerwithemergencybuttonpressed Tcmbc09 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Faultedchargerwithemergencybuttonpressed Tcmbc09.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Faultedchargerwithemergencybuttonpressed Tcmbc09 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-066",
        "key": "msc_066",
        "name": "Stopchargingtest Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUser)",
        "description": "Map station charging test Stopchargingtest Tcmbc04 under TestMapStationBasedChargingOCPPCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Stopchargingtest Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Stopchargingtest Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-067",
        "key": "msc_067",
        "name": "Loginformapbasedchargingcorporateuser Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Loginformapbasedchargingcorporateuser Tcmbc01 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingcorporateuser Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingcorporateuser Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-068",
        "key": "msc_068",
        "name": "Mapstationchargintestamountbasedcorporateuserwithsubscription Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Mapstationchargintestamountbasedcorporateuserwithsubscription Tcmbc02 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbasedcorporateuserwithsubscription Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbasedcorporateuserwithsubscription Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-069",
        "key": "msc_069",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-070",
        "key": "msc_070",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-071",
        "key": "msc_071",
        "name": "Mapstationchargintesttimebased Tcmbc05",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Mapstationchargintesttimebased Tcmbc05 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintesttimebased Tcmbc05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintesttimebased Tcmbc05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-072",
        "key": "msc_072",
        "name": "Mapstationchargintestunitbased Tcmbc06",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Mapstationchargintestunitbased Tcmbc06 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestunitbased Tcmbc06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestunitbased Tcmbc06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-073",
        "key": "msc_073",
        "name": "Mapstationchargintestwhenchargerisoffline Tcmbc07",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Mapstationchargintestwhenchargerisoffline Tcmbc07 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestwhenchargerisoffline Tcmbc07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestwhenchargerisoffline Tcmbc07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-074",
        "key": "msc_074",
        "name": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-075",
        "key": "msc_075",
        "name": "Faultedchargerwithemergencybuttonpressed Tcmbc09",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Faultedchargerwithemergencybuttonpressed Tcmbc09 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Faultedchargerwithemergencybuttonpressed Tcmbc09.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Faultedchargerwithemergencybuttonpressed Tcmbc09 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-076",
        "key": "msc_076",
        "name": "Stopchargingtest Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPCorporateUserwithSubscription)",
        "description": "Map station charging test Stopchargingtest Tcmbc04 under TestMapStationBasedChargingOCPPCorporateUserwithSubscription for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Stopchargingtest Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Stopchargingtest Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPCorporateUserwithSubscription in test_map_station_charging.py"
    },
    {
        "id": "MSC-077",
        "key": "msc_077",
        "name": "Loginformapbasedcharging Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Loginformapbasedcharging Tcmbc01 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedcharging Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedcharging Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-078",
        "key": "msc_078",
        "name": "Mapstationchargintestamountbased Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintestamountbased Tcmbc02 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbased Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbased Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-079",
        "key": "msc_079",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-080",
        "key": "msc_080",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-081",
        "key": "msc_081",
        "name": "Mapstationchargintesttimebased Tcmbc05",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintesttimebased Tcmbc05 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintesttimebased Tcmbc05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintesttimebased Tcmbc05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-082",
        "key": "msc_082",
        "name": "Mapstationchargintestunitbased Tcmbc06",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintestunitbased Tcmbc06 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestunitbased Tcmbc06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestunitbased Tcmbc06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-083",
        "key": "msc_083",
        "name": "Mapstationchargintestwhenchargerisoffline Tcmbc07",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintestwhenchargerisoffline Tcmbc07 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestwhenchargerisoffline Tcmbc07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestwhenchargerisoffline Tcmbc07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-084",
        "key": "msc_084",
        "name": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Scanqrandchargewhengunisnotconnectedwiththevehicle Tcmbc08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-085",
        "key": "msc_085",
        "name": "Faultedchargerwithemergencybuttonpressed Tcmbc09",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Faultedchargerwithemergencybuttonpressed Tcmbc09 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Faultedchargerwithemergencybuttonpressed Tcmbc09.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Faultedchargerwithemergencybuttonpressed Tcmbc09 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-086",
        "key": "msc_086",
        "name": "Mapstationchargintestamountbasedextendbooking Tcmbc10",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintestamountbasedextendbooking Tcmbc10 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbasedextendbooking Tcmbc10.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbasedextendbooking Tcmbc10 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-087",
        "key": "msc_087",
        "name": "Mapstationchargintestamountbasedwithpromo Tcmbc11",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintestamountbasedwithpromo Tcmbc11 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestamountbasedwithpromo Tcmbc11.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestamountbasedwithpromo Tcmbc11 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-088",
        "key": "msc_088",
        "name": "Mapstationchargintestfreecharging Tcmbc12",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintestfreecharging Tcmbc12 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestfreecharging Tcmbc12.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestfreecharging Tcmbc12 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-089",
        "key": "msc_089",
        "name": "Chargingdetailsonmappage Tcmc14",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Chargingdetailsonmappage Tcmc14 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Chargingdetailsonmappage Tcmc14.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Chargingdetailsonmappage Tcmc14 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-090",
        "key": "msc_090",
        "name": "Mapstationchargintestsocbased Tcmbc13",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Mapstationchargintestsocbased Tcmbc13 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestsocbased Tcmbc13.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestsocbased Tcmbc13 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-091",
        "key": "msc_091",
        "name": "Stopchargingtest Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPEndUsers)",
        "description": "Map station charging test Stopchargingtest Tcmbc04 under TestMapStationBasedChargingOCPPEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Stopchargingtest Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Stopchargingtest Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-092",
        "key": "msc_092",
        "name": "Loginformapbasedchargingnewuser Tcmbcnu01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Loginformapbasedchargingnewuser Tcmbcnu01 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingnewuser Tcmbcnu01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingnewuser Tcmbcnu01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-093",
        "key": "msc_093",
        "name": "Mapstationchargingnovehicletest Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationchargingnovehicletest Tcmbc02 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargingnovehicletest Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargingnovehicletest Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-094",
        "key": "msc_094",
        "name": "Mapstationchargingaddvehicletest Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationchargingaddvehicletest Tcmbc03 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargingaddvehicletest Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargingaddvehicletest Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-095",
        "key": "msc_095",
        "name": "Mapstationamountbasedchargingpayusingrazorpay Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationamountbasedchargingpayusingrazorpay Tcmbc04 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationamountbasedchargingpayusingrazorpay Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationamountbasedchargingpayusingrazorpay Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-096",
        "key": "msc_096",
        "name": "Verifyinvoicepricecalculationvalid Tcsqcnu05",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcsqcnu05 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcsqcnu05.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcsqcnu05 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-097",
        "key": "msc_097",
        "name": "Verifyinvoicegeneration Tcsqcnu06",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcsqcnu06 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcsqcnu06.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcsqcnu06 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-098",
        "key": "msc_098",
        "name": "Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationtimebasedchargingpayusingrazorpay Tcmbcnu07 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-099",
        "key": "msc_099",
        "name": "Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationunitbasedchargingpayusingrazorpay Tcmbcnu08 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-100",
        "key": "msc_100",
        "name": "Mapstationamountbasedchargingpayusingpaytm Tcmbc10",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationamountbasedchargingpayusingpaytm Tcmbc10 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationamountbasedchargingpayusingpaytm Tcmbc10.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationamountbasedchargingpayusingpaytm Tcmbc10 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-101",
        "key": "msc_101",
        "name": "Verifyinvoicepricecalculationvalid Tcsqcnu10",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcsqcnu10 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcsqcnu10.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcsqcnu10 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-102",
        "key": "msc_102",
        "name": "Verifyinvoicegeneration Tcsqcnu11",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcsqcnu11 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcsqcnu11.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcsqcnu11 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-103",
        "key": "msc_103",
        "name": "Mapstationtimebasedchargingpayusingpaytm Tcmbcnu12",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationtimebasedchargingpayusingpaytm Tcmbcnu12 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationtimebasedchargingpayusingpaytm Tcmbcnu12.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationtimebasedchargingpayusingpaytm Tcmbcnu12 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-104",
        "key": "msc_104",
        "name": "Mapstationunitbasedchargingpayusingpaytm Tcmbcnu13",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Mapstationunitbasedchargingpayusingpaytm Tcmbcnu13 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationunitbasedchargingpayusingpaytm Tcmbcnu13.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationunitbasedchargingpayusingpaytm Tcmbcnu13 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-105",
        "key": "msc_105",
        "name": "Vehicledelete Tcsqcnu14",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingOCPPNewUser)",
        "description": "Map station charging test Vehicledelete Tcsqcnu14 under TestMapStationBasedChargingOCPPNewUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Vehicledelete Tcsqcnu14.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Vehicledelete Tcsqcnu14 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingOCPPNewUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-106",
        "key": "msc_106",
        "name": "Loginformapbasedchargingforthirdpartychargercorporateuser Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyCorporateUser)",
        "description": "Map station charging test Loginformapbasedchargingforthirdpartychargercorporateuser Tcmbc01 under TestMapStationBasedChargingThirdPartyCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingforthirdpartychargercorporateuser Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingforthirdpartychargercorporateuser Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-107",
        "key": "msc_107",
        "name": "Mapstationchargintestforthirdpatychargercorporateuser Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyCorporateUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargercorporateuser Tcmbc02 under TestMapStationBasedChargingThirdPartyCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargercorporateuser Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargercorporateuser Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-108",
        "key": "msc_108",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyCorporateUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingThirdPartyCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-109",
        "key": "msc_109",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyCorporateUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingThirdPartyCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-110",
        "key": "msc_110",
        "name": "Mapstationchargintestforthirdpatychargercorporateusertimebased Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyCorporateUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargercorporateusertimebased Tcmbc03 under TestMapStationBasedChargingThirdPartyCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargercorporateusertimebased Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargercorporateusertimebased Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-111",
        "key": "msc_111",
        "name": "Mapstationchargintestforthirdpatychargercorporateuserunitbased Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyCorporateUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargercorporateuserunitbased Tcmbc04 under TestMapStationBasedChargingThirdPartyCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargercorporateuserunitbased Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargercorporateuserunitbased Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-112",
        "key": "msc_112",
        "name": "Loginformapbasedchargingforthirdpartychargerenduser Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyEndUsers)",
        "description": "Map station charging test Loginformapbasedchargingforthirdpartychargerenduser Tcmbc01 under TestMapStationBasedChargingThirdPartyEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingforthirdpartychargerenduser Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingforthirdpartychargerenduser Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-113",
        "key": "msc_113",
        "name": "Mapstationchargintestforthirdpatychargerenduser Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyEndUsers)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerenduser Tcmbc02 under TestMapStationBasedChargingThirdPartyEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerenduser Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerenduser Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-114",
        "key": "msc_114",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyEndUsers)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingThirdPartyEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-115",
        "key": "msc_115",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyEndUsers)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingThirdPartyEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-116",
        "key": "msc_116",
        "name": "Mapstationchargintestforthirdpatychargerendusertimebased Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyEndUsers)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerendusertimebased Tcmbc03 under TestMapStationBasedChargingThirdPartyEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerendusertimebased Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerendusertimebased Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-117",
        "key": "msc_117",
        "name": "Mapstationchargintestforthirdpatychargerenduserunitbased Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartyEndUsers)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerenduserunitbased Tcmbc04 under TestMapStationBasedChargingThirdPartyEndUsers for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerenduserunitbased Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerenduserunitbased Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartyEndUsers in test_map_station_charging.py"
    },
    {
        "id": "MSC-118",
        "key": "msc_118",
        "name": "Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser)",
        "description": "Map station charging test Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01 under TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-119",
        "key": "msc_119",
        "name": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02 under TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-120",
        "key": "msc_120",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-121",
        "key": "msc_121",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-122",
        "key": "msc_122",
        "name": "Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03 under TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-123",
        "key": "msc_123",
        "name": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04 under TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionCorporateUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-124",
        "key": "msc_124",
        "name": "Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionEndUser)",
        "description": "Map station charging test Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01 under TestMapStationBasedChargingThirdPartywithsubscriptionEndUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginformapbasedchargingforthirdpartychargerwithsubscriptionenduser Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionEndUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-125",
        "key": "msc_125",
        "name": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionEndUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02 under TestMapStationBasedChargingThirdPartywithsubscriptionEndUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduser Tcmbc02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionEndUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-126",
        "key": "msc_126",
        "name": "Verifyinvoicepricecalculationvalid Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionEndUser)",
        "description": "Map station charging test Verifyinvoicepricecalculationvalid Tcmbc03 under TestMapStationBasedChargingThirdPartywithsubscriptionEndUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicepricecalculationvalid Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicepricecalculationvalid Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionEndUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-127",
        "key": "msc_127",
        "name": "Verifyinvoicegeneration Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionEndUser)",
        "description": "Map station charging test Verifyinvoicegeneration Tcmbc04 under TestMapStationBasedChargingThirdPartywithsubscriptionEndUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Verifyinvoicegeneration Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Verifyinvoicegeneration Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionEndUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-128",
        "key": "msc_128",
        "name": "Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionEndUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03 under TestMapStationBasedChargingThirdPartywithsubscriptionEndUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerwithsubscriptionendusertimebased Tcmbc03 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionEndUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-129",
        "key": "msc_129",
        "name": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestMapStationBasedChargingThirdPartywithsubscriptionEndUser)",
        "description": "Map station charging test Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04 under TestMapStationBasedChargingThirdPartywithsubscriptionEndUser for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Mapstationchargintestforthirdpatychargerwithsubscriptionenduserunitbased Tcmbc04 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestMapStationBasedChargingThirdPartywithsubscriptionEndUser in test_map_station_charging.py"
    },
    {
        "id": "MSC-130",
        "key": "msc_130",
        "name": "Loginforsearchandchargecaptive Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestSearchAndChargeEndUserCaptiveOCPP)",
        "description": "Map station charging test Loginforsearchandchargecaptive Tcmbc01 under TestSearchAndChargeEndUserCaptiveOCPP for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginforsearchandchargecaptive Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginforsearchandchargecaptive Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestSearchAndChargeEndUserCaptiveOCPP in test_map_station_charging.py"
    },
    {
        "id": "MSC-131",
        "key": "msc_131",
        "name": "Searchandchargeenduserocppcaptive Tcsac02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestSearchAndChargeEndUserCaptiveOCPP)",
        "description": "Map station charging test Searchandchargeenduserocppcaptive Tcsac02 under TestSearchAndChargeEndUserCaptiveOCPP for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Searchandchargeenduserocppcaptive Tcsac02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Searchandchargeenduserocppcaptive Tcsac02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestSearchAndChargeEndUserCaptiveOCPP in test_map_station_charging.py"
    },
    {
        "id": "MSC-132",
        "key": "msc_132",
        "name": "Loginforsearchandchargeocpi Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestSearchAndChargeEndUserOCPI)",
        "description": "Map station charging test Loginforsearchandchargeocpi Tcmbc01 under TestSearchAndChargeEndUserOCPI for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginforsearchandchargeocpi Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginforsearchandchargeocpi Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestSearchAndChargeEndUserOCPI in test_map_station_charging.py"
    },
    {
        "id": "MSC-133",
        "key": "msc_133",
        "name": "Searchandchargeenduserocpi Tcsac02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestSearchAndChargeEndUserOCPI)",
        "description": "Map station charging test Searchandchargeenduserocpi Tcsac02 under TestSearchAndChargeEndUserOCPI for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Searchandchargeenduserocpi Tcsac02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Searchandchargeenduserocpi Tcsac02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestSearchAndChargeEndUserOCPI in test_map_station_charging.py"
    },
    {
        "id": "MSC-134",
        "key": "msc_134",
        "name": "Loginforsearchandcharge Tcmbc01",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestSearchAndChargeEndUserOCPP)",
        "description": "Map station charging test Loginforsearchandcharge Tcmbc01 under TestSearchAndChargeEndUserOCPP for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Loginforsearchandcharge Tcmbc01.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Loginforsearchandcharge Tcmbc01 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestSearchAndChargeEndUserOCPP in test_map_station_charging.py"
    },
    {
        "id": "MSC-135",
        "key": "msc_135",
        "name": "Searchandchargeenduserocpp Tcsac02",
        "module": "Map & Station Discovery",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/navigation_home (TestSearchAndChargeEndUserOCPP)",
        "description": "Map station charging test Searchandchargeenduserocpp Tcsac02 under TestSearchAndChargeEndUserOCPP for Charge_IN.",
        "steps": [
            "1. Open Home map screen.",
            "2. Execute Searchandchargeenduserocpp Tcsac02.",
            "3. Verify map marker, station card, connector selection, or invoice output."
        ],
        "prerequisites": [
            "Charge_IN installed, location permission granted."
        ],
        "expected_result": "Searchandchargeenduserocpp Tcsac02 executes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Map Station Charging",
        "platform": "Android",
        "type": "Map & Charging",
        "locators": "autoCompleteTextViewMap, allStationButton, stationName, start_charge_btn",
        "remarks": "Ported from TestSearchAndChargeEndUserOCPP in test_map_station_charging.py"
    }
]


CHARGEIN_ANDROID_TESTS = (
    CHARGEIN_ANDROID_TESTS
    + LOGIN_EXTRA_TESTS
    + SCAN_QR_CHARGING_TESTS
    + MAP_STATION_CHARGING_TESTS
)

# =====================================================================
# 7 Staging Modules (69 tests) for Charge_IN Android
# =====================================================================
STAGING_SEVEN_MODULES_TESTS = [
    {
        "id": "PIN-001",
        "key": "pin_001",
        "name": "Loginforchangepin Tccp001",
        "module": "PIN Management",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Loginforchangepin Tccp001 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforchangepin Tccp001 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforchangepin Tccp001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-002",
        "key": "pin_002",
        "name": "Validateuiofchangepin Tccp02",
        "module": "PIN Management",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Validateuiofchangepin Tccp02 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Validateuiofchangepin Tccp02 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Validateuiofchangepin Tccp02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-003",
        "key": "pin_003",
        "name": "Verifybackbutton Tccp03",
        "module": "PIN Management",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Verifybackbutton Tccp03 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Verifybackbutton Tccp03 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifybackbutton Tccp03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-004",
        "key": "pin_004",
        "name": "Verifypagetitle Tccp04",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Verifypagetitle Tccp04 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Verifypagetitle Tccp04 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifypagetitle Tccp04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-005",
        "key": "pin_005",
        "name": "Blankpins Tccp06",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Blankpins Tccp06 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Blankpins Tccp06 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Blankpins Tccp06 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-006",
        "key": "pin_006",
        "name": "Wrongcurrentpin Tccp07",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Wrongcurrentpin Tccp07 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Wrongcurrentpin Tccp07 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Wrongcurrentpin Tccp07 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-007",
        "key": "pin_007",
        "name": "Digit5currentpin Tccp07",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Digit5currentpin Tccp07 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Digit5currentpin Tccp07 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Digit5currentpin Tccp07 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-008",
        "key": "pin_008",
        "name": "Blanknewpin Tccp08",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Blanknewpin Tccp08 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Blanknewpin Tccp08 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Blanknewpin Tccp08 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-009",
        "key": "pin_009",
        "name": "Alphanewpin Tccp09",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Alphanewpin Tccp09 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Alphanewpin Tccp09 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Alphanewpin Tccp09 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-010",
        "key": "pin_010",
        "name": "Differentnewandconfirmpin Tccp10",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Differentnewandconfirmpin Tccp10 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Differentnewandconfirmpin Tccp10 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Differentnewandconfirmpin Tccp10 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-011",
        "key": "pin_011",
        "name": "Blankconfirmpin Tccp11",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Blankconfirmpin Tccp11 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Blankconfirmpin Tccp11 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Blankconfirmpin Tccp11 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-012",
        "key": "pin_012",
        "name": "Samenewandconfirmpin Tccp12",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Samenewandconfirmpin Tccp12 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Samenewandconfirmpin Tccp12 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Samenewandconfirmpin Tccp12 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-013",
        "key": "pin_013",
        "name": "Verifymaskingfunctionalitypin Tccp13",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Verifymaskingfunctionalitypin Tccp13 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Verifymaskingfunctionalitypin Tccp13 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifymaskingfunctionalitypin Tccp13 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-014",
        "key": "pin_014",
        "name": "Clearbuttonpin Tccp14",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Clearbuttonpin Tccp14 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Clearbuttonpin Tccp14 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Clearbuttonpin Tccp14 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-015",
        "key": "pin_015",
        "name": "Changepintest Tccp002",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestChangePinTest)",
        "description": "Automated test case for Changepintest Tccp002 under TestChangePinTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Changepintest Tccp002 under TestChangePinTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Changepintest Tccp002 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestChangePinTest in test_pin_auth.py"
    },
    {
        "id": "PIN-016",
        "key": "pin_016",
        "name": "Forgotpin Tcfp01",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestForgotPINTest)",
        "description": "Automated test case for Forgotpin Tcfp01 under TestForgotPINTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Forgotpin Tcfp01 under TestForgotPINTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Forgotpin Tcfp01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestForgotPINTest in test_pin_auth.py"
    },
    {
        "id": "PIN-017",
        "key": "pin_017",
        "name": "Verifyloginwithnewpin Tcfp02",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestForgotPINTest)",
        "description": "Automated test case for Verifyloginwithnewpin Tcfp02 under TestForgotPINTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Verifyloginwithnewpin Tcfp02 under TestForgotPINTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifyloginwithnewpin Tcfp02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestForgotPINTest in test_pin_auth.py"
    },
    {
        "id": "PIN-018",
        "key": "pin_018",
        "name": "Forgotpinwrongotp Tcfp03",
        "module": "PIN Management",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/pin (TestForgotPINTest)",
        "description": "Automated test case for Forgotpinwrongotp Tcfp03 under TestForgotPINTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Forgotpinwrongotp Tcfp03 under TestForgotPINTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Forgotpinwrongotp Tcfp03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "PIN Management",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestForgotPINTest in test_pin_auth.py"
    },
    {
        "id": "WAL-001",
        "key": "wal_001",
        "name": "Loginforbooking Tcbd001",
        "module": "Wallet & Payments",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/wallet (TestInvoiceTest)",
        "description": "Automated test case for Loginforbooking Tcbd001 under TestInvoiceTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforbooking Tcbd001 under TestInvoiceTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforbooking Tcbd001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestInvoiceTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-002",
        "key": "wal_002",
        "name": "Bookinginvoice Tcbd002",
        "module": "Wallet & Payments",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/wallet (TestInvoiceTest)",
        "description": "Automated test case for Bookinginvoice Tcbd002 under TestInvoiceTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Bookinginvoice Tcbd002 under TestInvoiceTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Bookinginvoice Tcbd002 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestInvoiceTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-003",
        "key": "wal_003",
        "name": "Bookingviewinvoice Tcbd03",
        "module": "Wallet & Payments",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/wallet (TestInvoiceTest)",
        "description": "Automated test case for Bookingviewinvoice Tcbd03 under TestInvoiceTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Bookingviewinvoice Tcbd03 under TestInvoiceTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Bookingviewinvoice Tcbd03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestInvoiceTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-004",
        "key": "wal_004",
        "name": "Downloadinvoice Tcbd04",
        "module": "Wallet & Payments",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/wallet (TestInvoiceTest)",
        "description": "Automated test case for Downloadinvoice Tcbd04 under TestInvoiceTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Downloadinvoice Tcbd04 under TestInvoiceTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Downloadinvoice Tcbd04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestInvoiceTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-005",
        "key": "wal_005",
        "name": "Verifyinvoicepricecalculation Tcbd04",
        "module": "Wallet & Payments",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/wallet (TestInvoiceTest)",
        "description": "Automated test case for Verifyinvoicepricecalculation Tcbd04 under TestInvoiceTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Verifyinvoicepricecalculation Tcbd04 under TestInvoiceTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifyinvoicepricecalculation Tcbd04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestInvoiceTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-006",
        "key": "wal_006",
        "name": "Loginforwalletrecharge Tcamw01",
        "module": "Wallet & Payments",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/wallet (TestWalletRechargeTest)",
        "description": "Automated test case for Loginforwalletrecharge Tcamw01 under TestWalletRechargeTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforwalletrecharge Tcamw01 under TestWalletRechargeTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforwalletrecharge Tcamw01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestWalletRechargeTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-007",
        "key": "wal_007",
        "name": "Walletrechargetestwithrazorpay Tcamw02",
        "module": "Wallet & Payments",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/wallet (TestWalletRechargeTest)",
        "description": "Automated test case for Walletrechargetestwithrazorpay Tcamw02 under TestWalletRechargeTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Walletrechargetestwithrazorpay Tcamw02 under TestWalletRechargeTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Walletrechargetestwithrazorpay Tcamw02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestWalletRechargeTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-008",
        "key": "wal_008",
        "name": "Refundstatuschecked Tcwr03",
        "module": "Wallet & Payments",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/wallet (TestWalletRechargeTest)",
        "description": "Automated test case for Refundstatuschecked Tcwr03 under TestWalletRechargeTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Refundstatuschecked Tcwr03 under TestWalletRechargeTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Refundstatuschecked Tcwr03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestWalletRechargeTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-009",
        "key": "wal_009",
        "name": "Walletrechargetestwithphonepay Tcamw03",
        "module": "Wallet & Payments",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/wallet (TestWalletRechargeTest)",
        "description": "Automated test case for Walletrechargetestwithphonepay Tcamw03 under TestWalletRechargeTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Walletrechargetestwithphonepay Tcamw03 under TestWalletRechargeTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Walletrechargetestwithphonepay Tcamw03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestWalletRechargeTest in test_wallet_payments.py"
    },
    {
        "id": "WAL-010",
        "key": "wal_010",
        "name": "Walletrechargetestwithnbk Tcamw04",
        "module": "Wallet & Payments",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/wallet (TestWalletRechargeTest)",
        "description": "Automated test case for Walletrechargetestwithnbk Tcamw04 under TestWalletRechargeTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Walletrechargetestwithnbk Tcamw04 under TestWalletRechargeTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Walletrechargetestwithnbk Tcamw04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Wallet & Payments",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestWalletRechargeTest in test_wallet_payments.py"
    },
    {
        "id": "RFID-001",
        "key": "rfid_001",
        "name": "Loginforplugandchargecorporateuser Tcpncc01",
        "module": "RFID & Plug and Charge",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/rfid (TestPlugAndChargeOCPPCorporateUser)",
        "description": "Automated test case for Loginforplugandchargecorporateuser Tcpncc01 under TestPlugAndChargeOCPPCorporateUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforplugandchargecorporateuser Tcpncc01 under TestPlugAndChargeOCPPCorporateUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforplugandchargecorporateuser Tcpncc01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestPlugAndChargeOCPPCorporateUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-002",
        "key": "rfid_002",
        "name": "Plugandchargechargintestcorporateuser Tcpncc02",
        "module": "RFID & Plug and Charge",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/rfid (TestPlugAndChargeOCPPCorporateUser)",
        "description": "Automated test case for Plugandchargechargintestcorporateuser Tcpncc02 under TestPlugAndChargeOCPPCorporateUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Plugandchargechargintestcorporateuser Tcpncc02 under TestPlugAndChargeOCPPCorporateUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Plugandchargechargintestcorporateuser Tcpncc02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestPlugAndChargeOCPPCorporateUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-003",
        "key": "rfid_003",
        "name": "Loginforplugandchargecharging Tcpnc01",
        "module": "RFID & Plug and Charge",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/rfid (TestPlugAndChargeOCPPEndUser)",
        "description": "Automated test case for Loginforplugandchargecharging Tcpnc01 under TestPlugAndChargeOCPPEndUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforplugandchargecharging Tcpnc01 under TestPlugAndChargeOCPPEndUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforplugandchargecharging Tcpnc01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestPlugAndChargeOCPPEndUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-004",
        "key": "rfid_004",
        "name": "Plugandchargetest Tcpnc02",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestPlugAndChargeOCPPEndUser)",
        "description": "Automated test case for Plugandchargetest Tcpnc02 under TestPlugAndChargeOCPPEndUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Plugandchargetest Tcpnc02 under TestPlugAndChargeOCPPEndUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Plugandchargetest Tcpnc02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestPlugAndChargeOCPPEndUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-005",
        "key": "rfid_005",
        "name": "Plugandchargetestoncaptivestation Tcpnc03",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestPlugAndChargeOCPPEndUser)",
        "description": "Automated test case for Plugandchargetestoncaptivestation Tcpnc03 under TestPlugAndChargeOCPPEndUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Plugandchargetestoncaptivestation Tcpnc03 under TestPlugAndChargeOCPPEndUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Plugandchargetestoncaptivestation Tcpnc03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestPlugAndChargeOCPPEndUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-006",
        "key": "rfid_006",
        "name": "Loginforrfidchargingcorporateuser Tcrfidc01",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestRFIDBasedChargingOCPPCorporateUser)",
        "description": "Automated test case for Loginforrfidchargingcorporateuser Tcrfidc01 under TestRFIDBasedChargingOCPPCorporateUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforrfidchargingcorporateuser Tcrfidc01 under TestRFIDBasedChargingOCPPCorporateUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforrfidchargingcorporateuser Tcrfidc01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRFIDBasedChargingOCPPCorporateUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-007",
        "key": "rfid_007",
        "name": "Rfidchargingtestcorporateuser Tcrfidc02",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestRFIDBasedChargingOCPPCorporateUser)",
        "description": "Automated test case for Rfidchargingtestcorporateuser Tcrfidc02 under TestRFIDBasedChargingOCPPCorporateUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Rfidchargingtestcorporateuser Tcrfidc02 under TestRFIDBasedChargingOCPPCorporateUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Rfidchargingtestcorporateuser Tcrfidc02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRFIDBasedChargingOCPPCorporateUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-008",
        "key": "rfid_008",
        "name": "Loginforrfidbasedcharging Tcrfidc01",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestRFIDBasedChargingOCPPEndUser)",
        "description": "Automated test case for Loginforrfidbasedcharging Tcrfidc01 under TestRFIDBasedChargingOCPPEndUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforrfidbasedcharging Tcrfidc01 under TestRFIDBasedChargingOCPPEndUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforrfidbasedcharging Tcrfidc01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRFIDBasedChargingOCPPEndUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-009",
        "key": "rfid_009",
        "name": "Rfidbasedcharging Tcrfid02",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestRFIDBasedChargingOCPPEndUser)",
        "description": "Automated test case for Rfidbasedcharging Tcrfid02 under TestRFIDBasedChargingOCPPEndUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Rfidbasedcharging Tcrfid02 under TestRFIDBasedChargingOCPPEndUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Rfidbasedcharging Tcrfid02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRFIDBasedChargingOCPPEndUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-010",
        "key": "rfid_010",
        "name": "Invalidrfidbasedcharging Tcrfid03",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestRFIDBasedChargingOCPPEndUser)",
        "description": "Automated test case for Invalidrfidbasedcharging Tcrfid03 under TestRFIDBasedChargingOCPPEndUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Invalidrfidbasedcharging Tcrfid03 under TestRFIDBasedChargingOCPPEndUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Invalidrfidbasedcharging Tcrfid03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRFIDBasedChargingOCPPEndUser in test_rfid_plug_charge.py"
    },
    {
        "id": "RFID-011",
        "key": "rfid_011",
        "name": "Expiredrfidbasedcharging Tcrfid04",
        "module": "RFID & Plug and Charge",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/rfid (TestRFIDBasedChargingOCPPEndUser)",
        "description": "Automated test case for Expiredrfidbasedcharging Tcrfid04 under TestRFIDBasedChargingOCPPEndUser in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Expiredrfidbasedcharging Tcrfid04 under TestRFIDBasedChargingOCPPEndUser.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Expiredrfidbasedcharging Tcrfid04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "RFID & Plug and Charge",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRFIDBasedChargingOCPPEndUser in test_rfid_plug_charge.py"
    },
    {
        "id": "LEG-001",
        "key": "leg_001",
        "name": "Loginforstaticpages Tcsp01",
        "module": "Settings & Legal Documents",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Loginforstaticpages Tcsp01 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforstaticpages Tcsp01 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforstaticpages Tcsp01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-002",
        "key": "leg_002",
        "name": "Contactuspage Tcsp02",
        "module": "Settings & Legal Documents",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Contactuspage Tcsp02 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Contactuspage Tcsp02 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Contactuspage Tcsp02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-003",
        "key": "leg_003",
        "name": "Privacypolicypage Tcsp03",
        "module": "Settings & Legal Documents",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Privacypolicypage Tcsp03 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Privacypolicypage Tcsp03 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Privacypolicypage Tcsp03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-004",
        "key": "leg_004",
        "name": "Refundandcancelpolicypage Tcsp04",
        "module": "Settings & Legal Documents",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Refundandcancelpolicypage Tcsp04 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Refundandcancelpolicypage Tcsp04 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Refundandcancelpolicypage Tcsp04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-005",
        "key": "leg_005",
        "name": "Productandservicespage Tcsp05",
        "module": "Settings & Legal Documents",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Productandservicespage Tcsp05 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Productandservicespage Tcsp05 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Productandservicespage Tcsp05 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-006",
        "key": "leg_006",
        "name": "Termsandconditionspage Tcsp06",
        "module": "Settings & Legal Documents",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Termsandconditionspage Tcsp06 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Termsandconditionspage Tcsp06 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Termsandconditionspage Tcsp06 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-007",
        "key": "leg_007",
        "name": "Aboutuspage Tcsp07",
        "module": "Settings & Legal Documents",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Aboutuspage Tcsp07 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Aboutuspage Tcsp07 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Aboutuspage Tcsp07 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-008",
        "key": "leg_008",
        "name": "Faqpage Tcsp08",
        "module": "Settings & Legal Documents",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Faqpage Tcsp08 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Faqpage Tcsp08 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Faqpage Tcsp08 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-009",
        "key": "leg_009",
        "name": "Complaintspage Tcsp09",
        "module": "Settings & Legal Documents",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Complaintspage Tcsp09 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Complaintspage Tcsp09 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Complaintspage Tcsp09 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "LEG-010",
        "key": "leg_010",
        "name": "Settingspage Tcsp10",
        "module": "Settings & Legal Documents",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/legal (TestStaticPagesTest)",
        "description": "Automated test case for Settingspage Tcsp10 under TestStaticPagesTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Settingspage Tcsp10 under TestStaticPagesTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Settingspage Tcsp10 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Settings & Legal Documents",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestStaticPagesTest in test_static_pages.py"
    },
    {
        "id": "ROU-001",
        "key": "rou_001",
        "name": "Loginforrouteplanner Tcrp001",
        "module": "Routes & Booking",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/routes (TestRoutePlannerTest)",
        "description": "Automated test case for Loginforrouteplanner Tcrp001 under TestRoutePlannerTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforrouteplanner Tcrp001 under TestRoutePlannerTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforrouteplanner Tcrp001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRoutePlannerTest in test_bookings_routes.py"
    },
    {
        "id": "ROU-002",
        "key": "rou_002",
        "name": "Createandsavedrouteplanner",
        "module": "Routes & Booking",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/routes (TestRoutePlannerTest)",
        "description": "Automated test case for Createandsavedrouteplanner under TestRoutePlannerTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Createandsavedrouteplanner under TestRoutePlannerTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Createandsavedrouteplanner completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestRoutePlannerTest in test_bookings_routes.py"
    },
    {
        "id": "ROU-003",
        "key": "rou_003",
        "name": "Scheduledbooking Tcsb01",
        "module": "Routes & Booking",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/routes (TestScheduleBookingTest)",
        "description": "Automated test case for Scheduledbooking Tcsb01 under TestScheduleBookingTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Scheduledbooking Tcsb01 under TestScheduleBookingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Scheduledbooking Tcsb01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestScheduleBookingTest in test_bookings_routes.py"
    },
    {
        "id": "ROU-004",
        "key": "rou_004",
        "name": "Schedulebookingtest Tcsb02",
        "module": "Routes & Booking",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/routes (TestScheduleBookingTest)",
        "description": "Automated test case for Schedulebookingtest Tcsb02 under TestScheduleBookingTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Schedulebookingtest Tcsb02 under TestScheduleBookingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Schedulebookingtest Tcsb02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestScheduleBookingTest in test_bookings_routes.py"
    },
    {
        "id": "ROU-005",
        "key": "rou_005",
        "name": "Usingsametimeslotafterscheduledbooking Tcsb03",
        "module": "Routes & Booking",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/routes (TestScheduleBookingTest)",
        "description": "Automated test case for Usingsametimeslotafterscheduledbooking Tcsb03 under TestScheduleBookingTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Usingsametimeslotafterscheduledbooking Tcsb03 under TestScheduleBookingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Usingsametimeslotafterscheduledbooking Tcsb03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestScheduleBookingTest in test_bookings_routes.py"
    },
    {
        "id": "ROU-006",
        "key": "rou_006",
        "name": "Schedulebookingtestwithrozorpay Tcsb03",
        "module": "Routes & Booking",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/routes (TestScheduleBookingTest)",
        "description": "Automated test case for Schedulebookingtestwithrozorpay Tcsb03 under TestScheduleBookingTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Schedulebookingtestwithrozorpay Tcsb03 under TestScheduleBookingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Schedulebookingtestwithrozorpay Tcsb03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestScheduleBookingTest in test_bookings_routes.py"
    },
    {
        "id": "ROU-007",
        "key": "rou_007",
        "name": "Scheduledbookingfornowalletbalance Tcsb01",
        "module": "Routes & Booking",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/routes (TestScheduleBookingTest)",
        "description": "Automated test case for Scheduledbookingfornowalletbalance Tcsb01 under TestScheduleBookingTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Scheduledbookingfornowalletbalance Tcsb01 under TestScheduleBookingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Scheduledbookingfornowalletbalance Tcsb01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestScheduleBookingTest in test_bookings_routes.py"
    },
    {
        "id": "ROU-008",
        "key": "rou_008",
        "name": "Schedulebookingtestwithnowalletbalance Tcsb02",
        "module": "Routes & Booking",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/routes (TestScheduleBookingTest)",
        "description": "Automated test case for Schedulebookingtestwithnowalletbalance Tcsb02 under TestScheduleBookingTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Schedulebookingtestwithnowalletbalance Tcsb02 under TestScheduleBookingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Schedulebookingtestwithnowalletbalance Tcsb02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Routes & Booking",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestScheduleBookingTest in test_bookings_routes.py"
    },
    {
        "id": "VEH-001",
        "key": "veh_001",
        "name": "Addnewvehiclelogin Tcmv001",
        "module": "Manage Vehicles",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/vehicles (TestManageVehicleTest)",
        "description": "Automated test case for Addnewvehiclelogin Tcmv001 under TestManageVehicleTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Addnewvehiclelogin Tcmv001 under TestManageVehicleTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Addnewvehiclelogin Tcmv001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Manage Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageVehicleTest in test_vehicles.py"
    },
    {
        "id": "VEH-002",
        "key": "veh_002",
        "name": "Editmenu Tcmv02",
        "module": "Manage Vehicles",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/vehicles (TestManageVehicleTest)",
        "description": "Automated test case for Editmenu Tcmv02 under TestManageVehicleTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Editmenu Tcmv02 under TestManageVehicleTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Editmenu Tcmv02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Manage Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageVehicleTest in test_vehicles.py"
    },
    {
        "id": "VEH-003",
        "key": "veh_003",
        "name": "Vehiclemanufaturerlist Tcmv002",
        "module": "Manage Vehicles",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/vehicles (TestManageVehicleTest)",
        "description": "Automated test case for Vehiclemanufaturerlist Tcmv002 under TestManageVehicleTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Vehiclemanufaturerlist Tcmv002 under TestManageVehicleTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Vehiclemanufaturerlist Tcmv002 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Manage Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageVehicleTest in test_vehicles.py"
    },
    {
        "id": "VEH-004",
        "key": "veh_004",
        "name": "Verifysubmitwithoutdata Tcmv003",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/vehicles (TestManageVehicleTest)",
        "description": "Automated test case for Verifysubmitwithoutdata Tcmv003 under TestManageVehicleTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Verifysubmitwithoutdata Tcmv003 under TestManageVehicleTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifysubmitwithoutdata Tcmv003 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Manage Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageVehicleTest in test_vehicles.py"
    },
    {
        "id": "VEH-005",
        "key": "veh_005",
        "name": "Addvehicle Tcmv004",
        "module": "Manage Vehicles",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/vehicles (TestManageVehicleTest)",
        "description": "Automated test case for Addvehicle Tcmv004 under TestManageVehicleTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Addvehicle Tcmv004 under TestManageVehicleTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Addvehicle Tcmv004 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Manage Vehicles",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageVehicleTest in test_vehicles.py"
    },
    {
        "id": "SUB-001",
        "key": "sub_001",
        "name": "Loginforcomplainttest Tcct01",
        "module": "Subscriptions & Support",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/support (TestComplaintTest)",
        "description": "Automated test case for Loginforcomplainttest Tcct01 under TestComplaintTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginforcomplainttest Tcct01 under TestComplaintTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforcomplainttest Tcct01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Subscriptions & Support",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestComplaintTest in test_subscriptions_complaints.py"
    },
    {
        "id": "SUB-002",
        "key": "sub_002",
        "name": "Createticket Tcct02",
        "module": "Subscriptions & Support",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/support (TestComplaintTest)",
        "description": "Automated test case for Createticket Tcct02 under TestComplaintTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Createticket Tcct02 under TestComplaintTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Createticket Tcct02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Subscriptions & Support",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestComplaintTest in test_subscriptions_complaints.py"
    },
    {
        "id": "SUB-003",
        "key": "sub_003",
        "name": "Backbuttonaftercreateticket Tcct03",
        "module": "Subscriptions & Support",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/support (TestComplaintTest)",
        "description": "Automated test case for Backbuttonaftercreateticket Tcct03 under TestComplaintTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Backbuttonaftercreateticket Tcct03 under TestComplaintTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Backbuttonaftercreateticket Tcct03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Subscriptions & Support",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestComplaintTest in test_subscriptions_complaints.py"
    },
    {
        "id": "SUB-004",
        "key": "sub_004",
        "name": "Loginformanagesubscription Tcms001",
        "module": "Subscriptions & Support",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/support (TestManageSubscriptionsTest)",
        "description": "Automated test case for Loginformanagesubscription Tcms001 under TestManageSubscriptionsTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Loginformanagesubscription Tcms001 under TestManageSubscriptionsTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginformanagesubscription Tcms001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Subscriptions & Support",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageSubscriptionsTest in test_subscriptions_complaints.py"
    },
    {
        "id": "SUB-005",
        "key": "sub_005",
        "name": "Verifypurchasedsubscription Tcmc002",
        "module": "Subscriptions & Support",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/support (TestManageSubscriptionsTest)",
        "description": "Automated test case for Verifypurchasedsubscription Tcmc002 under TestManageSubscriptionsTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Verifypurchasedsubscription Tcmc002 under TestManageSubscriptionsTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifypurchasedsubscription Tcmc002 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Subscriptions & Support",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageSubscriptionsTest in test_subscriptions_complaints.py"
    },
    {
        "id": "SUB-006",
        "key": "sub_006",
        "name": "Buymonthlysubscription Tcmc002",
        "module": "Subscriptions & Support",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/support (TestManageSubscriptionsTest)",
        "description": "Automated test case for Buymonthlysubscription Tcmc002 under TestManageSubscriptionsTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Buymonthlysubscription Tcmc002 under TestManageSubscriptionsTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Buymonthlysubscription Tcmc002 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Subscriptions & Support",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageSubscriptionsTest in test_subscriptions_complaints.py"
    },
    {
        "id": "SUB-007",
        "key": "sub_007",
        "name": "Buyyearlysubscription Tcmc003",
        "module": "Subscriptions & Support",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/support (TestManageSubscriptionsTest)",
        "description": "Automated test case for Buyyearlysubscription Tcmc003 under TestManageSubscriptionsTest in Charge_IN Android.",
        "steps": [
            "1. Open Charge_IN app.",
            "2. Execute Buyyearlysubscription Tcmc003 under TestManageSubscriptionsTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Buyyearlysubscription Tcmc003 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Subscriptions & Support",
        "platform": "Android",
        "type": "Functional",
        "locators": "backBtn, toolbar_title, submit_btn",
        "remarks": "Ported from TestManageSubscriptionsTest in test_subscriptions_complaints.py"
    }
]


CHARGEIN_ANDROID_TESTS = (
    CHARGEIN_ANDROID_TESTS
    + STAGING_SEVEN_MODULES_TESTS
)

# =====================================================================
# Sanity & Utilities (26 tests) for Charge_IN Android
# =====================================================================
SANITY_UTILITIES_TESTS = [
    {
        "id": "SAN-001",
        "key": "san_001",
        "name": "Findchargingstationfilter",
        "module": "General Mobile Features",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/sanity (TestFilterTest)",
        "description": "Sanity and utility test case Findchargingstationfilter under TestFilterTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Findchargingstationfilter under TestFilterTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Findchargingstationfilter completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestFilterTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-002",
        "key": "san_002",
        "name": "Connectorfilters",
        "module": "General Mobile Features",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/sanity (TestFilterTest)",
        "description": "Sanity and utility test case Connectorfilters under TestFilterTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Connectorfilters under TestFilterTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Connectorfilters completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestFilterTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-003",
        "key": "san_003",
        "name": "Findfavoritechargingstationfilter",
        "module": "General Mobile Features",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/sanity (TestFilterTest)",
        "description": "Sanity and utility test case Findfavoritechargingstationfilter under TestFilterTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Findfavoritechargingstationfilter under TestFilterTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Findfavoritechargingstationfilter completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestFilterTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-004",
        "key": "san_004",
        "name": "Findfrequentlyvisitedchargingstationfilter",
        "module": "General Mobile Features",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/sanity (TestFilterTest)",
        "description": "Sanity and utility test case Findfrequentlyvisitedchargingstationfilter under TestFilterTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Findfrequentlyvisitedchargingstationfilter under TestFilterTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Findfrequentlyvisitedchargingstationfilter completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestFilterTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-005",
        "key": "san_005",
        "name": "Loginfiltertest Tcf001",
        "module": "General Mobile Features",
        "priority": "P0",
        "associated_api": "com.mahendra.chargin:id/sanity (TestFilterTest)",
        "description": "Sanity and utility test case Loginfiltertest Tcf001 under TestFilterTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginfiltertest Tcf001 under TestFilterTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginfiltertest Tcf001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestFilterTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-006",
        "key": "san_006",
        "name": "Refundtestonwalletpage Tc08",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestChargerPageMiscellaneousTest)",
        "description": "Sanity and utility test case Refundtestonwalletpage Tc08 under TestChargerPageMiscellaneousTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Refundtestonwalletpage Tc08 under TestChargerPageMiscellaneousTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Refundtestonwalletpage Tc08 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestChargerPageMiscellaneousTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-007",
        "key": "san_007",
        "name": "Loginforcharging Tcmbc01",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestChargingTest)",
        "description": "Sanity and utility test case Loginforcharging Tcmbc01 under TestChargingTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginforcharging Tcmbc01 under TestChargingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforcharging Tcmbc01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestChargingTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-008",
        "key": "san_008",
        "name": "Stationchargintest Tcmbc02",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestChargingTest)",
        "description": "Sanity and utility test case Stationchargintest Tcmbc02 under TestChargingTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Stationchargintest Tcmbc02 under TestChargingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Stationchargintest Tcmbc02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestChargingTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-009",
        "key": "san_009",
        "name": "Stopchargingtest Tcmbc04",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestChargingTest)",
        "description": "Sanity and utility test case Stopchargingtest Tcmbc04 under TestChargingTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Stopchargingtest Tcmbc04 under TestChargingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Stopchargingtest Tcmbc04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestChargingTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-010",
        "key": "san_010",
        "name": "Searchandcharge Tcmbc04",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestChargingTest)",
        "description": "Sanity and utility test case Searchandcharge Tcmbc04 under TestChargingTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Searchandcharge Tcmbc04 under TestChargingTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Searchandcharge Tcmbc04 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestChargingTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-011",
        "key": "san_011",
        "name": "Setup",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestCodeFlowtest)",
        "description": "Sanity and utility test case Setup under TestCodeFlowtest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Setup under TestCodeFlowtest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Setup completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestCodeFlowtest in test_miscellaneous.py"
    },
    {
        "id": "SAN-012",
        "key": "san_012",
        "name": "Loginforchargermigration Tcbd001",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestMahindraServiceTest)",
        "description": "Sanity and utility test case Loginforchargermigration Tcbd001 under TestMahindraServiceTest for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginforchargermigration Tcbd001 under TestMahindraServiceTest.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginforchargermigration Tcbd001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestMahindraServiceTest in test_miscellaneous.py"
    },
    {
        "id": "SAN-013",
        "key": "san_013",
        "name": "Loginformapbasedchargingocpienduser Tcmbocpic01",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestPractise)",
        "description": "Sanity and utility test case Loginformapbasedchargingocpienduser Tcmbocpic01 under TestPractise for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginformapbasedchargingocpienduser Tcmbocpic01 under TestPractise.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginformapbasedchargingocpienduser Tcmbocpic01 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestPractise in test_miscellaneous.py"
    },
    {
        "id": "SAN-014",
        "key": "san_014",
        "name": "Mapstationocpichargintestamountbased Tcmbocpic02",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestPractise)",
        "description": "Sanity and utility test case Mapstationocpichargintestamountbased Tcmbocpic02 under TestPractise for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Mapstationocpichargintestamountbased Tcmbocpic02 under TestPractise.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Mapstationocpichargintestamountbased Tcmbocpic02 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestPractise in test_miscellaneous.py"
    },
    {
        "id": "SAN-015",
        "key": "san_015",
        "name": "Simulatortest",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestPractise)",
        "description": "Sanity and utility test case Simulatortest under TestPractise for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Simulatortest under TestPractise.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Simulatortest completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestPractise in test_miscellaneous.py"
    },
    {
        "id": "SAN-016",
        "key": "san_016",
        "name": "Bookinginvoice Tcbd002",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestPractise)",
        "description": "Sanity and utility test case Bookinginvoice Tcbd002 under TestPractise for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Bookinginvoice Tcbd002 under TestPractise.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Bookinginvoice Tcbd002 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestPractise in test_miscellaneous.py"
    },
    {
        "id": "SAN-017",
        "key": "san_017",
        "name": "Amountbasedchargingwithpaymentgateway Tccwpgu03",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestPractise)",
        "description": "Sanity and utility test case Amountbasedchargingwithpaymentgateway Tccwpgu03 under TestPractise for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Amountbasedchargingwithpaymentgateway Tccwpgu03 under TestPractise.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Amountbasedchargingwithpaymentgateway Tccwpgu03 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestPractise in test_miscellaneous.py"
    },
    {
        "id": "SAN-018",
        "key": "san_018",
        "name": "Simu",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestPractise)",
        "description": "Sanity and utility test case Simu under TestPractise for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Simu under TestPractise.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Simu completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestPractise in test_miscellaneous.py"
    },
    {
        "id": "SAN-019",
        "key": "san_019",
        "name": "Loginwithvalidcredentials Tclp001",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestPractise)",
        "description": "Sanity and utility test case Loginwithvalidcredentials Tclp001 under TestPractise for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Loginwithvalidcredentials Tclp001 under TestPractise.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Loginwithvalidcredentials Tclp001 completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestPractise in test_miscellaneous.py"
    },
    {
        "id": "SAN-020",
        "key": "san_020",
        "name": "Logintest",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestGroups)",
        "description": "Sanity and utility test case Logintest under TestGroups for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Logintest under TestGroups.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Logintest completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestGroups in test_miscellaneous.py"
    },
    {
        "id": "SAN-021",
        "key": "san_021",
        "name": "Bookingtest",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestGroups)",
        "description": "Sanity and utility test case Bookingtest under TestGroups for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Bookingtest under TestGroups.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Bookingtest completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestGroups in test_miscellaneous.py"
    },
    {
        "id": "SAN-022",
        "key": "san_022",
        "name": "Login",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestGroups)",
        "description": "Sanity and utility test case Login under TestGroups for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Login under TestGroups.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Login completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestGroups in test_miscellaneous.py"
    },
    {
        "id": "SAN-023",
        "key": "san_023",
        "name": "Login Variant",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestGroups)",
        "description": "Sanity and utility test case Login Variant under TestGroups for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Login Variant under TestGroups.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Login Variant completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestGroups in test_miscellaneous.py"
    },
    {
        "id": "SAN-024",
        "key": "san_024",
        "name": "Testsomething",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestGroups)",
        "description": "Sanity and utility test case Testsomething under TestGroups for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Testsomething under TestGroups.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Testsomething completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestGroups in test_miscellaneous.py"
    },
    {
        "id": "SAN-025",
        "key": "san_025",
        "name": "Createbooking",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestGroups)",
        "description": "Sanity and utility test case Createbooking under TestGroups for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Createbooking under TestGroups.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Createbooking completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestGroups in test_miscellaneous.py"
    },
    {
        "id": "SAN-026",
        "key": "san_026",
        "name": "Verifytransactiondetails",
        "module": "General Mobile Features",
        "priority": "P1",
        "associated_api": "com.mahendra.chargin:id/sanity (TestSoftAssertion)",
        "description": "Sanity and utility test case Verifytransactiondetails under TestSoftAssertion for Charge_IN Android.",
        "steps": [
            "1. Launch Charge_IN app.",
            "2. Execute Verifytransactiondetails under TestSoftAssertion.",
            "3. Assert expected state and UI components."
        ],
        "prerequisites": [
            "Charge_IN installed and configured."
        ],
        "expected_result": "Verifytransactiondetails completes successfully.",
        "actual_result": "Standing by for execution on Android device.",
        "status": "READY",
        "duration": "--",
        "phase": "Sanity & Utilities",
        "platform": "Android",
        "type": "Sanity",
        "locators": "autoCompleteTextViewMap, navigation_home, wallet_balance_txt",
        "remarks": "Ported from TestSoftAssertion in test_miscellaneous.py"
    }
]


CHARGEIN_ANDROID_TESTS = (
    CHARGEIN_ANDROID_TESTS
    + SANITY_UTILITIES_TESTS
)
