"""
Report-ready 9-field specs for the Charge_IN Android Manage Vehicles device checks
(utils/chargein_phase3_runner._check_mv). Same rules as chargein_qa_specs.py; validate with
    python tools/validate_qa_specs.py
Verified on OnePlus CPH2487 (Android 16), app 1.0.10, Android test account with three vehicles.
"""


def _sp(n, title, description, steps, expected):
    return {"tc_id": f"TC{n:03d}", "module": "Manage Vehicles", "title": title, "description": description,
            "steps": steps, "expected_result": expected}


_MV = ["Log in to the Charge_IN app with the test account.", "Open the More tab and tap Manage vehicles."]
_ADD = _MV + ["Tap the + button to open Add Vehicle."]

MV_QA = {
    "MV-001": _sp(1, "Verify My Vehicles lists every registered vehicle with its details and menu",
                  ("This test checks the vehicle list a driver sees under More, Manage vehicles. The app is opened with "
                   "the test account, the More tab is opened and Manage vehicles is tapped, which opens the MY VEHICLE(S) "
                   "tab. The test reads every vehicle card on the screen. Each card must show the vehicle number, the "
                   "manufacturer, the model and the battery capacity, and each card must have its three-dots menu for "
                   "the vehicle actions. A card without these details, or an empty list for an account that has "
                   "vehicles, fails the test. The screenshot shows the list. Nothing is typed, saved or changed."),
                  _MV + ["Stay on the MY VEHICLE(S) tab.", "Read each vehicle card on the screen.",
                         "Check number, manufacturer, model, capacity and menu."],
                  "Each vehicle card shows number, manufacturer, model, capacity and a three-dots menu."),
    "MV-002": _sp(2, "Verify the plus button opens the Add Vehicle form with all its fields and Submit",
                  ("This test checks the form used to add a new vehicle. The app is opened with the test account and "
                   "Manage vehicles is opened from the More tab. The test taps the round plus button at the bottom right. "
                   "The Add Vehicle form must open with the four vehicle types 2W, 3W, LMV and HMV, the Vehicle Number "
                   "field, the Manufacturer list, the Model list and the Submit button. Any missing element fails the "
                   "test, because the user could not complete the form. The screenshot shows the form. The form is then "
                   "closed with its close icon, so nothing is saved and no vehicle is added."),
                  _ADD + ["Check the 2W, 3W, LMV and HMV types.", "Check Vehicle Number, Manufacturer and Model.",
                          "Check the Submit button, then close the form."],
                  "Add Vehicle form opens with 2W, 3W, LMV, HMV, Number, Manufacturer, Model and Submit."),
    "MV-003": _sp(3, "Verify Add Vehicle refuses an empty Vehicle Number and keeps the form open",
                  ("This test checks that a vehicle cannot be saved without its registration number. The app is opened "
                   "with the test account, Manage vehicles is opened from More, and the plus button opens Add Vehicle. "
                   "The test leaves the Vehicle Number field empty and taps Submit. The app must not save anything: it "
                   "shows the field error minimum 4 digits required and keeps the form open. The error is read from the "
                   "screen events, because it is a small popup next to the field, and the screenshot is taken while it "
                   "is shown. The form is then closed, so no vehicle is added."),
                  _ADD + ["Leave the Vehicle Number field empty.", "Tap Submit.",
                          "Check the field error appears and the form stays."],
                  "Submit is blocked with the error minimum 4 digits required and the form stays open."),
    "MV-004": _sp(4, "Verify Add Vehicle asks for the manufacturer first and then for the model",
                  ("This test checks the order of the checks on the Add Vehicle form. The app is opened with the test "
                   "account and Add Vehicle is opened from Manage vehicles. The test types the number TEST8888 and taps "
                   "Submit without a manufacturer; the app must show Please select Manufacturer. It then picks MAHINDRA "
                   "from the Manufacturer list, leaves Model empty and taps Submit again; the app must show Please select "
                   "Model. Both messages are read from Android toasts. The form must stay open both times, and it is "
                   "closed at the end with its close icon, so the vehicle TEST8888 is never saved."),
                  _ADD + ["Type TEST8888 and tap Submit.", "Check the message Please select Manufacturer.",
                          "Pick MAHINDRA, leave Model empty, tap Submit.", "Check the message Please select Model."],
                  "App shows Please select Manufacturer, then Please select Model, and saves nothing."),
    "MV-005": _sp(5, "Verify the Assigned Vehicles tab shows assigned vehicles and hides the Add button",
                  ("This test checks the second tab of Manage vehicles, ASSIGNED VEHICLE(S), which lists vehicles that "
                   "other users have assigned to this account. The app is opened with the test account and Manage "
                   "vehicles is opened from More. The test taps the ASSIGNED VEHICLE(S) tab. The tab must list the "
                   "assigned vehicles, or show an empty-state message when there are none, and it must hide the plus "
                   "button, because a user cannot add vehicles that belong to someone else. The test account currently "
                   "has one assigned vehicle. The test then returns to the MY VEHICLE(S) tab. Nothing is typed, saved or changed."),
                  _MV + ["Tap the ASSIGNED VEHICLE(S) tab.", "Read the vehicles or the empty-state message.",
                         "Check the + button is hidden.", "Return to the MY VEHICLE(S) tab."],
                  "Assigned tab lists assigned vehicles or an empty message, and the + button is hidden."),
    "MV-006": _sp(6, "Verify Mark Preferred asks for confirmation and CANCEL leaves the vehicle unchanged",
                  ("This test checks the Mark Preferred action in the three-dots menu of a vehicle card. The app is "
                   "opened with the test account and Manage vehicles is opened from More. The test picks a vehicle that "
                   "is not the preferred one, opens its three-dots menu and taps Mark Preferred. A dialog must ask Are "
                   "you sure you want to set this vehicle as your Preferred Vehicle, with CANCEL and OK. The test taps "
                   "CANCEL and checks that the vehicle is still not marked as preferred. The test never taps OK, so the "
                   "preferred vehicle of the account stays as it was."),
                  _MV + ["Open the menu of a non-preferred vehicle.", "Tap Mark Preferred.",
                         "Check the confirmation text and its buttons.", "Tap CANCEL and check nothing changed."],
                  "Confirmation dialog with CANCEL and OK appears; CANCEL keeps the vehicle not preferred."),
    "MV-007": _sp(7, "Verify Assign Vehicle rejects an empty and a short mobile number with clear messages",
                  ("This test checks the Assign action, which lets the owner share a vehicle with another user by mobile "
                   "number. The app is opened with the test account and Manage vehicles is opened from More. The test "
                   "opens the three-dots menu of the first vehicle and taps Assign. With the Mobile Number field empty it "
                   "taps search; the app must show Please enter mobile number. It then types 12345 and taps search; the "
                   "app must show Please enter valid mobile number. Both messages are read from Android toasts. The "
                   "dialog is then closed. No real number is searched, so no vehicle is assigned."),
                  _MV + ["Open the first vehicle menu and tap Assign.", "Tap search with the field empty.",
                         "Type 12345 and tap search.", "Check both messages, then close the dialog."],
                  "App shows Please enter mobile number, then Please enter valid mobile number."),
    "MV-008": _sp(8, "Verify Delete Vehicle asks for confirmation and CANCEL keeps the vehicle in the list",
                  ("This test checks the Delete action in the three-dots menu of a vehicle card. The app is opened with "
                   "the test account and Manage vehicles is opened from More. The test opens the menu of the first "
                   "vehicle and taps Delete. A dialog must ask Are you sure you want to delete this vehicle from your "
                   "profile, with CANCEL and OK. The dialog cannot be closed with the Back key, so the test taps CANCEL "
                   "and then counts the vehicle cards again. The number of vehicles must be the same as before. The test "
                   "never taps OK, so no vehicle is deleted from the account."),
                  _MV + ["Open the first vehicle menu and tap Delete.", "Check the confirmation text and its buttons.",
                         "Tap CANCEL.", "Check the vehicle list is unchanged."],
                  "Delete confirmation appears with CANCEL and OK; CANCEL keeps every vehicle in the list."),
    "MV-009": _sp(9, "Verify a duplicate vehicle number is refused, also with a trailing space (BUG-013)",
                  ("This regression test checks that one registration number cannot be added twice. The app is opened "
                   "with the test account and Add Vehicle is opened from Manage vehicles. The test types the number of "
                   "an existing vehicle, picks LMV, a different manufacturer and a model, and taps Submit; the app must "
                   "say the Vehicle Number already exists. It then adds one trailing space to the number and taps Submit "
                   "again; this must be refused too. If the app saves a duplicate, the test fails and deletes only that "
                   "new copy, matched by number and manufacturer, so the account keeps its original vehicles."),
                  _ADD + ["Enter an existing number with another manufacturer.", "Tap Submit and read the message.",
                          "Add a trailing space and tap Submit again.", "Check both attempts are refused."],
                  "Both attempts are refused with This Vehicle Number already exists; nothing is saved."),
    "MV-010": _sp(10, "Verify vehicle cards show battery capacity in the energy unit kWh (BUG-014)",
                  ("This regression test checks the unit used for battery capacity on the vehicle cards. Battery size is "
                   "an amount of energy and must be shown in kilowatt-hours, kWh; kilowatts, kW, is a unit of power and "
                   "is wrong for a battery. The app is opened with the test account and Manage vehicles is opened from "
                   "More. The test reads the Capacity value of every vehicle card on the screen. Every value must end "
                   "with kWh. Values such as 80.0 kW fail the test and are listed in the actual result. The screenshot "
                   "shows the cards with their capacity. Nothing is changed."),
                  _MV + ["Read the Capacity value on each vehicle card.", "Check each value ends with kWh.",
                         "List any value shown in kW."],
                  "Every vehicle card shows its battery capacity in kWh, for example 80.0 kWh."),
    "MV-011": _sp(11, "Verify Allocated Users on a vehicle card opens the list of users sharing it",
                  ("This test checks the Allocated Users link on a vehicle card, which shows who the vehicle is shared "
                   "with. The app is opened with the test account and Manage vehicles is opened from More. The test taps "
                   "Allocated Users on the first card that shows it. A popup must open with the users allocated to the "
                   "vehicle, each with a Deallocate button, or a message that no user is assigned. The user names are "
                   "recorded in the actual result. The popup is closed with its close icon. The test never taps "
                   "Deallocate, so nobody loses access to the shared vehicle."),
                  _MV + ["Tap Allocated Users on a vehicle card.", "Read the users or the no-user message.",
                         "Close the popup without tapping Deallocate."],
                  "Allocated Users popup lists the users sharing the vehicle, or a no-user message."),
    "MV-012": _sp(12, "Verify Edit Vehicle opens with editable type and connectors (BUG-016 regression)",
                  ("This regression test checks the Edit action in the three-dots menu. An earlier build opened Edit "
                   "Vehicle with every field disabled. The app is opened with the test account and Manage vehicles is "
                   "opened from More. The test opens the first vehicle menu and taps Edit. The Edit Vehicle form must "
                   "open with the vehicle type, the connectors and Submit enabled. The vehicle number, manufacturer and "
                   "model are locked by design and are listed in the actual result. If no field can be edited, the test "
                   "fails. The form is then closed with its close icon, so nothing is saved."),
                  _MV + ["Open the first vehicle menu and tap Edit.", "Check type, connectors and Submit are enabled.",
                         "Note the locked number, manufacturer and model.", "Close the form without saving."],
                  "Edit Vehicle opens with type, connectors and Submit enabled; identity fields are locked."),
    "MV-013": _sp(13, "Verify a new vehicle can be added, appears in the list, and can be deleted",
                  ("This test checks the complete life of a vehicle on the account. The app is opened with the test "
                   "account and Add Vehicle is opened from Manage vehicles. The test picks LMV, types a unique number "
                   "made from AT and the current time, picks MAHINDRA and the first model, and taps Submit. The app must "
                   "show Vehicle Added Successfully, and the new card must appear in MY VEHICLE(S). The test then opens "
                   "that card's three-dots menu, taps Delete and confirms with OK, and checks the card is gone. Only the "
                   "vehicle created by this test is deleted, so the account ends as it started."),
                  _ADD + ["Pick LMV, type a unique number, choose MAHINDRA and a model.",
                          "Tap Submit and check Vehicle Added Successfully.", "Find the new card in the list.",
                          "Delete that card with OK and check it is gone."],
                  "Vehicle is added with Vehicle Added Successfully, listed, then deleted from the list."),
}
