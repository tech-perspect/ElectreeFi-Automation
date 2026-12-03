"""
Report-ready 9-field specs for the Charge_IN Android Sign Up and Login device checks
(utils/chargein_phase3_runner._check_auth). Same rules as chargein_qa_specs.py; validate with
    python tools/validate_qa_specs.py
Every description states what the check really does on the phone (verified on vivo V2143, app 1.0.10).
"""

_SU = ["Open the Charge_IN app while logged out.", "On the Login screen, tap Sign Up."]
_LG = ["Open the Charge_IN app while logged out."]
_PIN = ["Open the Charge_IN app while logged out.", "Enter the registered test mobile number and tap Login."]
_SKIP_STEPS = ["Read the test case scope and its preconditions.",
               "Confirm the required screen or data is not available.",
               "Record the case as Skipped with the reason.",
               "Plan the case as a manual or end-to-end run.",
               "Keep the case in the module for traceability."]
_NA_STEPS = ["Open the Charge_IN app while logged out.", "On the Login screen, tap Sign Up.",
             "Check the fields shown on the Registration screen.",
             "Confirm the field needed by this case is not present.",
             "Record the case as Skipped, not applicable to Charge_IN."]


def _sp(n, module, title, description, steps, expected):
    return {"tc_id": f"TC{n:03d}", "module": module, "title": title, "description": description,
            "steps": steps, "expected_result": expected}


def _na_name(n, what):
    return _sp(n, "Sign Up",
               f"Verify Sign Up {what} case is not applicable to Charge_IN",
               ("This case comes from the older ElectreeFi Java suite, where the registration form has a Name field. The "
                f"original case checks {what}. The Charge_IN Android app uses a shorter registration form that asks only for "
                "the mobile number, the agree checkbox for the policies, and the Register button. There is no Name field on "
                "the Charge_IN Registration screen, so this check cannot be performed in this app. The case is kept in the "
                "Sign Up module for traceability with the original suite and is reported as Skipped with a clear reason, never "
                "as a pass, so the report stays honest about what was really tested on the phone."),
               _NA_STEPS,
               "Case is reported as Skipped because the Charge_IN Registration screen has no Name field to test.")


_SKIP_OTP_DESC = (
    "The test needs a brand-new mobile number that has never been registered, plus the real one-time password that the "
    "server sends to that number by SMS. The shared test phone has no spare SIM card, and the OTP cannot be read "
    "automatically, so the case cannot run unattended. It is reported as Skipped with this reason, never as a pass. To "
    "run it, a tester uses a fresh number, types the OTP by hand, and records the result as a manual or end-to-end case.")
_SKIP_CMS_DESC = (
    "The test depends on an account created by the OTP sign-up flow, which needs a new number and a real SMS, and then "
    "on deleting that account in the CMS web portal. Both steps fall outside the phone-only automation, so the case is "
    "reported as Skipped with this reason, never as a pass. It belongs in the end-to-end suite, where the web portal and "
    "the app are tested together with a dedicated, disposable test number that the team can register, "
    "verify and delete again on every run without touching real customer data.")


def _skip(n, module, title, intro, desc, expected):
    return _sp(n, module, title, f"{intro} {desc}", _SKIP_STEPS, expected)


