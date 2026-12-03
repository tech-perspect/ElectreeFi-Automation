"""
Report-ready 9-field specs for the Charge_IN Android support screens: Contact Us (CU-), FAQ's (FAQ-),
Complaint or Grievance (CG-) and Support Ticket (ST-). Checks: utils/chargein_support_checks.py.
Same rules as chargein_qa_specs.py; validate with  python tools/validate_qa_specs.py
Verified on OnePlus CPH2487 (Android 16), app 1.0.10, staging, 2026-12-03.
"""


def _sp(n, module, title, description, steps, expected):
    return {"tc_id": f"TC{n:03d}", "module": module, "title": title, "description": description,
            "steps": steps, "expected_result": expected}


_CU = ["Log in to the Charge_IN app with the test account.", "Open the More tab and tap Contact Us.",
       "Wait for the Contact Us page to load."]
_FQ = ["Log in to the Charge_IN app with the test account.", "Open the More tab and tap FAQ's."]
_CG = ["Log in to the Charge_IN app with the test account.", "Open More and tap Complaint or Grievance."]
_ST = _CG + ["Tap Create a ticket to open Raise A Complaint."]

_CU_INTRO = ("The Contact Us screen is opened from the More tab after logging in, and the test waits for its web page "
             "to load. ")
_CU_SAFE = " The test never sends an email and never places a phone call, so nothing leaves the phone."
_FQ_INTRO = ("The FAQ's screen is opened from the More tab after logging in with the test account. It is a web page "
             "with eight sections of questions; each answer stays hidden until its question is tapped. ")
_FQ_BASE = " The reviewed text is in utils/chargein_faq_content.py; spaces and line breaks are ignored."
_CG_INTRO = ("The Complaint or Grievance screen is opened from the More tab after logging in with the test account. "
             "Its title is Complaint, and it has the Open and Closed tabs and the Create a ticket button. ")
_ST_INTRO = ("The Raise A Complaint form is opened from Complaint or Grievance with Create a ticket, after logging in "
             "with the test account. ")
_ST_SAFE = " The form is never submitted complete, so no support ticket is created on the server."


def _faq_section(n, name, count, examples):
    return _sp(n, "FAQ's", f"Verify every {name} question in FAQ's opens the reviewed answer text",
               (_FQ_INTRO + f"This test checks the {name} section, which has {count} questions, for example "
                f"{examples}. For each question in turn, the test scrolls it into view, taps it, reads the answer the "
                "app shows, compares it word for word with the reviewed answer, and taps the question again to close "
                "it." + _FQ_BASE + " Any missing question or changed answer fails the test."),
               _FQ + [f"Scroll to the {name} section.", "Tap each question and read its answer.",
                      "Compare each answer with the reviewed text.", "Tap the question again to close it."],
               f"All {count} {name} questions open, and every answer matches the reviewed text exactly.")


