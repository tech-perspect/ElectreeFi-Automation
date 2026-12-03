"""
Report-ready test case specs for Charge_IN Android device checks.

Each entry fills the 9-field test case format used in the new_format report and Excel export:
  S.No (from run order) | Test Case ID | Module Name (max 3 words) | Title (10-15 words) |
  Description (about 100-120 words) | Steps (5-7 lines, max 12 words each) |
  Expected Result (10-20 words) | Actual Result (from the real run) | Result (Pass/Fail/Skipped)

The text describes exactly what utils/chargein_phase3_runner.check() does for that id, so the
report matches the real execution. Validate with:  python tools/validate_qa_specs.py
"""

_OPEN = ["Sign in to the Charge_IN app with the test account.",
         "Open More from the bottom bar, then tap Change PIN."]

CHANGE_PIN_QA = {
    "CP-001": {
        "tc_id": "TC001", "module": "Change PIN",
        "title": "Verify Change PIN screen shows header, three PIN fields, Clear and Submit buttons",
        "description": (
            "This test confirms that the Change PIN screen of the Charge_IN Android app opens correctly and shows every "
            "element a user needs to change their PIN. The user is already signed in with the test account. The test "
            "opens the screen from the More menu and checks the screen header, the Current PIN, New PIN and Re-enter New "
            "PIN input fields, and the Clear and Submit buttons. All six elements must be present and visible on the "
            "screen. If any element is missing, the user cannot complete a PIN change, so this test acts as the basic "
            "health check for the whole Change PIN module before the validation tests run."),
        "steps": _OPEN + ["Check the screen header reads Change PIN.",
                          "Check Current PIN, New PIN and Re-enter PIN fields are visible.",
                          "Check the Clear and Submit buttons are visible."],
        "expected_result": "Change PIN screen opens with its header, three PIN fields, and the Clear and Submit buttons visible.",
    },
    "CP-002": {
        "tc_id": "TC002", "module": "Change PIN",
        "title": "Verify Clear button empties the Current, New and Re-enter PIN fields together",
        "description": (
            "This test checks the Clear button on the Change PIN screen. A user who makes a mistake while typing should be "
            "able to reset the whole form with one tap. The test opens the Change PIN screen, types 1234 into the Current "
            "PIN field and 5678 into both the New PIN and Re-enter New PIN fields, and then taps Clear. After the tap it "
            "reads all three fields again. Every field must be completely empty, with no digits left behind. The "
            "screenshot is taken right after Clear, so it shows the empty form. No PIN is submitted in this test, so the "
            "account PIN is never changed."),
        "steps": _OPEN + ["Enter 1234 in the Current PIN field.",
                          "Enter 5678 in the New PIN and Re-enter PIN fields.",
                          "Tap the Clear button.",
                          "Check that all three PIN fields are empty."],
        "expected_result": "After tapping Clear, the Current, New and Re-enter PIN fields are all empty with no digits left.",
    },
    "CP-003": {
        "tc_id": "TC003", "module": "Change PIN",
        "title": "Verify Submit is blocked when all three PIN fields on Change PIN are empty",
        "description": (
            "This test checks that the app does not accept an empty Change PIN form. A user might tap Submit by mistake "
            "before typing anything. The test opens the Change PIN screen, taps Clear so that the Current, New and "
            "Re-enter PIN fields are all empty, and then taps Submit. The app must stop the request on the phone, show a "
            "message asking for the current PIN, and keep the Change PIN screen open. The screenshot is taken a moment "
            "after Submit so that the validation message is visible. The account PIN is never changed by this test, "
            "because the form is empty and cannot be submitted to the server."),
        "steps": _OPEN + ["Tap Clear so all three PIN fields are empty.",
                          "Tap the Submit button.",
                          "Check a message asks for the current PIN.",
                          "Check the Change PIN screen stays open."],
        "expected_result": "Submit is blocked, a message asks for the current PIN, and the Change PIN screen stays open.",
    },
    "CP-004": {
        "tc_id": "TC004", "module": "Change PIN",
        "title": "Verify Submit is blocked when the Current PIN has fewer than four digits",
        "description": (
            "This test checks the minimum length rule for the Current PIN field. A Charge_IN PIN always has four digits, "
            "so a shorter value must be rejected before anything is sent to the server. The test opens the Change PIN "
            "screen, clears the form, types only two digits (12) into the Current PIN field, leaves the other fields "
            "empty, and taps Submit. The app must block the request, show a message asking for a valid current PIN, and "
            "keep the Change PIN screen open. The screenshot is captured right after Submit to show the message. The "
            "account PIN stays unchanged because the request never reaches the server."),
        "steps": _OPEN + ["Tap Clear, then enter 12 in the Current PIN field.",
                          "Leave the New PIN and Re-enter PIN fields empty.",
                          "Tap the Submit button.",
                          "Check a message asks for a valid current PIN."],
        "expected_result": "A two-digit Current PIN is rejected with a validation message and the Change PIN screen stays open.",
    },
    "CP-005": {
        "tc_id": "TC005", "module": "Change PIN",
        "title": "Verify Submit is blocked when the New PIN field is left empty",
        "description": (
            "This test checks that the New PIN field is mandatory. A user who fills in only the current PIN must not be "
            "able to submit the form. The test opens the Change PIN screen, clears the form, enters 1234 in the Current "
            "PIN field, leaves both the New PIN and Re-enter New PIN fields empty, and taps Submit. The app must block "
            "the request, show a message asking for the new PIN, and keep the Change PIN screen open. The screenshot is "
            "taken just after Submit so the message is visible. Because the request is blocked on the phone, the account "
            "PIN is not changed."),
        "steps": _OPEN + ["Tap Clear, then enter 1234 in the Current PIN field.",
                          "Leave the New PIN and Re-enter PIN fields empty.",
                          "Tap the Submit button.",
                          "Check a message asks for the new PIN."],
        "expected_result": "Submit is blocked with a message asking for the new PIN, and the Change PIN screen stays open.",
    },
    "CP-006": {
        "tc_id": "TC006", "module": "Change PIN",
        "title": "Verify Submit is blocked when the New PIN has fewer than four digits",
        "description": (
            "This test checks the minimum length rule for the New PIN field. A new PIN shorter than four digits would be "
            "weak and does not match the app's PIN format, so it must be rejected. The test opens the Change PIN screen, "
            "clears the form, enters 1234 in the Current PIN field and only two digits (56) in the New PIN field, and "
            "taps Submit. The app must block the request, show a message asking for a valid new PIN, and keep the "
            "Change PIN screen open. The screenshot is captured right after Submit. The account PIN is not changed "
            "because the form fails the check on the phone."),
        "steps": _OPEN + ["Tap Clear, then enter 1234 in the Current PIN field.",
                          "Enter 56 in the New PIN field.",
                          "Tap the Submit button.",
                          "Check a message asks for a valid new PIN."],
        "expected_result": "A two-digit New PIN is rejected with a validation message and the Change PIN screen stays open.",
    },
    "CP-007": {
        "tc_id": "TC007", "module": "Change PIN",
        "title": "Verify Submit is blocked when the Re-enter New PIN field is left empty",
        "description": (
            "This test checks that the user must confirm the new PIN by typing it a second time. Without this "
            "confirmation, a typing mistake could lock the user out of their account. The test opens the Change PIN "
            "screen, clears the form, enters 1234 in the Current PIN field and 5678 in the New PIN field, leaves the "
            "Re-enter New PIN field empty, and taps Submit. The app must block the request, show a message asking the "
            "user to re-enter the new PIN, and keep the Change PIN screen open. The screenshot is taken right after "
            "Submit. The account PIN is not changed."),
        "steps": _OPEN + ["Tap Clear, then enter 1234 as the Current PIN.",
                          "Enter 5678 as the New PIN, leave Re-enter PIN empty.",
                          "Tap the Submit button.",
                          "Check a message asks to re-enter the new PIN."],
        "expected_result": "Submit is blocked with a message to re-enter the new PIN, and the Change PIN screen stays open.",
    },
    "CP-008": {
        "tc_id": "TC008", "module": "Change PIN",
        "title": "Verify Submit is blocked when New PIN and Re-enter New PIN do not match",
        "description": (
            "This test checks that the two new PIN entries must match. If they differ, the user may not know which PIN "
            "was saved and could be locked out. The test opens the Change PIN screen, clears the form, enters 1234 in "
            "the Current PIN field, 5678 in the New PIN field and a different value, 8765, in the Re-enter New PIN field, "
            "and taps Submit. The app must block the request, show the message that the new PIN is not matching, and "
            "keep the Change PIN screen open. The screenshot is captured right after Submit. The account PIN is not "
            "changed by this test."),
        "steps": _OPEN + ["Tap Clear, then enter 1234 as the Current PIN.",
                          "Enter 5678 as New PIN and 8765 as Re-enter PIN.",
                          "Tap the Submit button.",
                          "Check a message says the new PIN is not matching."],
        "expected_result": "Mismatched PINs are rejected with a 'New PIN is not matching' message and the screen stays open.",
    },
    "CP-009": {
        "tc_id": "TC009", "module": "Change PIN",
        "title": "Verify the app rejects a New PIN that is the same as the Current PIN",
        "description": (
            "This test checks the rule that a new PIN must be different from the current PIN. Allowing the same PIN would "
            "make the change pointless and weakens account security. The test opens the Change PIN screen, clears the "
            "form, and enters 1234 in all three fields: Current PIN, New PIN and Re-enter New PIN. It then taps Submit. "
            "The app must block the request, show a message that the new PIN and current PIN cannot be the same, and keep "
            "the Change PIN screen open. The screenshot is captured right after Submit. The account PIN is not changed "
            "by this test."),
        "steps": _OPEN + ["Tap Clear, then enter 1234 in all three PIN fields.",
                          "Tap the Submit button.",
                          "Check a message says the PINs cannot be the same.",
                          "Check the Change PIN screen stays open."],
        "expected_result": "A New PIN equal to the Current PIN is rejected with a message and the screen stays open.",
    },
    "CP-010": {
        "tc_id": "TC010", "module": "Change PIN",
        "title": "Verify the PIN change is rejected when a wrong Current PIN is entered",
        "description": (
            "This test checks that only a user who knows the current PIN can change it. The test opens the Change PIN "
            "screen, clears the form, enters a wrong current PIN (9999) and a valid new PIN (5678) in both new PIN "
            "fields, and taps Submit. Because the form itself is valid, the request goes to the server, which must refuse "
            "it because the current PIN is wrong. The app must show a message asking for the correct current PIN and keep "
            "the Change PIN screen open. The screenshot is captured right after Submit. The account PIN is not changed, "
            "because the server rejects the request."),
        "steps": _OPEN + ["Tap Clear, then enter 9999 as the Current PIN.",
                          "Enter 5678 in the New PIN and Re-enter PIN fields.",
                          "Tap the Submit button and wait for the response.",
                          "Check a message asks for the correct current PIN."],
        "expected_result": "The server refuses the wrong Current PIN, a message is shown, and the PIN stays unchanged.",
    },
    "CP-011": {
        "tc_id": "TC011", "module": "Change PIN",
        "title": "Verify eye icons show and hide the digits in all three PIN fields",
        "description": (
            "This test checks the show and hide (eye) icons on the Change PIN screen. PIN digits are hidden by default so "
            "that nobody nearby can read them, and the user can tap the eye icon to check what was typed. The test opens "
            "the Change PIN screen, enters 1234, 5678 and 5678 in the three fields, and taps the eye icon next to each "
            "field. It then reads the fields and confirms that all three now show plain digits instead of dots. The "
            "screenshot is taken while the digits are visible. Finally the test taps the icons again to hide the digits "
            "and clears the form without submitting it."),
        "steps": _OPEN + ["Enter 1234, 5678 and 5678 in the three PIN fields.",
                          "Tap the eye icon next to each PIN field.",
                          "Check all three fields now show plain digits.",
                          "Tap the eye icons again to hide the digits."],
        "expected_result": "Tapping each eye icon shows the digits in all three PIN fields; tapping again hides them.",
    },
    "CP-012": {
        "tc_id": "TC012", "module": "Change PIN",
        "title": "Verify each PIN field accepts a maximum of four digits when six are typed",
        "description": (
            "This test checks the maximum length of the PIN fields. A Charge_IN PIN has exactly four digits, so each field "
            "should stop accepting input after the fourth digit. The test opens the Change PIN screen, clears the form, "
            "and types six digits (123456) into the Current PIN, New PIN and Re-enter New PIN fields. It then reads the "
            "length of the value in each field. Every field must hold four digits or fewer. The screenshot is taken right "
            "after typing, before the form is cleared, so it shows the filled fields. Nothing is submitted, so the account "
            "PIN is not changed."),
        "steps": _OPEN + ["Tap Clear to empty all three PIN fields.",
                          "Type 123456 in the Current, New and Re-enter PIN fields.",
                          "Read the length of the value in each field.",
                          "Check no field holds more than four digits."],
        "expected_result": "Each PIN field keeps at most four digits even when six digits are typed into it.",
    },
    "CP-013": {
        "tc_id": "TC013", "module": "Change PIN",
        "title": "Verify the Back button on Change PIN screen returns the user to More menu",
        "description": (
            "This test checks that the user can leave the Change PIN screen safely without changing anything. The test "
            "opens the Change PIN screen from the More menu and taps the Back arrow in the top left corner of the screen. "
            "The app must close the Change PIN screen and return to the main screen with the More menu, without a crash, "
            "a freeze or an error message. The screenshot is taken after the Back tap, so it shows the screen the user "
            "lands on. No PIN is entered or submitted in this test, so the account PIN stays the same."),
        "steps": _OPEN + ["Tap the Back arrow at the top left of the screen.",
                          "Wait for the previous screen to load.",
                          "Check the app shows the More menu screen."],
        "expected_result": "Tapping Back closes the Change PIN screen and returns the user to the More menu without errors.",
    },
}

try:
    from utils.chargein_qa_specs_auth import AUTH_QA          # Sign Up + Login
except ImportError:  # pragma: no cover - imported without the Appium root on sys.path
    from chargein_qa_specs_auth import AUTH_QA

try:
    from utils.chargein_qa_specs_mv import MV_QA              # Manage Vehicles
except ImportError:  # pragma: no cover
    from chargein_qa_specs_mv import MV_QA

try:
    from utils.chargein_qa_specs_support import SUPPORT_QA    # Contact Us, FAQ's, Complaint, Support Ticket
except ImportError:  # pragma: no cover
    from chargein_qa_specs_support import SUPPORT_QA

try:
    from utils.chargein_home_cases import HOME_QA             # Homepage (11 modules, not automated yet)
except ImportError:  # pragma: no cover
    from chargein_home_cases import HOME_QA

QA_SPECS = {**CHANGE_PIN_QA, **AUTH_QA, **MV_QA, **SUPPORT_QA, **HOME_QA}