SIGN_UP_QA = {
    "SGN-001": _skip(1, "Sign Up", "Verify new user registration with Set PIN and OTP verification completes",
                     "This case covers the full sign-up of a new user: enter a new mobile number, accept the policies, "
                     "choose YES to set a PIN, set the PIN, and verify the OTP.", _SKIP_OTP_DESC,
                     "Case is reported as Skipped because it needs a new number and its real OTP SMS."),
    "SGN-002": _skip(2, "Sign Up", "Verify a newly registered user can log in with the configured PIN",
                     "This case logs in with the account created in SGN-001 and the PIN set during that sign-up.",
                     _SKIP_OTP_DESC, "Case is reported as Skipped because it needs the account created by an OTP sign-up."),
    "SGN-003": _skip(3, "Sign Up", "Verify the test account created by sign-up is deleted from the CMS portal",
                     "This case removes the account created during SGN-001 so the next run can register it again.",
                     _SKIP_CMS_DESC, "Case is reported as Skipped because it needs an OTP-created account and CMS deletion."),
    "SGN-004": _skip(4, "Sign Up", "Verify new user registration choosing NOT NOW for PIN, then OTP verification",
                     "This case covers sign-up where the user chooses NOT NOW on the Set a PIN dialog and verifies the OTP.",
                     _SKIP_OTP_DESC, "Case is reported as Skipped because it needs a new number and its real OTP SMS."),
    "SGN-005": _skip(5, "Sign Up", "Verify a user registered without a PIN can log in with OTP",
                     "This case logs in with the account created in SGN-004, which has no PIN and must use an OTP.",
                     _SKIP_OTP_DESC, "Case is reported as Skipped because it needs the OTP account and its real SMS."),
    "SGN-006": _skip(6, "Sign Up", "Verify the OTP-only test account is deleted from the CMS portal",
                     "This case removes the account created in SGN-004 so the next run can register it again.",
                     _SKIP_CMS_DESC, "Case is reported as Skipped because it needs an OTP-created account and CMS deletion."),
    "SGN-007": _sp(7, "Sign Up", "Verify Register is blocked for a mobile number shorter than ten digits",
                   ("This test checks that the Registration screen refuses a mobile number that is too short. The app is "
                    "opened while logged out, and the Sign Up link on the Login screen opens Registration. The test types "
                    "the five-digit number 98765, ticks the agree checkbox, and taps Register. The app must reject the "
                    "number on the phone, show the message Enter a valid 10-digit mobile number, and keep the Registration "
                    "screen open. The message is read from the Android toast itself, and the screenshot is taken while the "
                    "message is on screen. No request is sent to the server and no account is created by this test."),
                   _SU + ["Type 98765 in the Mobile Number field.", "Tick the agree checkbox.", "Tap the Register button.",
                          "Check the message asks for a valid 10-digit number."],
                   "App shows Enter a valid 10-digit mobile number and stays on the Registration screen."),
    "SGN-008": _sp(8, "Sign Up", "Verify the Registration mobile field accepts no more than ten digits",
                   ("This test checks the length limit of the Mobile Number field on the Registration screen. A user may "
                    "paste or type a number that is too long. The app is opened while logged out, and Sign Up opens the "
                    "Registration screen. The test types fourteen digits, 98765432101234, into the Mobile Number field and "
                    "then reads back what the field holds. The field must keep exactly ten digits and drop the rest, so the "
                    "value becomes 9876543210. The test does not tap Register, so nothing is sent to the server. The "
                    "screenshot is taken right after typing and shows the trimmed ten-digit value in the field."),
                   _SU + ["Type 98765432101234 in the Mobile Number field.", "Read the value kept in the field.",
                          "Check the field holds exactly ten digits."],
                   "Mobile Number field keeps only the first ten digits, 9876543210, and ignores the extra digits."),
    "SGN-009": _sp(9, "Sign Up", "Verify Register is blocked and a message shown when mobile number is blank",
                   ("This test checks that a user cannot register without entering a mobile number. The app is opened "
                    "while logged out, and the Sign Up link opens the Registration screen. The test clears the Mobile "
                    "Number field so it is empty, ticks the agree checkbox, and taps Register. The app must stop the "
                    "request on the phone, show the message Mobile number is required, and keep the Registration screen "
                    "open. The message is read from the Android toast, and the screenshot is taken while it is visible. "
                    "Because the form is incomplete, nothing is sent to the server and no account or OTP is created."),
                   _SU + ["Leave the Mobile Number field empty.", "Tick the agree checkbox.", "Tap the Register button.",
                          "Check the message says Mobile number is required."],
                   "App shows Mobile number is required and stays on the Registration screen without sending anything."),
    "SGN-010": _sp(10, "Sign Up", "Verify the Registration mobile field rejects letters and keeps only digits",
                   ("This test checks that the Mobile Number field on the Registration screen accepts digits only. The app "
                    "is opened while logged out, and Sign Up opens Registration. The test types the mixed value 98AB54CD21. "
                    "The field must drop the letters and keep only the digits, which gives 985421. The test then ticks the "
                    "agree checkbox and taps Register. Because six digits are not a valid number, the app must show Enter "
                    "a valid 10-digit mobile number and stay on the Registration screen. The screenshot is taken while the "
                    "message is visible and shows the digits-only value. Nothing is sent to the server."),
                   _SU + ["Type 98AB54CD21 in the Mobile Number field.", "Check the field kept only the digits.",
                          "Tick the agree checkbox and tap Register.", "Check the valid 10-digit number message appears."],
                   "Field keeps only digits 985421 and Register shows Enter a valid 10-digit mobile number."),
    "SGN-011": _sp(11, "Sign Up", "Verify the Registration mobile field removes a space typed in the middle",
                   ("This test checks how the Mobile Number field handles a space inside the number. Users sometimes type a "
                    "number in two groups. The app is opened while logged out, and Sign Up opens the Registration screen. "
                    "The test types 98765 43210, with one space between the two groups of five digits, and then reads back "
                    "the field value. The field must not keep the space; it must hold the clean ten-digit number "
                    "9876543210. The test does not tap Register, so nothing is sent to the server. The screenshot is taken "
                    "right after typing and shows the cleaned value in the Mobile Number field."),
                   _SU + ["Type 98765 43210 with a space in the middle.", "Read the value kept in the field.",
                          "Check the field holds 9876543210 without spaces."],
                   "Mobile Number field removes the middle space and keeps the clean ten-digit number 9876543210."),
    "SGN-012": _sp(12, "Sign Up", "Verify the Registration mobile field removes a space typed after the number",
                   ("This test checks how the Mobile Number field handles a trailing space. A space at the end is a common "
                    "typing slip, especially when a number is copied from a message. The app is opened while logged out, "
                    "and Sign Up opens Registration. The test types 9876543210 followed by one space and then reads back "
                    "the field value. The field must hold only the ten digits, 9876543210, with no trailing space. The "
                    "test does not tap Register, so nothing is sent to the server. The screenshot is taken right after "
                    "typing and shows the clean value in the Mobile Number field."),
                   _SU + ["Type 9876543210 followed by one space.", "Read the value kept in the field.",
                          "Check the field holds 9876543210 without spaces."],
                   "Mobile Number field drops the trailing space and keeps the clean ten-digit number 9876543210."),
    "SGN-013": _sp(13, "Sign Up", "Verify the Registration mobile field removes a space typed before the number",
                   ("This test checks how the Mobile Number field handles a leading space. A space at the start can be "
                    "added by some keyboards or by copying a number from a message. The app is opened while logged out, and "
                    "Sign Up opens Registration. The test types one space followed by 9876543210 and reads back the field "
                    "value. The field must hold only the ten digits, 9876543210, without the leading space. The test does "
                    "not tap Register, so nothing is sent to the server. The screenshot is taken right after typing and "
                    "shows the clean value in the Mobile Number field."),
                   _SU + ["Type one space followed by 9876543210.", "Read the value kept in the field.",
                          "Check the field holds 9876543210 without spaces."],
                   "Mobile Number field drops the leading space and keeps the clean ten-digit number 9876543210."),
    "SGN-014": _na_name(14, "a blank Name"),
    "SGN-015": _na_name(15, "a one-character Name"),
    "SGN-016": _na_name(16, "a Name longer than twenty characters"),
    "SGN-017": _na_name(17, "a numeric Name"),
    "SGN-018": _na_name(18, "an alphanumeric Name"),
    "SGN-019": _na_name(19, "a Name with a middle space"),
    "SGN-020": _na_name(20, "a Name with a leading space"),
    "SGN-021": _na_name(21, "a Name with a trailing space"),
    "SGN-022": _na_name(22, "a full compound Name"),
    "SGN-023": _sp(23, "Sign Up", "Verify Register is blocked when the policy agree checkbox is not ticked",
                   ("This test checks that a user must accept the policies before registering. The app is opened while "
                    "logged out, and Sign Up opens the Registration screen. The test types a valid ten-digit number, "
                    "9876543210, makes sure the agree checkbox for the Privacy Policy, Terms and Conditions and Refund "
                    "Policy is not ticked, and taps Register. The app must stop the request on the phone, show the "
                    "message You must accept the terms and condition, and keep the Registration screen open. The message "
                    "is read from the Android toast, and the screenshot is taken while it is shown. No OTP is sent."),
                   _SU + ["Type the valid number 9876543210.", "Make sure the agree checkbox is not ticked.",
                          "Tap the Register button.", "Check the message asks to accept the terms."],
                   "App shows You must accept the terms and condition and stays on the Registration screen."),
    "SGN-024": _sp(24, "Sign Up", "Verify tapping Register several times quickly opens only one Set a PIN dialog",
                   ("This test checks that the Register button ignores repeated taps. Impatient users often tap a button "
                    "several times. The app is opened while logged out, and Sign Up opens Registration. The test types the "
                    "valid unregistered number 9876543210, ticks the agree checkbox, and taps Register four times in quick "
                    "succession. Only one Set a PIN dialog may open; extra dialogs stacked on top of each other mean the "
                    "button is not debounced. The test counts the dialogs by closing them with Back, which never sends an "
                    "OTP. The screenshot is taken while the dialog is open, before it is closed."),
                   _SU + ["Type the valid number 9876543210.", "Tick the agree checkbox.",
                          "Tap Register four times quickly.", "Count the Set a PIN dialogs, closing each with Back."],
                   "Exactly one Set a PIN dialog opens after four quick taps on the Register button."),
    "SGN-025": _na_name(25, "the Name field placeholder text"),
    "SGN-026": _sp(26, "Sign Up", "Verify the Registration mobile field shows the Enter mobile number placeholder",
                   ("This test checks the hint text inside the empty Mobile Number field on the Registration screen. The "
                    "hint tells new users what to type before they start. The app is opened while logged out, and Sign Up "
                    "opens Registration. The test clears the Mobile Number field so that it is empty and then reads the "
                    "text the field shows. The field must show the placeholder Enter mobile number. A missing or wrong "
                    "placeholder makes the form harder to understand for first-time users. The screenshot is taken with "
                    "the empty field so the placeholder is visible. Nothing is submitted in this test."),
                   _SU + ["Clear the Mobile Number field.", "Read the hint text in the empty field.",
                          "Check it reads Enter mobile number."],
                   "Empty Mobile Number field on Registration shows the placeholder text Enter mobile number."),
    "SGN-027": _sp(27, "Sign Up", "Verify the main submit button on the Registration screen is labelled Register",
                   ("This test checks the label of the main action button on the Registration screen. The label must "
                    "clearly tell the user what the button does. The app is opened while logged out, and the Sign Up link "
                    "on the Login screen opens the Registration screen. The test reads the text of the submit button and "
                    "compares it with the expected label Register. Any other label, or an empty button, would confuse "
                    "new users and also breaks the documented sign-up flow. The screenshot shows the Registration screen "
                    "with the button. Nothing is typed or submitted in this test, so no data is sent to the server."),
                   _SU + ["Find the main button below the agree checkbox.", "Read the text on the button.",
                          "Check the button text is Register."],
                   "The submit button on the Registration screen shows the label Register exactly."),
    "SGN-028": _sp(28, "Sign Up", "Verify the agree label names Privacy Policy, Terms and Conditions, Refund Policy",
                   ("This test checks the consent text next to the agree checkbox on the Registration screen. Before "
                    "registering, the user must see which policies they accept. The app is opened while logged out, and "
                    "Sign Up opens Registration. The test reads the full consent label and checks that it names all three "
                    "documents: Privacy Policy, Terms and Conditions, and Refund Policy. If any policy is missing from "
                    "the label, the user is not properly informed and the consent is incomplete. The screenshot shows the "
                    "label with its underlined links. Nothing is ticked or submitted in this test, so no data reaches the server."),
                   _SU + ["Find the text next to the agree checkbox.", "Read the full consent label.",
                          "Check it names all three policy documents."],
                   "Agree label names Privacy Policy, Terms and Conditions and Refund Policy in one consent sentence."),
    "SGN-029": _sp(29, "Sign Up", "Verify the Sign Up screen shows the page title Registration in the header",
                   ("This test checks the title shown in the header of the sign-up screen. The title confirms to the user "
                    "that they reached the right screen after tapping Sign Up. The app is opened while logged out, and the "
                    "Sign Up link on the Login screen opens the screen. The test reads the header title and compares it "
                    "with the expected text Registration. A missing or wrong title would point to a navigation problem or "
                    "to an incorrect screen being opened. The screenshot shows the header with the title and the back "
                    "arrow. Nothing is typed or submitted in this test, so no data is sent to the server."),
                   _SU + ["Look at the header at the top of the screen.", "Read the page title.",
                          "Check the title reads Registration."],
                   "Header of the sign-up screen shows the page title Registration next to the back arrow."),
    "SGN-030": _sp(30, "Sign Up", "Verify the Privacy Policy link on Registration opens the policy inside the app",
                   ("This test checks the Privacy Policy link inside the consent text on the Registration screen. Users "
                    "must be able to read the policy before they agree to it. The app is opened while logged out, and Sign "
                    "Up opens Registration. The test taps the underlined words Privacy Policy. A document page must open "
                    "inside the app with the title Privacy Policy. The screenshot is taken while the policy page is "
                    "shown. The test then taps the back arrow and checks that the app returns to the Registration "
                    "screen, so the user can continue signing up. Nothing is submitted in this test."),
                   _SU + ["Tap the underlined Privacy Policy link.", "Check a page titled Privacy Policy opens.",
                          "Tap the back arrow on that page.", "Check the Registration screen is shown again."],
                   "Privacy Policy page opens inside the app, and Back returns the user to the Registration screen."),
    "SGN-031": _sp(31, "Sign Up", "Verify the Terms and Conditions link on Registration opens the terms in the app",
                   ("This test checks the Terms and Conditions link inside the consent text on the Registration screen. "
                    "Users must be able to read the terms before they accept them. The app is opened while logged out, and "
                    "Sign Up opens Registration. The test taps the underlined words Terms and Conditions. A document page "
                    "about the terms and conditions must open inside the app. The page title is recorded in the actual "
                    "result exactly as shown. The test then taps the back arrow and checks that the app returns to the "
                    "Registration screen. The screenshot shows the terms page. Nothing is submitted in this test."),
                   _SU + ["Tap the underlined Terms and Conditions link.", "Check a terms and conditions page opens.",
                          "Tap the back arrow on that page.", "Check the Registration screen is shown again."],
                   "Terms and Conditions page opens inside the app, and Back returns the user to Registration."),
    "SGN-032": _sp(32, "Sign Up", "Verify the Refund Policy link on Registration opens the refund policy in the app",
                   ("This test checks the third policy link inside the consent text on the Registration screen, the Refund "
                    "Policy. Users pay for charging sessions, so they must be able to read the refund rules before they "
                    "agree. The app is opened while logged out, and Sign Up opens Registration. The test taps the "
                    "underlined words Refund Policy. A document page titled Refund Policy must open inside the app. The "
                    "screenshot is taken while the page is shown. The test then taps the back arrow and checks that the "
                    "app returns to the Registration screen so sign-up can continue. Nothing is submitted in this test."),
                   _SU + ["Tap the underlined Refund Policy link.", "Check a page titled Refund Policy opens.",
                          "Tap the back arrow on that page.", "Check the Registration screen is shown again."],
                   "Refund Policy page opens inside the app, and Back returns the user to the Registration screen."),
    "SGN-033": _sp(33, "Sign Up", "Verify the back arrow on the Registration screen returns to the Login screen",
                   ("This test checks that a user can leave the Registration screen and go back to Login. A user may open "
                    "Sign Up by mistake or remember that they already have an account. The app is opened while logged out, "
                    "and the Sign Up link on the Login screen opens Registration. The test taps the back arrow at the top "
                    "left of the Registration screen. The app must close Registration and show the Login screen with its "
                    "Mobile Number field and Login button. The screenshot is taken on the Login screen after going back. "
                    "Nothing is typed or submitted, so no data is sent to the server."),
                   _SU + ["Tap the back arrow at the top left.", "Wait for the previous screen to load.",
                          "Check the Login screen is shown."],
                   "Tapping the back arrow closes Registration and shows the Login screen with its Mobile Number field."),
    "SGN-034": _sp(34, "Sign Up", "Verify duplicate Email with NOT NOW case is marked not applicable to Charge_IN",
                   ("This case comes from the older ElectreeFi Java suite, where the registration form has an Email field. "
                    "The original case registers with an email that is already used and chooses NOT NOW for the PIN. The "
                    "Charge_IN Android app uses a shorter registration form that asks only for the mobile number, the "
                    "agree checkbox for the policies, and the Register button. There is no Email field on the Charge_IN "
                    "Registration screen, so this check cannot be performed. The case is kept for traceability with the "
                    "original suite and is reported as Skipped with a clear reason, never as a pass."),
                   _NA_STEPS,
                   "Case is reported as Skipped because the Charge_IN Registration screen has no Email field to test."),
    "SGN-035": _sp(35, "Sign Up", "Verify duplicate Email with Set PIN case is marked not applicable to Charge_IN",
                   ("This case comes from the older ElectreeFi Java suite, where the registration form has an Email field. "
                    "The original case registers with an email that is already used and chooses to set the PIN now. The "
                    "Charge_IN Android app uses a shorter registration form that asks only for the mobile number, the "
                    "agree checkbox for the policies, and the Register button. There is no Email field on the Charge_IN "
                    "Registration screen, so this check cannot be performed. The case is kept for traceability with the "
                    "original suite and is reported as Skipped with a clear reason, never as a pass."),
                   _NA_STEPS,
                   "Case is reported as Skipped because the Charge_IN Registration screen has no Email field to test."),
    "SGN-036": _skip(36, "Sign Up", "Verify sign-up when the PIN is set but the OTP step is abandoned",
                     "This case sets a PIN during sign-up, leaves the OTP screen without verifying, and checks that no "
                     "account is created.", _SKIP_OTP_DESC,
                     "Case is reported as Skipped because reaching the OTP step sends an SMS to a new number."),
    "SGN-037": _sp(37, "Sign Up", "Verify Corporate account type case is marked not applicable to the Charge_IN app",
                   ("This case comes from the older ElectreeFi Java suite, where the registration form lets the user "
                    "choose between an individual and a corporate account. The original case selects the Corporate "
                    "account type. The Charge_IN Android app uses a shorter registration form that asks only for the "
                    "mobile number, the agree checkbox for the policies, and the Register button. There is no account "
                    "type option on the Charge_IN Registration screen, so this check cannot be performed. The case is "
                    "kept in the Sign Up module for traceability with the original suite and is reported as Skipped with a clear "
                    "reason, never as a pass."),
                   _NA_STEPS,
                   "Case is reported as Skipped because the Charge_IN Registration screen has no Corporate account option."),
    "SGN-038": _skip(38, "Sign Up", "Verify sign-up flow that prompts the new user to add a vehicle",
                     "This case registers a new user with a PIN and the OTP, then checks the add-vehicle prompt shown "
                     "after sign-up.", _SKIP_OTP_DESC,
                     "Case is reported as Skipped because it needs a new number and its real OTP SMS."),
    "SGN-039": _skip(39, "Sign Up", "Verify login works for the user registered through the add-vehicle prompt",
                     "This case logs in with the account created in SGN-038 after the add-vehicle prompt was handled.",
                     _SKIP_OTP_DESC, "Case is reported as Skipped because it needs the account created by an OTP sign-up."),
    "SGN-040": _skip(40, "Sign Up", "Verify the vehicle-onboarded test account is deleted from the CMS portal",
                     "This case removes the account created in SGN-038 so the next run can register it again.",
                     _SKIP_CMS_DESC, "Case is reported as Skipped because it needs an OTP-created account and CMS deletion."),
    "SGN-041": _sp(41, "Sign Up", "Verify the Sign Up link on the Login screen opens the Registration screen",
                   ("This test checks the entry point to registration. New users start on the Login screen and must find "
                    "an easy way to create an account. The app is brought to the Login screen, logging out first if "
                    "needed. The test taps the Sign Up text next to No account yet, at the bottom of the Login form. The "
                    "Registration screen must open with its Mobile Number field, agree checkbox and Register button. The "
                    "screenshot is taken on the Registration screen. This is the first step of every sign-up, so if it "
                    "fails no new user can register in the app. Nothing is typed or submitted in this test."),
                   _LG + ["Find No account yet at the bottom of Login.", "Tap the Sign Up text.",
                          "Wait for the next screen to load.", "Check the Registration screen opens."],
                   "Tapping Sign Up on the Login screen opens the Registration screen with its mobile number form."),
    "SGN-042": _sp(42, "Sign Up", "Verify a valid new number opens Set a PIN dialog with YES and NOT NOW",
                   ("This test checks the step after a successful Register tap. The app is opened while logged out, and "
                    "Sign Up opens Registration. The test types 9876543210, a valid number that is not registered on the "
                    "staging server, ticks the agree checkbox, and taps Register. The Set a PIN dialog must open and offer "
                    "two choices, YES and NOT NOW. The screenshot is taken while the dialog is shown. The test then "
                    "presses Back to close the dialog without choosing an option, so no OTP is sent and no account is "
                    "created, and it checks that the Registration screen is shown again with no dialog left open."),
                   _SU + ["Type the unregistered number 9876543210.", "Tick the agree checkbox and tap Register.",
                          "Check the Set a PIN dialog shows YES and NOT NOW.",
                          "Press Back and check the dialog closes."],
                   "Set a PIN dialog opens with YES and NOT NOW, and Back closes it without sending an OTP."),
    "SGN-043": _sp(43, "Sign Up", "Verify registering an already registered mobile number shows the already registered alert",
                   ("This test checks that the app stops a second registration for a number that already has an account. "
                    "The app is opened while logged out, and Sign Up opens Registration. The test types the registered "
                    "test-account number from the test data, ticks the agree checkbox, and taps Register. The server must "
                    "answer, and the app must show the alert This mobile number is already registered. Please log in to "
                    "continue. The screenshot is taken while the alert is shown. The test then taps OK. No new account is "
                    "created, no OTP is sent, and the existing account is not changed by this test."),
                   _SU + ["Type the registered test mobile number.", "Tick the agree checkbox and tap Register.",
                          "Check the already registered alert appears.", "Tap OK to close the alert."],
                   "App shows This mobile number is already registered. Please log in to continue."),
    "SGN-044": _sp(44, "Sign Up", "Verify the agree checkbox on Registration switches between ticked and unticked",
                   ("This test checks that the agree checkbox for the policies reacts to every tap. If the box cannot be "
                    "ticked, no user can register; if it cannot be unticked, consent is not freely given. The app is "
                    "opened while logged out, and Sign Up opens Registration. The test reads the current state of the "
                    "checkbox, taps it, reads the state again, taps it a second time, and reads it once more. Each tap "
                    "must switch the box between ticked and unticked. The screenshot shows the checkbox after the taps. "
                    "Nothing is submitted, so no data is sent to the server in this test."),
                   _SU + ["Read the current state of the agree checkbox.", "Tap the checkbox and read its state.",
                          "Tap the checkbox again and read its state.", "Check each tap switched the state."],
                   "Each tap switches the agree checkbox between ticked and unticked, in both directions."),
}


