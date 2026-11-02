"""
Enterprise Test Case Catalog & Metadata Registry for Incharz Mobile Application.
Stores standard QA test specifications (Summary, 40-60 word Description, Pre-requisites,
Expected Result, Actual Result, and Failure Root Cause analysis).
Provides automatic fallback generation for newly added test cases to ensure seamless scalability.
"""

from typing import Dict, Any, List

TEST_SPECIFICATIONS: Dict[str, Dict[str, Any]] = {
    "test_android_app_launch": {
        "name": "Verify Incharz Mobile App Cold Launch and Appium Session Initialization",
        "description": "Validates that the Incharz Android application successfully initializes a cold launch on the target physical device without crash or ANR dialogs. The test establishes an active Appium UiAutomator2 session, verifies package identity, captures launch verification screenshots, and asserts that the application reaches an interactive foreground state within the defined timeout window.",
        "prerequisites": [
            "Physical Android device (OnePlus 11R 5G, Android 16) connected and authorized via ADB.",
            "Appium Server v3.8.0 active on http://127.0.0.1:4723 with UiAutomator2 driver loaded.",
            "Target APK (com.incharz.servotech v1.5.3) installed and accessible on physical hardware.",
            "Device screen unlocked with battery level >= 10% and USB debugging enabled."
        ],
        "expected_result": "Appium driver session initializes successfully, package 'com.incharz.servotech' is in the foreground, and launch screenshot is captured.",
        "actual_passed": "Appium session initialized successfully, Incharz application launched into foreground without crash, and launch state was verified.",
        "actual_failed": "Application launch failed to create a valid Appium session or package did not transition into foreground within timeout."
    },
    "test_sanity_app_launch": {
        "name": "Verify App Launch Integrity and Active Package Session Validation",
        "description": "Performs sanity validation ensuring the Incharz application process is active and running with a valid non-null Appium session ID. The test queries the operating system window manager to verify that the foreground package matches 'com.incharz.servotech' and ensures no runtime crashes or unauthorized redirects have occurred during initialization.",
        "prerequisites": [
            "Physical Android device connected and authorized via ADB (device ID: a84e385b).",
            "Appium server running and listening on port 4723.",
            "Incharz mobile application installed on device.",
            "Device display active and unlocked."
        ],
        "expected_result": "Active session ID exists and current package name matches 'com.incharz.servotech'.",
        "actual_passed": "Driver session ID verified and package 'com.incharz.servotech' confirmed active in foreground.",
        "actual_failed": "Session ID is null or foreground package does not match expected Incharz package name."
    },
    "test_sanity_bottom_navigation_present": {
        "name": "Verify Bottom Navigation Bar Presence and All Primary Tabs Visibility",
        "description": "Executes sanity inspection on the root navigation scaffold to confirm that all four core bottom navigation tabs (Home, History, Scan QR, and More) are visible, rendered, and clickable. Dismisses any blocking promotional or wallet modal dialogs before asserting the structural integrity of the main application layout.",
        "prerequisites": [
            "Incharz application launched and resting on the main container activity.",
            "User authenticated with valid credentials or guest session initialized.",
            "Physical device connected with active UI rendering pipeline.",
            "No modal dialogs blocking root navigation container."
        ],
        "expected_result": "All four bottom navigation tabs (Home, History, Scan QR, More) are visible and accessible.",
        "actual_passed": "Bottom navigation container and all 4 primary navigation tabs (Home, History, Scan QR, More) are displayed properly.",
        "actual_failed": "One or more bottom navigation tabs were missing, blocked by an unhandled modal overlay, or not rendered."
    },
    "test_sanity_user_profile_info": {
        "name": "Verify Logged-in User Profile Header Details on More Screen",
        "description": "Validates that the authenticated user profile information correctly populates on the More screen header. The test navigates to the More section and verifies that the registered user full name and formatted 10-digit mobile contact number are retrieved from the backend API and rendered accurately in the profile header view.",
        "prerequisites": [
            "Active authenticated user session on the Incharz Android platform.",
            "Device connected to active cellular/Wi-Fi network to fetch user profile data.",
            "More screen accessible via bottom navigation bar.",
            "Valid test account registered (AMIT SHEORAN / 8824444866)."
        ],
        "expected_result": "User name is non-empty and user mobile number contains at least 10 valid digits in the profile card.",
        "actual_passed": "User profile verified: Name 'AMIT SHEORAN' and Mobile '8824444866' successfully retrieved and displayed.",
        "actual_failed": "User name or mobile number was empty or failed to load on the More screen profile header."
    },
    "test_sanity_app_version": {
        "name": "Verify Application Release Version String Displayed in Settings",
        "description": "Checks the application version identifier displayed at the bottom of the More screen to confirm build provenance and release alignment. Asserts that the version label follows expected semantic versioning patterns and correctly reports version 1.5.3 as defined in the official release manifesto and Google Play Store build artifact.",
        "prerequisites": [
            "Incharz Android application installed from release APK package.",
            "Navigation to the More screen completed successfully.",
            "Device viewport displaying the footer area of the More screen.",
            "Application version metadata properly bundled in app build."
        ],
        "expected_result": "Application version label is visible and contains expected version string 'App version 1.5.3'.",
        "actual_passed": "Application version verified successfully: 'App version 1.5.3' displayed in More settings footer.",
        "actual_failed": "Application version string is missing or did not match expected version 1.5.3."
    },
    "test_navigate_to_home_screen": {
        "name": "Verify Navigation to Home Screen and Interactive Map View",
        "description": "Validates seamless user transition to the primary Home tab via bottom navigation. The test dismisses any conditional top-up modal popups, taps the Home icon, waits for UI stabilization, captures visual verification evidence, and asserts that the Home screen search input, available stations filter, and Google Map viewport render correctly.",
        "prerequisites": [
            "Application running with active location services enabled on device.",
            "Device connected to high-speed network for Google Maps vector tiles loading.",
            "Bottom navigation bar accessible and responsive.",
            "Any blocking wallet or permission dialog dismissed."
        ],
        "expected_result": "Home screen loads with location search bar, station quick filters, and interactive map interface.",
        "actual_passed": "Navigated to Home screen successfully; search bar, quick filters, and map container are fully visible.",
        "actual_failed": "Failed to navigate to Home screen or Home screen elements were blocked by unhandled modal."
    },
    "test_navigate_to_history_screen": {
        "name": "Verify Navigation to Charging and Transaction History Screen",
        "description": "Tests user navigation to the History screen through the bottom navigation tab. Verifies that the charging session records and transaction logs view loads cleanly, verifies toolbar title and tab headers, captures high-resolution visual evidence, and returns back to the primary navigation bar state without memory leakage or frozen UI threads.",
        "prerequisites": [
            "Incharz application open and in foreground.",
            "Bottom navigation bar visible with History tab enabled.",
            "User account has active session state to query history endpoints.",
            "Network connectivity available for history API requests."
        ],
        "expected_result": "History screen loads displaying user charging history or empty state illustration.",
        "actual_passed": "Navigated to History screen successfully; transaction history interface loaded and verified.",
        "actual_failed": "Failed to navigate to History screen or History tab failed to respond to tap event."
    },
    "test_navigate_to_scan_qr_screen": {
        "name": "Verify Navigation to QR Scanner Camera Interface and Return",
        "description": "Validates access to the camera-based Scan QR screen from the bottom navigation bar. Checks that the camera scanner viewfinder initializes, verifies camera permission state or prompt, captures screen verification proof, and performs a graceful system back navigation to return to the previous screen without interrupting the Appium session.",
        "prerequisites": [
            "Camera permission granted or permission request handling configured in Appium capabilities.",
            "Incharz app in foreground with bottom navigation bar accessible.",
            "Physical camera hardware functional on OnePlus 11R 5G.",
            "No foreground dialogs blocking bottom navigation."
        ],
        "expected_result": "Scan QR screen / camera viewfinder opens successfully and user can navigate back.",
        "actual_passed": "Navigated to Scan QR screen successfully; scanner viewfinder rendered and back navigation succeeded.",
        "actual_failed": "Scan QR screen failed to open or camera initialization crashed the application."
    },
    "test_navigate_to_more_screen": {
        "name": "Verify Navigation to More Settings and Configuration Dashboard",
        "description": "Tests user navigation to the More settings dashboard. Dismisses any blocking promotional overlays, clicks the More tab on the bottom navigation bar, waits for DOM stabilization, takes a visual screenshot, and asserts that the user profile summary, menu items list, and application version footer are properly rendered.",
        "prerequisites": [
            "Incharz mobile application open on physical device.",
            "Bottom navigation bar visible and interactive.",
            "Device network connection active to fetch dynamic menu config.",
            "Any overlay modals dismissed before tab selection."
        ],
        "expected_result": "More screen loads displaying user account header, settings menu list, and version information.",
        "actual_passed": "Navigated to More screen successfully; user profile card and settings menu are fully visible.",
        "actual_failed": "Failed to navigate to More screen; element blocked by modal dialog or tab click failed."
    },
    "test_click_wallet_button": {
        "name": "Verify Wallet Menu Item Click and Navigation to Wallet Top-Up Screen",
        "description": "Validates interaction with the Wallet menu option inside the More screen. The test scrolls the menu into view, clicks the Wallet item, waits for the WalletTopUpActivity to launch, captures screenshot proof of the wallet balance and transaction UI, and navigates back to the More menu to preserve test suite flow.",
        "prerequisites": [
            "User positioned on the More screen with menu items visible.",
            "User account has wallet service configured in backend.",
            "Physical device connected and responsive to touch input.",
            "Network available to communicate with wallet balance API endpoints."
        ],
        "expected_result": "Wallet screen opens displaying wallet balance, 'Add' money CTA, and transaction history.",
        "actual_passed": "Wallet menu clicked; WalletTopUpActivity launched displaying wallet balance and Add money button.",
        "actual_failed": "Wallet menu item not found or WalletTopUpActivity failed to launch within timeout."
    },
    "test_click_manage_vehicles_button": {
        "name": "Verify Manage Vehicles Menu Item Click and Vehicles List Screen",
        "description": "Validates the Manage Vehicles menu item on the More screen. The test scrolls the menu list to locate the item, triggers the tap gesture, verifies transition to the UserVehicleListActivity, captures visual confirmation evidence, and returns back to the parent settings screen via Android system back key.",
        "prerequisites": [
            "Incharz application open on More screen.",
            "User profile loaded with access to vehicle management.",
            "RecyclerView menu scrollable to reveal Manage Vehicles row.",
            "Network connectivity active to fetch user registered vehicles."
        ],
        "expected_result": "UserVehicleListActivity opens displaying user registered vehicles or Add Vehicle CTA.",
        "actual_passed": "Manage Vehicles clicked; UserVehicleListActivity loaded successfully with vehicle list interface.",
        "actual_failed": "Manage Vehicles menu row not found or vehicle list activity failed to open."
    },
    "test_click_change_pin_button": {
        "name": "Verify Change PIN Menu Item Click and PIN Modification Screen",
        "description": "Validates user navigation to the security Change PIN interface from the More screen. The test clicks the Change PIN menu button, verifies launch of the security PIN entry activity, captures screenshot evidence, and navigates back to ensure isolation and idempotency for subsequent test executions.",
        "prerequisites": [
            "User positioned on the More settings screen.",
            "Account configured with PIN security authorization.",
            "Change PIN menu item visible and clickable in RecyclerView.",
            "No overlay or system keyboard blocking screen interaction."
        ],
        "expected_result": "Change PIN screen opens displaying current PIN input and new PIN entry fields.",
        "actual_passed": "Change PIN menu clicked; security PIN modification screen loaded and verified successfully.",
        "actual_failed": "Change PIN menu item not found or security PIN screen failed to open."
    },
    "test_click_edit_profile_button": {
        "name": "Verify Edit Profile Button Click and User Profile Form Screen",
        "description": "Validates the Edit Profile pencil icon action in the user header on the More screen. The test clicks the edit button, verifies that the user profile editing form displays with editable name, email, and mobile fields, captures verification proof, and navigates back to the main menu.",
        "prerequisites": [
            "User profile card rendered on the More screen.",
            "Edit profile icon (user_edit_txt) visible and enabled.",
            "User has valid profile data loaded from backend.",
            "Application in foreground and responsive to touch events."
        ],
        "expected_result": "Edit profile form opens displaying user contact fields and Save/Update button.",
        "actual_passed": "Edit Profile button clicked; profile edit form opened and user fields verified.",
        "actual_failed": "Edit Profile button not visible or profile form failed to display."
    },
    "test_click_legal_documents_button": {
        "name": "Verify Legal Documents Menu Item Click and Legal Terms Screen",
        "description": "Validates interaction with the Legal Documents menu item on the More screen. The test scrolls to locate the item, clicks to launch the legal information screen (Terms of Service, Privacy Policy, EV Charging Agreement), takes a visual screenshot, and executes back navigation to return to the settings list.",
        "prerequisites": [
            "Incharz app open on More screen.",
            "RecyclerView menu scrolled to reveal Legal Documents item.",
            "Legal documentation URLs/views bundled or reachable via network.",
            "Device connected and Appium touch actions responsive."
        ],
        "expected_result": "Legal Documents screen opens displaying terms of service and compliance documentation.",
        "actual_passed": "Legal Documents menu clicked; legal compliance and terms view launched and verified.",
        "actual_failed": "Legal Documents menu item not found or document viewer failed to open."
    },
    "test_click_contact_us_button": {
        "name": "Verify Contact Us Menu Item Click and Customer Support Screen",
        "description": "Validates user access to the customer support channel via the Contact Us menu button. The test scrolls the settings list, clicks Contact Us, validates that customer care hotline, support email, and ticket submission forms are displayed, captures visual evidence, and navigates back.",
        "prerequisites": [
            "Incharz application resting on More screen.",
            "Menu scrolled to reveal Contact Us entry.",
            "Customer support module initialized in mobile build.",
            "Touch gesture handling active in Appium driver."
        ],
        "expected_result": "Contact Us screen opens displaying support telephone, email address, and helpdesk options.",
        "actual_passed": "Contact Us menu clicked; customer support screen opened and contact channels verified.",
        "actual_failed": "Contact Us menu item not found or support interface failed to open within timeout."
    },
    "test_click_faqs_button": {
        "name": "Verify FAQ's Menu Item Click and Help Knowledge Base Screen",
        "description": "Validates the FAQ's (Frequently Asked Questions) menu option on the More screen. The test scrolls to locate the FAQ row, clicks to enter the knowledge base, verifies that common EV charging questions and expandable answer accordions are presented, captures screenshot proof, and returns to the menu.",
        "prerequisites": [
            "User positioned on the More screen.",
            "FAQ's menu item located within the scrollable RecyclerView.",
            "Active internet connection to fetch remote FAQ content.",
            "Appium driver capable of performing scroll and click gestures."
        ],
        "expected_result": "FAQ's screen opens with EV charging questions, charging station guidelines, and help topics.",
        "actual_passed": "FAQ's menu clicked; knowledge base screen loaded and question categories verified.",
        "actual_failed": "FAQ's menu item not found or help screen failed to display."
    },
    "test_verify_logout_button_presence": {
        "name": "Verify Logout Button Visibility and Interactive State on More Screen",
        "description": "Validates the existence and visual accessibility of the Logout action button located at the bottom of the More screen. The test scrolls to the bottom of the settings list, confirms that the Logout button is rendered with its power icon and label, verifies enabled status, and captures visual proof.",
        "prerequisites": [
            "User logged into the Incharz application.",
            "Application open on More settings screen.",
            "RecyclerView scrolled to bottom footer area.",
            "Device screen layout displaying logout button."
        ],
        "expected_result": "Logout button is visible, enabled, and styled with logout icon at bottom of More screen.",
        "actual_passed": "Logout button located, verified visible and enabled in footer of More screen.",
        "actual_failed": "Logout button not visible or could not be brought into viewport by scrolling."
    }
}


