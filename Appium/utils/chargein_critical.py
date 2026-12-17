"""Charge_IN Android checks marked Critical (pytest marker `critical`).

These are the core user journeys: login/logout, sign-up entry, PIN rules, vehicles, the Available filter,
station detail back-navigation, route planning, booking history and invoice, support/complaints, profile,
legal documents, Contact Us and FAQ's. Run them locally with:

    pytest tests/android/device_checks -m critical --platform android

The Cockpit catalog sync turns the marker into the `critical` tag, which the Orchestrator's
"Critical only" filter uses. Keep this set in step with the Critical tags of the Robot suites.
"""
CRITICAL_CHECKS = frozenset({
    "LOG-001", "LOG-004", "LOG-006", "LOG-040",          # Login
    "SGN-041", "SGN-043",                                # Sign Up
    "CP-008", "CP-010",                                  # Change PIN
    "MV-001", "MV-013",                                  # Manage Vehicles
    "P3-020", "P3-021", "P3-030", "P3-040",              # Home map: Available filter, back to map, Busy colour
    "SR-004", "SR-006",                                  # Saved Route: plan and calculate a route
    "HIST-001", "HIST-014", "HIST-016",                  # History: tabs, completed bookings, invoice
    "ST-001", "ST-008",                                  # Support Ticket
    "CG-001", "CG-004",                                  # Complaint or Grievance
    "PRF-003", "PRF-004",                                # Edit Profile
    "LD-001", "LD-004",                                  # Legal Documents
    "CU-001",                                            # Contact Us
    "FAQ-001",                                           # FAQ's
})
