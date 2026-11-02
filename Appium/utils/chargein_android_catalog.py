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

CHARGEIN_ANDROID_TESTS = LOGIN_TESTS + PROFILE_TESTS + HISTORY_BOOKING_TESTS + MANAGE_VEHICLES_TESTS + CHANGE_PIN_TESTS + LEGAL_DOCUMENTS_TESTS + SAVED_ROUTES_TESTS + CHARGEIN_PHASE3_TESTS