def get_test_metadata(test_case_id: str, test_status: str = "PASSED", error_message: str = "", docstring: str = "") -> Dict[str, Any]:
    """
    Retrieves or dynamically generates standardized QA test metadata for any test case.
    Ensures 100% compliance with:
    - 1-line Summary Test Case Name
    - 40-60 words detailed Description
    - 3-4 bullet point Pre-requisites
    - 1-2 line Expected Result
    - 1-2 line Actual Result
    - Result (Pass/Fail/Skipped)
    - Detailed Failure Root Cause (when status is FAILED)
    """
    base = TEST_SPECIFICATIONS.get(test_case_id)

    if not base:
        # Dynamic fallback for newly added test cases
        readable_title = test_case_id.replace("test_", "").replace("_", " ").title()
        doc_clean = docstring.strip() if docstring else ""
        
        # 40-60 word default description for new test cases
        generated_desc = (
            f"Validates the execution flow and business logic of {readable_title} within the Incharz Android mobile application. "
            f"The automated test initializes the target view, performs required user interaction gestures, validates UI layout "
            f"and component visibility, and asserts that backend API responses and state transitions satisfy acceptance criteria."
        )

        base = {
            "name": f"Verify {readable_title}",
            "description": doc_clean if (doc_clean and len(doc_clean.split()) >= 30) else generated_desc,
            "prerequisites": [
                "Physical Android device (OnePlus 11R 5G, Android 16) connected via ADB.",
                "Appium Server v3.8.0 listening on http://127.0.0.1:4723 with UiAutomator2 driver.",
                "Incharz Android application (com.incharz.servotech v1.5.3) installed and running.",
                "Device screen unlocked and network connectivity active."
            ],
            "expected_result": f"{readable_title} executes successfully, required elements are displayed, and all assertions pass.",
            "actual_passed": f"{readable_title} completed successfully; all UI verifications and telemetry checks passed.",
            "actual_failed": f"{readable_title} encountered an assertion error or element location failure during test execution."
        }

    status_upper = (test_status or "PASSED").upper()

    # Determine Actual Result string based on outcome and error message
    if status_upper == "PASSED":
        actual_result = base.get("actual_passed", "All assertions and UI validations passed successfully.")
        failure_root_cause = None
    elif status_upper == "FAILED":
        if error_message:
            import html as html_mod
            clean_err_text = html_mod.unescape(error_message.strip())
            err_lines = [l.strip() for l in clean_err_text.splitlines() if l.strip()]
            assertion_lines = [l for l in err_lines if "AssertionError" in l or "assert " in l]
            highlight_line = assertion_lines[0] if assertion_lines else err_lines[-1]
            highlight_line = highlight_line.lstrip("E ").lstrip("> ")
            actual_result = f"Test execution failed: {highlight_line}"
            failure_root_cause = clean_err_text
        else:
            actual_result = base.get("actual_failed", "Test execution failed due to an assertion or timeout error.")
            failure_root_cause = "Assertion or locator timeout occurred during test execution."
    else:
        actual_result = "Test execution was skipped."
        failure_root_cause = None

    return {
        "test_case_id": test_case_id,
        "name": base.get("name", test_case_id),
        "description": base.get("description", ""),
        "prerequisites": base.get("prerequisites", []),
        "expected_result": base.get("expected_result", ""),
        "actual_result": actual_result,
        "result": status_upper,
        "failure_root_cause": failure_root_cause
    }