LOGIN_QA = {
    "LOG-001": _sp(1, "Login", "Verify login with the registered mobile number and valid PIN opens the Home screen",
                   ("This test checks the main login path of the Charge_IN Android app. The app is brought to the Login "
                    "screen, logging out first if needed. The test types the registered mobile number from the test data "
                    "and taps Login. The PIN Verification screen must open. The test types the valid PIN from the test "
                    "data and taps Verify. If Android asks for location access, the test allows it while using the app. "
                    "The Home screen with the bottom navigation bar must open. The screenshot is taken on the Home screen. "
                    "This is the path every real user follows, so it is the most important login test."),
                   _PIN + ["Check the PIN Verification screen opens.", "Enter the valid PIN and tap Verify.",
                           "Allow location access if Android asks.", "Check the Home screen opens."],
                   "Valid mobile number and PIN are accepted, and the Home screen with the bottom bar opens."),
    "LOG-002": _sp(2, "Login", "Verify Login shows Please enter mobile number when the mobile field is empty",
                   ("This test checks the empty-field validation on the Login screen. A user may tap Login before typing "
                    "anything. The app is brought to the Login screen, logging out first if needed. The test clears the "
                    "Mobile Number field so that it is empty and taps Login. The app must stop the request on the phone, "
                    "show the message Please enter mobile number, and keep the Login screen open. The message is read from "
                    "the Android toast, and the screenshot is taken while the message is visible. Nothing is sent to the "
                    "server, so the test account is not affected in any way by this test."),
                   _LG + ["Clear the Mobile Number field on the Login screen.", "Tap the Login button.",
                          "Read the message shown by the app.", "Check the Login screen is still shown."],
                   "App shows Please enter mobile number and stays on the Login screen without sending anything."),
    "LOG-003": _sp(3, "Login", "Verify Login rejects a mobile number shorter than ten digits with a message",
                   ("This test checks the length validation of the mobile number on the Login screen. The app is brought "
                    "to the Login screen, logging out first if needed. The test types the five-digit number 98765 into the "
                    "Mobile Number field and taps Login. The app must reject the number on the phone, show the message "
                    "Please enter valid mobile number, and keep the Login screen open. The message is read from the "
                    "Android toast, and the screenshot is taken while it is shown. Because the number is not valid, "
                    "nothing is sent to the server and the test account is not affected by this test."),
                   _LG + ["Type 98765 in the Mobile Number field.", "Tap the Login button.",
                          "Read the message shown by the app.", "Check the Login screen is still shown."],
                   "App shows Please enter valid mobile number and stays on the Login screen."),
    "LOG-004": _sp(4, "Login", "Verify a wrong PIN is rejected with Incorrect loginId/Password on PIN Verification",
                   ("This test checks that the app refuses a wrong PIN. The app is brought to the Login screen, logging out "
                    "first if needed. The test types the registered mobile number from the test data and taps Login, which "
                    "opens the PIN Verification screen. It then types a wrong four-digit PIN, 9999, and taps Verify. The "
                    "server must refuse the PIN, the app must show the message Incorrect loginId/Password, and the PIN "
                    "Verification screen must stay open. Only one wrong attempt is made, so the shared account is not "
                    "locked. The PIN screen blocks screenshots, so the message is recorded from the toast text."),
                   _PIN + ["Type the wrong PIN 9999.", "Tap the Verify button.",
                           "Check the message says Incorrect loginId/Password.", "Check the PIN screen stays open."],
                   "App shows Incorrect loginId/Password and keeps the PIN Verification screen open."),
    "LOG-005": _sp(5, "Login", "Verify Forgot PIN opens OTP Verification with masked number and resend countdown",
                   ("This test checks the Forgot PIN path from the PIN Verification screen. The app is brought to Login, "
                    "the registered test number is entered, and Login opens PIN Verification. The test taps Forgot PIN. "
                    "The OTP Verification screen must open. The header must say an OTP was sent to the mobile number, "
                    "shown masked as XXXXXX with the last four digits. The Verify button must be disabled until an OTP is "
                    "typed, and Resend OTP must be disabled and counting down in seconds. The screenshot shows this "
                    "screen. This step sends one real OTP SMS to the test account phone; the OTP is not used."),
                   _PIN + ["Tap Forgot PIN on the PIN Verification screen.", "Check the header shows the masked number.",
                           "Check Verify is disabled before typing an OTP.", "Check Resend OTP shows a running countdown."],
                   "OTP screen shows the masked number, a disabled Verify button and a Resend OTP countdown."),
    "LOG-006": _sp(6, "Login", "Verify Logout asks for confirmation and OK returns the user to Login",
                   ("This test checks the logout flow. The test first makes sure the app is logged in with the test-data "
                    "mobile number and PIN. It opens the More tab from the bottom bar and taps Logout. A confirmation must "
                    "appear with the question Are you sure you want to log out, and the buttons CANCEL and OK. The "
                    "screenshot is taken while the confirmation is shown. The test taps OK. The session must end and the "
                    "Login screen must open. Later tests and the end of the run log the app back in, so the phone is not "
                    "left logged out after the test session finishes."),
                   ["Log in to the Charge_IN app with the test account.", "Open More from the bottom bar.",
                    "Tap Logout.", "Check the confirmation question appears.", "Tap OK and check Login opens."],
                   "Logout asks Are you sure you want to log out, and OK opens the Login screen."),
    "LOG-030": _sp(7, "Login", "Verify login still reaches Home when the user denies location permission",
                   ("This test checks that a user who refuses location access can still use the app. Before logging in, "
                    "the test removes the location permission of Charge_IN on the phone, so Android asks again. It then "
                    "logs in with the registered mobile number and the valid PIN from the test data. When Android asks to "
                    "allow location, the test taps the Do not allow button. The Home screen must still open. The "
                    "screenshot is taken while the permission question is shown. At the end, even if the test fails, "
                    "the location permission is given back so that map and station tests keep working."),
                   ["Remove location permission for Charge_IN on the phone.", "Log in with the test number and PIN.",
                    "Wait for the location permission question.", "Tap Do not allow.", "Check the Home screen opens.",
                    "Give the location permission back."],
                   "With location permission denied, login still opens the Home screen of the app."),
    "LOG-031": _skip(8, "Login", "Verify six consecutive wrong PIN attempts trigger the account lockout warning",
                     "This case enters a wrong PIN six times in a row to check the lockout message shown to the user.",
                     ("Repeating wrong PINs on the shared test account could lock it and stop every other test, so the "
                      "case is not automated. One wrong PIN is checked safely by LOG-004. The case is reported as Skipped "
                      "with this reason, never as a pass, and should run manually with a dedicated, disposable account "
                      "that the team can unlock or replace afterwards without affecting the nightly automated runs. The "
                      "lockout rule itself should be confirmed with the backend team before the manual run."),
                     "Case is reported as Skipped because repeated wrong PINs could lock the shared test account."),
    "LOG-040": _sp(9, "Login", "Verify Login with an unregistered mobile number shows Sorry you are not registered",
                   ("This test checks what the app does when someone tries to log in with a number that has no account. "
                    "The app is brought to the Login screen, logging out first if needed. The test types 9000000017, a "
                    "valid ten-digit number that is not registered on the staging server, and taps Login. The server must "
                    "refuse the login, and the app must show the message Sorry you are not registered while keeping the "
                    "Login screen open. The message is read from the Android toast, and the screenshot is taken while it "
                    "is shown. No OTP is sent and no account is created by this test."),
                   _LG + ["Type the unregistered number 9000000017.", "Tap the Login button.",
                          "Read the message shown by the app.", "Check the Login screen is still shown."],
                   "App shows Sorry you are not registered and stays on the Login screen."),
    "LOG-045": _sp(10, "Login", "Verify Kuwait unregistered user login case is marked not applicable to Charge_IN",
                   ("This case comes from the older Java suite, where the login screen has a country selector. The "
                    "original case picks Kuwait, plus 965, and tries an unregistered number. The Charge_IN Android app is "
                    "for India only: the login screen shows a fixed plus 91 country code with the Indian flag, and tapping "
                    "the flag does not open any country list. Because no other country can be chosen, this check cannot "
                    "be performed in this app. The case is kept in the Login module for traceability with the original suite "
                    "and is reported as Skipped with a clear reason, never as a pass."),
                   _LG + ["Look at the country code next to the mobile field.", "Tap the flag and the plus 91 code.",
                          "Check that no country list opens.", "Record the case as Skipped, not applicable."],
                   "Case is reported as Skipped because Charge_IN login has a fixed plus 91 code and no country list."),
    "LOG-046": _sp(11, "Login", "Verify UAE unregistered user login case is marked not applicable to Charge_IN",
                   ("This case comes from the older Java suite, where the login screen has a country selector. The "
                    "original case picks the United Arab Emirates, plus 971, and tries an unregistered number. The "
                    "Charge_IN Android app is for India only: the login screen shows a fixed plus 91 country code with the "
                    "Indian flag, and tapping the flag does not open any country list. Because no other country can be "
                    "chosen, this check cannot be performed in this app. The case is kept for traceability with the "
                    "original suite and is reported as Skipped with a clear reason, never as a pass."),
                   _LG + ["Look at the country code next to the mobile field.", "Tap the flag and the plus 91 code.",
                          "Check that no country list opens.", "Record the case as Skipped, not applicable."],
                   "Case is reported as Skipped because Charge_IN login has a fixed plus 91 code and no country list."),
    "LOG-047": _sp(12, "Login", "Verify a blank or short PIN cannot be verified on the PIN Verification screen",
                   ("This test checks that the PIN Verification screen does not accept a missing or incomplete PIN. The "
                    "app is brought to Login, the registered test number is entered, and Login opens PIN Verification. "
                    "First the test taps Verify with the PIN field empty; the app must stay on the PIN screen and must not "
                    "log in. Then it types two digits and checks that the Verify button is disabled. Finally it types four "
                    "digits and checks that Verify becomes enabled, without tapping it. The field is cleared at the end. "
                    "No wrong PIN is submitted, so the test account cannot be locked by this test."),
                   _PIN + ["Tap Verify with the PIN field empty.", "Check the app stays on the PIN screen.",
                           "Type two digits and check Verify is disabled.", "Type four digits and check Verify is enabled."],
                   "Blank PIN does not log in, Verify stays disabled for two digits, enables at four."),
    "LOG-048": _sp(13, "Login", "Verify the eye icon on PIN Verification reveals the typed PIN digits",
                   ("This test checks the show and hide control of the PIN field on the PIN Verification screen. Users "
                    "need to check what they typed without the PIN being visible to others by default. The app is brought "
                    "to Login, the registered test number is entered, and Login opens PIN Verification. The test types "
                    "1234 and checks that the field is masked. It taps the eye icon next to the field and checks that the "
                    "field now shows the digits 1234 in plain text. It taps the eye icon again and clears the field. No "
                    "PIN is submitted, so the account is not affected."),
                   _PIN + ["Type 1234 in the PIN field.", "Check the PIN is masked.",
                           "Tap the eye icon next to the field.", "Check the field now shows 1234."],
                   "PIN is masked after typing, and tapping the eye icon shows the digits 1234."),
    "LOG-049": _sp(14, "Login", "Verify CANCEL on the logout confirmation keeps the user logged in",
                   ("This test checks that a user can change their mind after tapping Logout. The test first makes sure "
                    "the app is logged in with the test-data mobile number and PIN. It opens the More tab and taps Logout, "
                    "and the confirmation Are you sure you want to log out must appear. The screenshot is taken while the "
                    "confirmation is shown. The test taps CANCEL. The confirmation must close, the user must stay on the "
                    "More screen, and the Logout option must still be visible, which proves the session was kept. Nothing "
                    "else in the account is changed by this test."),
                   ["Log in to the Charge_IN app with the test account.", "Open More from the bottom bar.",
                    "Tap Logout and check the confirmation appears.", "Tap CANCEL on the confirmation.",
                    "Check the user stays logged in on More."],
                   "CANCEL closes the logout confirmation and the user stays logged in on the More screen."),
    "LOG-050": _sp(15, "Login", "Verify the Login screen shows logo, mobile field, Login button and Sign Up link",
                   ("This test checks that the Login screen shows every element a user needs to sign in or to create an "
                    "account. The app is brought to the Login screen, logging out first if needed. The test reads the "
                    "screen and checks seven elements: the Charge_IN logo, the label Registered mobile number, the fixed "
                    "plus 91 country code, the Mobile Number field, the Login button, the Sign Up link, and the app "
                    "version text at the bottom. All seven must be present. The screenshot shows the whole Login screen. "
                    "Nothing is typed or submitted, so no data is sent to the server."),
                   _LG + ["Check the logo and Registered mobile number label.", "Check the plus 91 code and Mobile Number field.",
                          "Check the Login button and Sign Up link.", "Check the app version text at the bottom."],
                   "Login screen shows logo, label, plus 91 code, mobile field, Login button, Sign Up link, version."),
    "LOG-051": _sp(16, "Login", "Verify the back arrow on PIN Verification returns the user to the Login screen",
                   ("This test checks that a user can go back from the PIN Verification screen, for example after typing "
                    "the wrong mobile number. The app is brought to the Login screen, the registered test number is "
                    "entered, and Login opens PIN Verification. The test taps the back arrow at the top left of the PIN "
                    "screen. The app must close PIN Verification and show the Login screen again, where the user can "
                    "correct the number. The screenshot is taken on the Login screen. No PIN is typed or submitted, so the "
                    "account is not affected and cannot be locked by this test."),
                   _PIN + ["Check the PIN Verification screen opens.", "Tap the back arrow at the top left.",
                           "Check the Login screen is shown again."],
                   "Tapping the back arrow on PIN Verification closes it and shows the Login screen again."),
    "LOG-052": _skip(17, "Login", "Verify a PIN reset through Forgot PIN and OTP lets the user log in",
                     "This case resets the PIN through Forgot PIN, verifies the real OTP, sets a new PIN, and logs in with "
                     "it.", ("The real OTP arrives by SMS on the test account phone and cannot be read automatically, and "
                             "changing the PIN would break every other test that uses the shared account. The case is "
                             "reported as Skipped with this reason, never as a pass, and should run manually with a "
                             "dedicated account whose PIN can be reset and restored afterwards. The tester records the new PIN, logs in "
                             "with it once, and then sets the original PIN again before the next automated run."),
                     "Case is reported as Skipped because it needs the real OTP SMS and changes the PIN."),
    "LOG-053": _sp(18, "Login", "Verify a wrong OTP after Forgot PIN shows Invalid OTP and stays on OTP screen",
                   ("This test checks that the OTP Verification screen refuses a wrong code. The app is brought to Login, "
                    "the registered test number is entered, and Login opens PIN Verification. The test taps Forgot PIN, "
                    "which opens OTP Verification and sends a real OTP SMS to the test account phone. The test types the "
                    "wrong four-digit code 1234 and taps Verify. The server must refuse it, the app must show the message "
                    "Invalid OTP. Kindly enter correct OTP, and the OTP screen must stay open. The message is read from "
                    "the Android toast. The PIN is not changed by this test."),
                   _PIN + ["Tap Forgot PIN to open OTP Verification.", "Type the wrong OTP 1234 and tap Verify.",
                           "Check the message says Invalid OTP.", "Check the OTP screen stays open."],
                   "App shows Invalid OTP. Kindly enter correct OTP and stays on the OTP Verification screen."),
}

AUTH_QA = {**SIGN_UP_QA, **LOGIN_QA}