SUPPORT_QA = {
    # ------------------------------------------------------------------------------------------ Contact Us
    "CU-001": _sp(1, "Contact Us", "Verify Contact Us shows the logo, both contact buttons and the location",
                  (_CU_INTRO + "This test checks that the page shows everything a user needs to reach Charge_IN "
                   "support. It reads the screen and looks for the header Contact Us, the Charge_IN logo, the Send an "
                   "email button, the Call us button, the Our location heading and the address below it. Any missing "
                   "element fails the test, because the user would lose one way to contact the team. The screenshot "
                   "shows the whole page." + _CU_SAFE),
                  _CU + ["Check the header Contact Us and the logo.", "Check Send an email and Call us.",
                         "Check Our location with the address."],
                  "Contact Us shows the logo, Send an email, Call us, Our location and the address."),
    "CU-002": _sp(2, "Contact Us", "Verify Send an email opens a mail draft addressed to CHARGEINHELP@mahindra.com",
                  (_CU_INTRO + "This test checks the recipient of the support email. It taps Send an email; Android "
                   "shows the list of mail apps, and the test picks Gmail. The new mail must have exactly "
                   "CHARGEINHELP@mahindra.com in the To field. Any other address, or an empty To field, fails the "
                   "test. The screenshot shows the draft. The test then discards the draft from the Gmail menu, so "
                   "no mail is saved or sent, and returns to the app." + _CU_SAFE),
                  _CU + ["Tap Send an email and choose Gmail.", "Read the address in the To field.",
                         "Check it is CHARGEINHELP@mahindra.com.", "Discard the draft and return to the app."],
                  "Mail draft opens with To CHARGEINHELP@mahindra.com; the draft is discarded and nothing is sent."),
    "CU-003": _sp(3, "Contact Us", "Verify Call us opens the phone dialer with the number +91 80-69236278",
                  (_CU_INTRO + "This test checks the support phone number. It taps Call us, and the phone's dialer "
                   "must open with the number already typed in. The test reads the number from the dialer, ignores "
                   "spaces, dashes and the plus sign, and compares the digits with 918069236278, which is +91 "
                   "80-69236278. A different number, or no number at all, fails the test. The screenshot shows the "
                   "dialer. The test never presses the call button and goes back to the app." + _CU_SAFE),
                  _CU + ["Tap Call us.", "Read the number shown in the dialer.",
                         "Check it is +91 80-69236278.", "Go back without calling."],
                  "Dialer opens with +91 80 6923 6278, the same as +91 80-69236278; no call is placed."),
    "CU-004": _sp(4, "Contact Us", "Verify the Our location address on Contact Us is complete and correct",
                  (_CU_INTRO + "This test checks the office address shown under Our location. It reads the full "
                   "address text and compares it with the expected address: Charge_iN, M&M Automotive division, K "
                   "Shed 3, Akurli road, Kandivali (East), Mumbai 400101. Line breaks are treated as spaces. If any "
                   "part is missing or different, the test fails and records the exact text the app shows. A "
                   "difference only in capital letters is accepted and noted." + _CU_SAFE),
                  _CU + ["Find the Our location heading.", "Read the address shown below it.",
                         "Compare it with the expected address."],
                  "Address reads Charge_iN, M&M Automotive division, K Shed 3, Akurli road, Kandivali (East), Mumbai 400101."),
    "CU-005": _sp(5, "Contact Us", "Verify Back from the email app chooser returns the user to Contact Us",
                  (_CU_INTRO + "This test checks that a user can change their mind after tapping Send an email. It "
                   "taps Send an email, and Android must show the chooser with the mail apps on the phone, such as "
                   "Gmail and Outlook. The names of the apps offered are recorded. The test then presses Back without "
                   "choosing an app. The app must return to the Contact Us page with its buttons, and no mail app may "
                   "stay open." + _CU_SAFE),
                  _CU + ["Tap Send an email.", "Check the mail app chooser opens.",
                         "Press Back without choosing an app.", "Check the Contact Us page is shown."],
                  "Mail app chooser opens, and Back returns to the Contact Us page without opening any app."),
    "CU-006": _sp(6, "Contact Us", "Verify the back arrow on Contact Us returns the user to the More menu",
                  (_CU_INTRO + "This test checks the way out of the Contact Us screen. The test taps the back arrow "
                   "at the top left of the screen. The app must close Contact Us and show the More menu again, with "
                   "the Contact Us item in its list, so that the user can continue to another screen. Any other "
                   "screen, or no change at all, fails the test. The screenshot shows the More menu after going "
                   "back." + _CU_SAFE),
                  _CU + ["Tap the back arrow at the top left.", "Check the More menu is shown.",
                         "Check Contact Us is listed in the menu."],
                  "Back arrow closes Contact Us and shows the More menu with the Contact Us item."),

    # ------------------------------------------------------------------------------------------ FAQ's
    "FAQ-001": _sp(1, "FAQ's", "Verify FAQ's shows its title and all eight sections with the right question counts",
                   (_FQ_INTRO + "This test checks the structure of the page without opening any answer. It reads the "
                    "page title FAQs (Charge_iN by Mahindra) and the section headings in order: Introduction 6, "
                    "Planning and Booking 2, Payments and Wallet 4, Charging Process 4, During Charging 5, Support "
                    "and Troubleshooting 6, Post-Charging and Billing 2 and Refunds 2 questions. A missing or "
                    "renamed section, or a wrong number of questions, fails the test."),
                   _FQ + ["Read the page title.", "Read the eight section headings in order.",
                          "Count the questions under each section."],
                   "Title and eight sections show in order with 6, 2, 4, 4, 5, 6, 2 and 2 questions."),
    "FAQ-002": _faq_section(2, "Introduction", 6, "What is Charge_iN by Mahindra and How can I add my vehicle in the app"),
    "FAQ-003": _faq_section(3, "Planning and Booking", 2, "Can I book a charging slot in advance"),
    "FAQ-004": _faq_section(4, "Payments and Wallet", 4, "How do I add money to my Charge_iN wallet"),
    "FAQ-005": _faq_section(5, "Charging Process", 4, "How do I start my charging session"),
    "FAQ-006": _faq_section(6, "During Charging", 5, "What should I do in case of an emergency or fire"),
    "FAQ-007": _faq_section(7, "Support and Troubleshooting", 6, "What are the customer support numbers"),
    "FAQ-008": _faq_section(8, "Post-Charging and Billing", 2, "How will I receive invoice after a charging session"),
    "FAQ-009": _faq_section(9, "Refunds", 2, "How can I request a refund and When will I receive my refund"),
    "FAQ-010": _sp(10, "FAQ's", "Verify the FAQ's text is free of the spelling and grammar errors found in review",
                   (_FQ_INTRO + "A review of all 31 answers found five text errors: the question Are the stations "
                    "24*7 available has no question mark, visible locations pins should be location pins, proceed to "
                    "payment pay has a stray word, We'll thrive to resolve should say strive, and receive invoice "
                    "should be receive an invoice. The test opens the questions concerned and checks that none of "
                    "these errors is still shown. Each error found is listed in the actual result."),
                   _FQ + ["Open each question named in the review.", "Look for the reviewed wrong wording.",
                          "List every error still present.", "Pass only when no error is found."],
                   "None of the five reviewed spelling or grammar errors appears in the FAQ's text."),

    # ------------------------------------------------------------------------------------------ Complaint or Grievance
    "CG-001": _sp(1, "Complaint or Grievance", "Verify Complaint or Grievance opens with Open, Closed and Create a ticket",
                  (_CG_INTRO + "This test checks that the screen opens correctly from the More menu. It reads the "
                   "screen title, which must be Complaint, and looks for the Open tab, the Closed tab and the Create a "
                   "ticket button at the bottom of the screen. Any missing element fails the test, because the user "
                   "could not follow their tickets or raise a new one. The screenshot shows the whole screen. Nothing "
                   "is created or changed by this test."),
                  _CG + ["Check the screen title reads Complaint.", "Check the Open and Closed tabs.",
                         "Check the Create a ticket button."],
                  "Complaint screen shows the Open and Closed tabs and the Create a ticket button."),
    "CG-002": _sp(2, "Complaint or Grievance", "Verify the Open tab lists open tickets with their id, remarks and date",
                  (_CG_INTRO + "This test checks the list of tickets that are still open. The test selects the Open "
                   "tab and reads each ticket card on the screen. Every card must show a numeric Ticket Id, the "
                   "remarks the user entered, and the reported date and time in the format month, day, year and "
                   "time. If the account has no open ticket, an empty-state message must be shown instead. A card "
                   "with a missing id or a badly formatted date fails the test."),
                  _CG + ["Select the Open tab.", "Read each ticket card on the screen.",
                         "Check the Ticket Id, remarks and date."],
                  "Open tab lists open tickets with a numeric id, remarks and date, or an empty message."),
    "CG-003": _sp(3, "Complaint or Grievance", "Verify the Closed tab lists closed tickets or shows its empty message",
                  (_CG_INTRO + "This test checks the list of tickets that are already closed. The test selects the "
                   "Closed tab and reads the screen. The tab must either list the closed tickets of the account, each "
                   "with its Ticket Id, or show the message No closed complaint found when there are none. The test "
                   "account currently has no closed ticket, so the message is expected. A blank tab with neither "
                   "tickets nor the message fails the test. The test then returns to the Open tab."),
                  _CG + ["Select the Closed tab.", "Read the tickets or the empty message.",
                         "Return to the Open tab."],
                  "Closed tab lists closed tickets, or shows No closed complaint found when there are none."),
    "CG-004": _sp(4, "Complaint or Grievance", "Verify an open ticket opens Complaint Detail with the same id and its history",
                  (_CG_INTRO + "This test checks the detail page of a ticket. The test notes the Ticket Id of the "
                   "first open ticket and taps the arrow on its card. The Complaint Detail screen must open and show "
                   "the same Issue ID, the status, the Charging Station, the Description, the Attachment section and "
                   "the History of the ticket. A different id, or a missing section, fails the test. The screenshot "
                   "shows the detail page. The test then goes back to the list without changing the ticket."),
                  _CG + ["Note the id of the first open ticket.", "Tap the arrow on that ticket card.",
                         "Check Issue ID, status, station and description.", "Check the Attachment and History sections."],
                  "Complaint Detail shows the same Issue ID with status, station, description, attachment and history."),
    "CG-005": _sp(5, "Complaint or Grievance", "Verify Create a ticket opens the Raise A Complaint form with Submit",
                  (_CG_INTRO + "This test checks the entry point for a new ticket. The test taps Create a ticket at the "
                   "bottom of the Complaint screen. The Raise A Complaint form must open with its title and its Submit "
                   "button. The individual fields of the form are covered in detail by the Support Ticket test cases. "
                   "A different screen, or a form without the Submit button, fails the test. The test then goes back "
                   "without filling in the form, so no ticket is created."),
                  _CG + ["Tap Create a ticket.", "Check the title Raise A Complaint.",
                         "Check the Submit button.", "Go back without filling the form."],
                  "Create a ticket opens the Raise A Complaint form with its title and Submit button."),
    "CG-006": _sp(6, "Complaint or Grievance", "Verify Back from an empty Raise A Complaint form creates no ticket",
                  (_CG_INTRO + "This test checks that leaving the new ticket form does not create anything. The test "
                   "notes the first ticket in the Open list, taps Create a ticket, and then presses Back without "
                   "filling in any field. The app must return to the Complaint screen, and the first ticket in the "
                   "Open list must be the same as before, which shows that no empty ticket was created. Any other "
                   "screen, or a new ticket at the top of the list, fails the test."),
                  _CG + ["Note the first ticket in the Open list.", "Tap Create a ticket.",
                         "Press Back without filling the form.", "Check the Open list is unchanged."],
                  "Back returns to the Complaint screen, and the Open list is unchanged; no ticket is created."),
    "CG-007": _sp(7, "Complaint or Grievance", "Verify the back arrow on the Complaint screen returns to the More menu",
                  (_CG_INTRO + "This test checks the way out of the Complaint screen. The test taps the back arrow at "
                   "the top left of the screen. The app must close the Complaint screen and show the More menu again, "
                   "with Complaint or Grievance in its list, so that the user can continue to another screen. Any "
                   "other screen, or no change at all, fails the test. The screenshot shows the More menu. Nothing is "
                   "created or changed by this test."),
                  _CG + ["Tap the back arrow at the top left.", "Check the More menu is shown.",
                         "Check Complaint or Grievance is listed."],
                  "Back arrow closes the Complaint screen and shows the More menu again."),

    # ------------------------------------------------------------------------------------------ Support Ticket
    "ST-001": _sp(1, "Support Ticket", "Verify Raise A Complaint shows every field, both checkboxes and Submit",
                  (_ST_INTRO + "This test checks that the form offers everything needed to raise a support ticket. It "
                   "reads the form and checks the title Raise A Complaint, the Select Category Type, Select Category "
                   "and Select Sub Category dropdowns, the Enter Charging Station Name field, the Enter remarks box, "
                   "Attach Doc, the Authorised to call checkbox, the declaration checkbox with its full text, and "
                   "Submit. Any missing or changed element fails the test." + _ST_SAFE),
                  _ST + ["Check the three dropdowns and their hints.", "Check the station and remarks fields.",
                         "Check Attach Doc, both checkboxes and Submit."],
                  "Form shows the three dropdowns, station, remarks, Attach Doc, both checkboxes and Submit."),
    "ST-002": _sp(2, "Support Ticket", "Verify the Category Type dropdown offers Complaint, Inquiry and Request",
                  (_ST_INTRO + "This test checks the first dropdown of the form, Category Type, which decides the kind "
                   "of ticket. The test opens the dropdown and reads all its options. Apart from the Select Category "
                   "Type hint, the options must be exactly Complaint, Inquiry and Request, in this order. A missing, "
                   "extra or renamed option fails the test, and the options shown are recorded in the actual result. "
                   "The dropdown is closed again without choosing anything." + _ST_SAFE),
                  _ST + ["Open the Category Type dropdown.", "Read all the options.",
                         "Check they are Complaint, Inquiry and Request."],
                  "Category Type offers exactly the three options Complaint, Inquiry and Request."),
    "ST-003": _sp(3, "Support Ticket", "Verify the Category list changes with the chosen Category Type",
                  (_ST_INTRO + "This test checks that the Category dropdown depends on the Category Type. For each "
                   "type in turn the test chooses it and reads the Category options. Complaint must offer Payments, "
                   "App usage, Charger, Others and Payments again; Inquiry must offer App usage, Charger, Charging, "
                   "Others, Payments and Business Inquiry; Request must offer Charger and Chargers. These lists are "
                   "the current app data, and any change fails the test." + _ST_SAFE),
                  _ST + ["Choose each Category Type in turn.", "Open the Category dropdown each time.",
                         "Compare the options with the expected list."],
                  "Category options follow the chosen Category Type and match the expected lists."),
    "ST-004": _sp(4, "Support Ticket", "Verify the Sub Category list changes with the chosen Category",
                  (_ST_INTRO + "This test checks that the Sub Category dropdown depends on the Category. With "
                   "Category Type Inquiry, the test chooses App usage, Charger, Others, Charging and Payments in turn "
                   "and reads the Sub Category options each time. App usage must offer seven options such as Scan QR "
                   "code and Book a slot, Charger six, Others four, Charging five, and Payments only Others. Any "
                   "change to these lists fails the test." + _ST_SAFE),
                  _ST + ["Choose Category Type Inquiry.", "Choose each Category in turn.",
                         "Read and compare the Sub Category options."],
                  "Sub Category options follow the chosen Category and match the expected lists."),
    "ST-005": _sp(5, "Support Ticket", "Verify choosing the Payments category shows the 24 to 48 hours notice",
                  (_ST_INTRO + "This test checks the notice for payment problems. Refunds can take a while, so users "
                   "are asked to wait before raising a payment complaint. The test chooses Category Type Inquiry and "
                   "then the Payments category. A dialog must appear with the text Kindly wait for 24 to 48 Hours "
                   "before registering a payment related complaints, followed by the note about refunds, and an OK "
                   "button that closes it. A missing or changed notice fails the test." + _ST_SAFE),
                  _ST + ["Choose Category Type Inquiry.", "Choose the Payments category.",
                         "Read the notice text.", "Tap OK to close it."],
                  "Payments shows the 24 to 48 hours waiting notice, and OK closes it."),
    "ST-006": _sp(6, "Support Ticket", "Verify the categories have no duplicates and each one has sub categories",
                  (_ST_INTRO + "This test checks the quality of the dropdown data. For every Category Type it reads "
                   "the Category list and looks for a category that appears twice; it then chooses each category and "
                   "checks that the Sub Category dropdown offers at least one option, because Submit requires a sub "
                   "category. On staging, Payments appears twice under Complaint, and Business Inquiry and Chargers "
                   "have no sub category, so such tickets cannot be raised. Each problem is listed." + _ST_SAFE),
                  _ST + ["Choose each Category Type in turn.", "Look for categories listed twice.",
                         "Choose each category and open Sub Category.", "List categories without sub categories."],
                  "No category is listed twice, and every category offers at least one sub category."),
    "ST-007": _sp(7, "Support Ticket", "Verify the Charging Station field suggests a registered station and fills it",
                  (_ST_INTRO + "This test checks the Charging Station Name field, which helps the user name the station "
                   "the ticket is about. The test types Bikaner into the field. The app must show a list of matching "
                   "registered stations below the field, and the test taps the first suggestion. The field must then "
                   "hold the full station name, Bikanerwala Garhmukteshwar (Charge_IN by Mahindra). If no suggestion "
                   "appears, or the field keeps only the typed text, the test fails." + _ST_SAFE),
                  _ST + ["Type Bikaner in the Charging Station field.", "Tap the first suggestion below the field.",
                         "Check the field holds the full station name."],
                  "Typing Bikaner suggests the registered station, and choosing it fills the full name."),
    "ST-008": _sp(8, "Support Ticket", "Verify Submit with an empty form asks the user to select the Category Type",
                  (_ST_INTRO + "This test checks the first validation of the form. Without choosing or typing anything, "
                   "the test taps Submit. The app must stop the request on the phone, show the message Please Select "
                   "Category Type, and keep the form open, because the Category Type is the first required field. The "
                   "message is read from the Android toast, and the screenshot is taken while it is shown. Leaving "
                   "the form or another message fails the test." + _ST_SAFE),
                  _ST + ["Leave every field empty.", "Tap Submit.", "Check the message about Category Type."],
                  "App shows Please Select Category Type and keeps the Raise A Complaint form open."),
    "ST-009": _sp(9, "Support Ticket", "Verify Submit with only the Category Type asks the user to select a Category",
                  (_ST_INTRO + "This test checks the second validation of the form. The test chooses Category Type "
                   "Complaint, leaves every other field empty, and taps Submit. The app must stop the request on the "
                   "phone, show the message Please select category, and keep the form open with the chosen type. The "
                   "message is read from the Android toast, and the screenshot is taken while it is shown. Leaving "
                   "the form or another message fails the test." + _ST_SAFE),
                  _ST + ["Choose Category Type Complaint.", "Leave the other fields empty.", "Tap Submit.",
                         "Check the message about Category."],
                  "App shows Please select category and keeps the form open with Complaint chosen."),
    "ST-010": _sp(10, "Support Ticket", "Verify Submit without a Sub Category asks the user to select a sub category",
                  (_ST_INTRO + "This test checks the third validation of the form. The test chooses Category Type "
                   "Complaint and Category App usage, leaves Sub Category and the other fields empty, and taps Submit. "
                   "The app must stop the request on the phone, show the message Please select sub category, and keep "
                   "the form open. The message is read from the Android toast, and the screenshot is taken while it "
                   "is shown. Leaving the form or another message fails the test." + _ST_SAFE),
                  _ST + ["Choose Complaint and App usage.", "Leave Sub Category empty.", "Tap Submit.",
                         "Check the message about sub category."],
                  "App shows Please select sub category and keeps the form open."),
    "ST-011": _sp(11, "Support Ticket", "Verify Submit without remarks asks the user to enter the ticket details",
                  (_ST_INTRO + "This test checks that a ticket cannot be raised without a description. The test chooses "
                   "Complaint, App usage and the sub category Scan QR code, leaves the remarks box empty, and taps "
                   "Submit. The app must stop the request on the phone, show the message Please enter details, and "
                   "keep the form open with the choices made. The message is read from the Android toast, and the "
                   "screenshot is taken while it is shown." + _ST_SAFE),
                  _ST + ["Choose Complaint, App usage and Scan QR code.", "Leave the remarks box empty.",
                         "Tap Submit.", "Check the message Please enter details."],
                  "App shows Please enter details and keeps the form open with the choices made."),
    "ST-012": _sp(12, "Support Ticket", "Verify Submit without the declaration tick asks the user to accept it",
                  (_ST_INTRO + "This test checks that the user must confirm the declaration before a ticket is raised. "
                   "The test chooses Complaint, App usage and Scan QR code, types a remark, leaves the declaration "
                   "checkbox unticked, and taps Submit. The app must stop the request on the phone, show the message "
                   "Please check here by declaration., and keep the form open. The message is read from the Android "
                   "toast, and the screenshot is taken while it is shown." + _ST_SAFE),
                  _ST + ["Choose Complaint, App usage and Scan QR code.", "Type a remark.",
                         "Leave the declaration unticked and tap Submit.", "Check the message about the declaration."],
                  "App shows Please check here by declaration. and keeps the form open."),
    "ST-013": _sp(13, "Support Ticket", "Verify Authorised to call asks for phone consent and follows the answer",
                  (_ST_INTRO + "This test checks the Authorised to call checkbox. When it is tapped, the app must ask "
                   "for consent with the text By selecting this option, I provide my consent to be contacted over "
                   "phone in case any further information is required, with NO and YES. The test answers NO and "
                   "checks that the box stays unticked, then taps it again, answers YES, and checks that the box is "
                   "ticked. A changed text or wrong state fails the test." + _ST_SAFE),
                  _ST + ["Tap Authorised to call and read the consent.", "Answer NO and check the box is unticked.",
                         "Tap it again and answer YES.", "Check the box is ticked."],
                  "Consent text appears; NO leaves the box unticked and YES ticks it."),
    "ST-014": _sp(14, "Support Ticket", "Verify Attach Doc attaches an image from the phone and can remove it",
                  (_ST_INTRO + "This test checks attaching a picture to a ticket. A small generated test image is put "
                   "on the phone first, so no personal photo is used. The test taps Attach Doc, checks the options "
                   "Upload Image and Upload Document, chooses Upload Image, then Photo(s), selects the test image and "
                   "taps Done. The form must show the attachment with a remove icon; the label text is recorded. The "
                   "test removes the attachment and deletes the test image." + _ST_SAFE),
                  _ST + ["Tap Attach Doc and check both upload options.", "Choose Upload Image, then Photo(s).",
                         "Select the test image and tap Done.", "Check it is attached, then remove it."],
                  "Test image is attached with a remove icon, and removing it restores Attach Doc."),
    "ST-015": _sp(15, "Support Ticket", "Verify Attach Doc refuses a document larger than the 5 MB upload limit",
                  (_ST_INTRO + "This test checks the 5 MB limit for attachments. A generated 6 MB PDF test file is put "
                   "in the Download folder of the phone first. The test taps Attach Doc, chooses Upload Document, and "
                   "selects that file in the document picker. The app must refuse the file with a message and keep "
                   "Attach Doc empty. On staging the file is accepted without a message, so the test fails. The test "
                   "file is deleted from the phone afterwards." + _ST_SAFE),
                  _ST + ["Tap Attach Doc and choose Upload Document.", "Select the 6 MB test PDF.",
                         "Check the app refuses the file.", "Delete the test file from the phone."],
                  "A 6 MB document is refused with a message, and Attach Doc stays empty."),
}
