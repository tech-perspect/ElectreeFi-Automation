"""Build the Charge_IN fresh-user sanity test-case workbook — grounded in a live app walk (v1.1.13)."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = Path(r"D:\Charge_IN App\Sanity TestCases\Charge_IN_Sanity_TestCases_FreshUser.xlsx")
OUT.parent.mkdir(parents=True, exist_ok=True)

FONT = "Arial"
NAVY = "1F3864"; BLUE = "2E5496"; LIGHT = "D9E1F2"; AMBER = "FFF2CC"; GREEN = "E2EFDA"; WHITE = "FFFFFF"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = Workbook()

# ---------------------------------------------------------------- Cover sheet
cover = wb.active
cover.title = "Cover & Scope"
cover.sheet_view.showGridLines = False
cover.column_dimensions["A"].width = 26
cover.column_dimensions["B"].width = 98

cover.merge_cells("A1:B1")
t = cover.cell(1, 1, "Charge_IN App — Sanity Test Cases (Fresh User)")
t.font = Font(name=FONT, bold=True, size=18, color=WHITE)
t.fill = PatternFill("solid", fgColor=NAVY)
t.alignment = Alignment(horizontal="center", vertical="center")
cover.row_dimensions[1].height = 34

rows = [
    ("Client / App", "Mahindra — Charge_IN (EV charging app).  App version 1.1.13 (package com.mahendra.chargin)."),
    ("Platform", "Android + iOS — the same cases are to be automated on both apps."),
    ("Suite", "Sanity — Fresh User"),
    ("Prepared on", "23-Oct-2026"),
    ("Source", "Written from a live walk-through on the connected Android device (OnePlus CPH2487). "
     "Screen/field/button names and resource-ids below are taken from the real app."),
    ("Status", "DRAFT — for review before automation"),
    ("", ""),
    ("Fresh User — definition",
     "A user who has NOT activated the RazorPay wallet (min-KYC) in Charge_IN. VERIFIED in-app: the Wallet tab shows "
     "a 'Powered By RazorPay — Activate Wallet' intro (not a balance), so the user cannot top up, and therefore "
     "cannot charge or book."),
    ("Test account", "Mobile: 8824444866   |   PIN: 1234"),
    ("", ""),
    ("Login flow (verified)",
     "LoginActivity (enter mobile) → tap Login → PinActivity 'PIN Verification' (enter PIN, Verify). "
     "Forgot PIN? link present. After Verify → BottomNavigationBarActivity (Home)."),
    ("Bottom navigation (verified)", "Home · History · Scan QR · Wallet · More (5 tabs)."),
    ("More menu (verified)",
     "Profile header with an edit (pencil) icon = Edit Profile, then: Change PIN · Manage vehicles · Manage subscription · "
     "Legal Documents · Contact Us · FAQ's · Settings · Complaint or Grievance · Logout.  (The menu scrolls.)"),
    ("", ""),
    ("Fresh-user gates found in-app",
     "• Wallet → 'Activate Wallet' (RazorPay min-KYC) screen, not a balance/top-up screen.\n"
     "• Scan QR → the camera scanner opens normally (asks camera permission first run); charging is gated only AFTER "
     "scanning a charger QR (needs wallet activation).\n"
     "• History → 'No upcoming booking in Progress' (Ongoing) — no sessions.\n"
     "• Manage subscription → 'You do not have any active subscription'.  Assigned Vehicles → 'You do not have any assigned vehicles'."),
    ("Out of scope (blocked)",
     "Starting a charging session, making a booking, and topping up/activating payments — covered here only as "
     "NEGATIVE/gate checks. Positive charge/book/top-up flows will be a separate existing-user (KYC-done) suite."),
    ("", ""),
    ("How to use", "Run each case on the device; fill 'Actual Result' and set 'Status' (Pass/Fail/Blocked). "
     "Priority P0=blocker, P1=high, P2=medium. The 'Locators' column holds resource-ids to speed up automation."),
    ("Safety", "Do NOT actually delete the profile, submit a real complaint, or complete logout where a case says 'Cancel'. "
     "Change PIN cases restore the original PIN (1234) afterwards."),
]
def crow(r, label, value, fill):
    a = cover.cell(r, 1, label); b = cover.cell(r, 2, value)
    a.font = Font(name=FONT, bold=True, size=11, color=NAVY); a.fill = PatternFill("solid", fgColor=fill)
    a.alignment = Alignment(vertical="top", wrap_text=True)
    b.font = Font(name=FONT, size=11); b.alignment = Alignment(vertical="top", wrap_text=True)
    a.border = BORDER; b.border = BORDER
r = 3
for label, value in rows:
    if not label and not value:
        cover.row_dimensions[r].height = 6
    else:
        fill = AMBER if label in ("Fresh User — definition", "Test account", "Fresh-user gates found in-app",
                                  "Out of scope (blocked)", "Safety") else LIGHT
        crow(r, label, value, fill)
        cover.row_dimensions[r].height = max(18, 15 * (value.count("\n") + 1 + len(value) // 98))
    r += 1

# ---------------------------------------------------------------- Test cases
ws = wb.create_sheet("Sanity Test Cases")
ws.sheet_view.showGridLines = False
headers = ["TC ID", "Module", "Screen (Activity)", "Scenario / Title", "Type", "Pri",
           "Preconditions", "Test Steps", "Expected Result", "Locators (resource-id)",
           "Actual Result", "Status", "Platform", "Remarks"]
widths = [9, 15, 20, 32, 11, 6, 24, 44, 40, 28, 20, 9, 9, 16]
for i, (h, w) in enumerate(zip(headers, widths), 1):
    c = ws.cell(1, i, h)
    c.font = Font(name=FONT, bold=True, size=10, color=WHITE)
    c.fill = PatternFill("solid", fgColor=BLUE)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = BORDER
    ws.column_dimensions[get_column_letter(i)].width = w
ws.row_dimensions[1].height = 30
ws.freeze_panes = "A2"
PRE = "Fresh user (RazorPay wallet NOT activated); logged in as 8824444866 / PIN 1234."

# id, module, screen, title, type, pri, precond, steps, expected, locators
C = [
 # ---- Login & App
 ("SAN-001","Login","LoginActivity","App launches and shows login (mobile entry)","UI","P0",
  "App installed; device connected.","1. Cold-start Charge_IN.","Login screen shows CHARGE_IN logo, 'Registered mobile number' field (+91) and Login; 'App version - 1.1.13' at bottom.","loginID_edtxt, login_btn, signup_txt"),
 ("SAN-002","Login","PinActivity","Login with registered mobile and PIN","Positive","P0",
  "On login screen.","1. Enter 8824444866.\n2. Tap Login.\n3. On 'PIN Verification' enter 1234.\n4. Tap Verify.","8824444866/1234 → lands on Home (map) with bottom nav.","loginID_edtxt, login_btn, edt_1Txt, verify"),
 ("SAN-003","Login","PinActivity","Wrong PIN is rejected","Negative","P1",
  "On PIN Verification screen.","1. Enter mobile, Login.\n2. Enter a wrong PIN (e.g. 9999).\n3. Verify.","Error shown; not logged in; stays on PIN screen.","edt_1Txt, verify"),
 ("SAN-004","Login","PinActivity","Forgot PIN link is available","UI","P2",
  "On PIN Verification screen.","1. Observe/tap 'Forgot PIN?'.","Forgot PIN flow opens (reset via OTP).","forgotPassword"),

 # ---- Home
 ("SAN-010","Home","BottomNavigationBarActivity","Home map loads with search, Available, Nearby","UI","P0",
  PRE,"1. Land on Home.","Map renders with Search Location, Filter and Notification icons; 'Available' and 'Nearby Stations (20 Km)' toggles; map tool buttons on the right.","autoCompleteTextViewMap, filter_icon, notification_icon_map, available_station_txt, nearby_station_txt"),
 ("SAN-011","Home","BottomNavigationBarActivity","Search a station from Home search","Positive","P1",
  PRE,"1. Tap 'Search Location'.\n2. Type a station/area.\n3. Pick a result.","Suggestions appear; selecting one moves the map / opens the station.","autoCompleteTextViewMap"),
 ("SAN-012","Home > Filter","FilterActivity","Filter screen shows Radius, Connectors, Availability, Clear, Apply","UI","P1",
  PRE,"1. Tap the Filter icon.","Filter opens: 'Search by Station', 'Radius (km)' (e.g. 5 km), 'Connectors' (CCS (DC), TYPE-2 (AC), CHAdeMO (DC), DC001(DC)…), 'Availability', with Clear and Apply.","selecet_radius_spinner, connector_recycler, availability_header_txt, reset_btn, apply_btn"),
 ("SAN-013","Home > Filter","FilterActivity","Apply a filter then clear it","Positive","P1",
  PRE,"1. Open Filter.\n2. Set radius/connector/availability.\n3. Apply.\n4. Reopen Filter, tap Clear.","Apply updates the station list/map; Clear resets all filters.","reset_btn, apply_btn"),
 ("SAN-014","Home","BottomNavigationBarActivity","Available stations toggle","Positive","P2",
  PRE,"1. Tap 'Available'.","Only available stations are shown on the map.","available_constl"),
 ("SAN-015","Home","BottomNavigationBarActivity","Nearby Stations (20 Km)","Positive","P2",
  PRE,"1. Tap 'Nearby Stations (20 Km)'.","Nearby stations within 20 km are listed.","nearby_station_constll"),
 ("SAN-016","Home","BottomNavigationBarActivity","Open a station marker / details and Back","Positive","P1",
  PRE,"1. Tap a map marker or list item.\n2. View details.\n3. Back.","Station details open (name, connectors, tariff); Back returns to Home.","Map Marker"),
 ("SAN-017","Home > Notifications","NotificationActivity","Notifications page opens","UI","P2",
  PRE,"1. Tap the Notifications icon.","Notifications screen opens; fresh user shows 'No Notification found'.","notification_icon_map, no_notification_found"),

 # ---- History
 ("SAN-020","History","BottomNavigationBarActivity","Charging History opens with Ongoing/Cancelled/Completed","UI","P0",
  PRE,"1. Tap History.","'Charging History' with tabs Ongoing, Cancelled, Completed and a Refresh.","transactions, bookStatustabs, refreshLayout"),
 ("SAN-021","History","BottomNavigationBarActivity","Fresh user has no ongoing/booking history","Boundary","P1",
  PRE,"1. Open History (Ongoing).\n2. Check Cancelled/Completed.","Ongoing shows 'No upcoming booking in Progress'; no sessions for a fresh user.","no_upcoming_booking"),

 # ---- Scan QR
 ("SAN-030","Scan QR","GrantPermissionsActivity","First Scan QR asks for camera permission","UI","P1",
  PRE,"1. Tap Scan QR (first time).","Android camera permission dialog: 'Allow Charge_iN to take pictures…' (While using the app / Only this time / Don't allow).","permission_allow_foreground, permission_deny_button"),
 ("SAN-031","Scan QR","BottomNavigationBarActivity","Scan QR opens the camera scanner","UI","P0",
  PRE+" Camera allowed.","1. Tap Scan QR.","VERIFIED: scanner opens — header 'Scan QR', text 'Scan the QR code of the charger to start charging', a live camera preview with a scan line, plus 'scan from gallery' and 'flash/torch' buttons.","mainLayoutScan, previewView, scanningLine, mobile_gallery, flush_light"),

 # ---- Wallet (fresh-user gate)
 ("SAN-040","Wallet","BottomNavigationBarActivity","Wallet shows RazorPay 'Activate Wallet' (fresh user)","UI","P0",
  PRE,"1. Tap Wallet.","VERIFIED: 'Wallet — Powered By RazorPay' intro (Easy Wallet Activation / Instant Load / Quick Refunds), a T&C checkbox and an 'Activate Wallet' button; Note says 'min KYC Wallet'. No balance/top-up shown.","mainLayoutRazorPayIntro, termsCheckBox, btn_activate"),
 ("SAN-041","Wallet","BottomNavigationBarActivity","Activate Wallet requires accepting T&C","Negative","P1",
  PRE,"1. Wallet > tap 'Activate Wallet' without ticking T&C.","Activation is blocked until the T&C checkbox is ticked.","termsCheckBox, btn_activate"),

 # ---- More menu
 ("SAN-050","More","BottomNavigationBarActivity","More shows profile and all menu items","UI","P0",
  PRE,"1. Tap More.\n2. Scroll the list.","Profile header (name, mobile, edit pencil) and items: Change PIN, Manage vehicles, Manage subscription, Legal Documents, Contact Us, FAQ's, Settings, Complaint or Grievance, Logout.","user_name_txt, user_edit_txt, menu_list_recycler, logout"),

 # ---- Edit Profile
 ("SAN-051","More > Edit Profile","EditUserProfileDetailsActivity","Edit Profile opens with current values","UI","P0",
  PRE,"1. More > tap the edit (pencil) icon on the profile.","Fields pre-filled: Name*, Mobile Number, Address, State/UT* (dropdown), City* (dropdown), PIN Code*; a GSTIN note; 'Delete Profile' and 'Edit Profile' (save) buttons.","name_edtxt, mobile_edtxt, address_edtxt, state_spinner, city_spinner, zip_code_edtxt, delete_profile, update_profile"),
 ("SAN-052","More > Edit Profile","EditUserProfileDetailsActivity","Edit customer name and save","Positive","P0",
  PRE,"1. Open Edit Profile.\n2. Change Name.\n3. Tap 'Edit Profile' (save).","Name updates and persists after reopening.","name_edtxt, update_profile"),
 ("SAN-053","More > Edit Profile","EditUserProfileDetailsActivity","Edit address / State-UT / City / PIN Code","Positive","P0",
  PRE,"1. Open Edit Profile.\n2. Edit Address; pick State/UT and City; enter PIN Code.\n3. Save.","Values update and persist; City list depends on State.","address_edtxt, state_spinner, city_spinner, zip_code_edtxt"),
 ("SAN-054","More > Edit Profile","EditUserProfileDetailsActivity","PIN Code validation (6 digits)","Negative","P1",
  PRE,"1. Open Edit Profile.\n2. Enter an invalid PIN Code (e.g. 123).\n3. Save.","Validation error; save blocked until a valid 6-digit PIN Code is entered.","zip_code_edtxt, update_profile"),
 ("SAN-055","More > Edit Profile","EditUserProfileDetailsActivity","Mandatory field (Name) validation","Negative","P1",
  PRE,"1. Open Edit Profile.\n2. Clear Name (mandatory *).\n3. Save.","Mandatory validation; save blocked.","name_edtxt, update_profile"),
 ("SAN-056","More > Edit Profile","EditUserProfileDetailsActivity","Save without changes must NOT send SMS/OTP (BUG-9139 regression)","Regression","P0",
  PRE,"1. Open Edit Profile.\n2. Change nothing.\n3. Tap 'Edit Profile' (save).","No SMS/OTP is sent to the customer; no verification is triggered. (Regression for BUG-9139.)","update_profile"),
 ("SAN-057","More > Edit Profile","EditUserProfileDetailsActivity","Delete Profile shows confirmation; Cancel aborts","Safety","P1",
  PRE,"1. Open Edit Profile.\n2. Tap 'Delete Profile'.\n3. On 'Are you sure you want to delete…' tap CANCEL.","Confirmation dialog (CANCEL / OK) appears; Cancel keeps the account. DO NOT tap OK.","delete_profile, alertMessage, cancel, okay"),

 # ---- Change PIN
 ("SAN-060","More > Change PIN","ChangePinActivity","Change PIN screen opens","UI","P0",
  PRE,"1. More > Change PIN.","Fields: Current PIN, New PIN, Re-enter New PIN (each with show/hide); Clear and Submit.","current_pin_txt_one, pin_txt_one, re_enter_pin_txt_one, clearuserpinbtn, submituserpinbtn"),
 ("SAN-061","More > Change PIN","ChangePinActivity","Change PIN with valid values, then restore","Positive","P0",
  PRE,"1. Current=1234, New=5678, Re-enter=5678.\n2. Submit.\n3. Change back to 1234.","PIN change succeeds; new PIN works at login. Restore to 1234 afterwards.","current_pin_txt_one, pin_txt_one, re_enter_pin_txt_one, submituserpinbtn"),
 ("SAN-062","More > Change PIN","ChangePinActivity","Wrong current PIN rejected","Negative","P1",
  PRE,"1. Current=0000, New=5678, Re-enter=5678.\n2. Submit.","Error 'current PIN incorrect'; PIN unchanged.","current_pin_txt_one, submituserpinbtn"),
 ("SAN-063","More > Change PIN","ChangePinActivity","New vs Re-enter mismatch rejected","Negative","P1",
  PRE,"1. Current=1234, New=5678, Re-enter=8765.\n2. Submit.","Mismatch error; PIN unchanged.","pin_txt_one, re_enter_pin_txt_one, submituserpinbtn"),
 ("SAN-064","More > Change PIN","ChangePinActivity","Clear resets the fields","UI","P2",
  PRE,"1. Enter PIN fields.\n2. Tap Clear.","All PIN fields are cleared.","clearuserpinbtn"),

 # ---- Manage Vehicles
 ("SAN-070","More > Manage Vehicles","UserVehicleListActivity","My Vehicles list opens with vehicle cards","UI","P0",
  PRE,"1. More > Manage vehicles.","MY VEHICLE(S) tab shows cards: Vehicle Number, Manufacturer, Model, Capacity, Connector Type, Preferred Vehicle, Allocated Users; a per-card menu; Add Vehicle FAB.","my_vehicle, assign_vehicle, vehicle_number_val, add_vehicle_btn"),
 ("SAN-071","More > Manage Vehicles","UserVehicleListActivity","Add Vehicle form opens","UI","P0",
  PRE,"1. Open Manage vehicles.\n2. Tap the Add (+) FAB.","'Add Vehicle' dialog: Select Vehicle Types (2W/3W/LMV/HMV), Vehicle Number (mandatory), Manufacturer* and Model* dropdowns, Submit.","add_vehicle_btn, addregistrationnumbertxt, manufacturerSpinner, modelSpinner, submitvehiclebtn"),
 ("SAN-072","More > Manage Vehicles","UserVehicleListActivity","Add Vehicle mandatory validation","Negative","P1",
  PRE,"1. Open Add Vehicle.\n2. Leave Vehicle Number / Manufacturer / Model blank.\n3. Submit.","Validation shown; save blocked.","addregistrationnumbertxt, manufacturerSpinner, modelSpinner, submitvehiclebtn"),
 ("SAN-073","More > Manage Vehicles","UserVehicleListActivity","Add a vehicle with valid data","Positive","P1",
  PRE,"1. Open Add Vehicle.\n2. Pick type, enter Vehicle Number, select Manufacturer & Model.\n3. Submit.","Vehicle is saved and appears in MY VEHICLE(S).","submitvehiclebtn, vehicle_number_val"),
 ("SAN-074","More > Manage Vehicles","UserVehicleListActivity","Assigned Vehicles tab (fresh user empty)","UI","P1",
  PRE,"1. Open Manage vehicles.\n2. Tap ASSIGNED VEHICLE(S).","Shows 'You do not have any assigned vehicles'.","assign_vehicle, not_vehicle_warning"),

 # ---- Manage Subscription
 ("SAN-080","More > Manage Subscription","ActiveSubsListActivity","Subscription screen (no active plan)","UI","P1",
  PRE,"1. More > Manage subscription.","'Subscription' header; 'You do not have any active subscription'; 'Explore More' available.","explore_more_txt, no_currently_subs"),

 # ---- Legal Documents
 ("SAN-085","More > Legal Documents","LegalDocumentActivity","Legal Documents list and open a document","UI","P1",
  PRE,"1. More > Legal Documents.\n2. Open each item.","List: Privacy Policy, Refund And Cancellation Policy, Terms And Conditions, About Us; each opens its content.","privacyPolicy, refundCancellationPolicy, termsAndConditions, aboutUs"),

 # ---- Contact Us
 ("SAN-090","More > Contact Us","WebViewActivity","Contact Us opens (web page)","UI","P1",
  PRE,"1. More > Contact Us.","Contact Us web page loads inside the app (support details).","webView"),

 # ---- FAQ's
 ("SAN-095","More > FAQ's","WebViewActivity","FAQ's open and expand","UI","P2",
  PRE,"1. More > FAQ's.\n2. Expand/collapse a question.","FAQs (Charge_iN by Mahindra) load as an accordion; questions expand/collapse.","webView, accordionExample"),

 # ---- Settings
 ("SAN-100","More > Settings","SettingsActivity","Settings opens with its options","UI","P2",
  PRE,"1. More > Settings.\n2. Open each option.","Settings shows: Charging Station Visibility, Language Settings, Location Preferences (each opens its own screen).","charging_station_visibility, language_setting_constly, location_preference_constl"),

 # ---- Complaint or Grievance
 ("SAN-105","More > Complaint/Grievance","ComplainHomeActivity","Complaint list with Open/Closed tabs","UI","P1",
  PRE,"1. More > Complaint or Grievance.","'Complaint' with Open / Closed tabs, existing tickets (Ticket Id, comment, date) and a 'Create a ticket' button.","complaint_tab_layout, complaint_recycler, create_ticket_txt"),
 ("SAN-106","More > Complaint/Grievance","CreateComplainActivity","Raise a complaint — form and submit","Positive","P1",
  PRE,"1. Tap 'Create a ticket'.\n2. Pick Category Type/Category/Sub Category; enter Station & Remarks; tick declaration.\n3. Submit.","'Raise A Complaint' form submits and the ticket appears under Open.","ticket_type_spinner, category_spinner, sub_category_spinner, remark_edit_txt, here_by_decleration, submit_btn"),
 ("SAN-107","More > Complaint/Grievance","CreateComplainActivity","Complaint mandatory validation","Negative","P2",
  PRE,"1. Open 'Create a ticket'.\n2. Submit with blank fields.","Mandatory validation shown; not submitted.","submit_btn"),

 # ---- Logout
 ("SAN-110","More > Logout","BottomNavigationBarActivity","Logout confirmation — Cancel keeps session","Negative","P1",
  PRE,"1. More > Logout.\n2. On 'Are you sure you want to log out' tap CANCEL.","Dialog (CANCEL / OK) closes; user stays logged in.","logout, alertMessage, cancel, okay"),
 ("SAN-111","More > Logout","LoginActivity","Logout — confirm returns to login","Positive","P1",
  PRE,"1. More > Logout.\n2. Tap OK.","User is logged out and returns to the mobile login screen. (Log back in afterwards.)","logout, okay"),

 # ---- Fresh-user restrictions (consolidated)
 ("SAN-120","Fresh-User Restriction","BottomNavigationBarActivity","Cannot top up / wallet needs activation","Negative","P0",
  PRE,"1. Wallet tab.","Only 'Activate Wallet' (RazorPay min-KYC) is offered; no top-up/add-money for a fresh user.","mainLayoutRazorPayIntro, btn_activate"),
 ("SAN-121","Fresh-User Restriction","BottomNavigationBarActivity","Charging is gated AFTER scanning a charger QR","Negative","P0",
  PRE,"1. Scan QR (scanner opens normally).\n2. Scan a valid charger QR.\n3. Attempt to start charging.","Scanner opens fine; after scanning a charger the fresh user cannot start a session — app routes to wallet activation / KYC. TO VERIFY by scanning a real charger QR.","mainLayoutScan"),
 ("SAN-122","Fresh-User Restriction","BottomNavigationBarActivity","Cannot make a booking","Negative","P0",
  PRE,"1. Open a bookable station and try to Book.","Booking is blocked / routed to wallet activation; no booking is created.","—"),
]

type_fill = {"Negative": "FCE4E4", "Regression": "FCE4E4", "Safety": "FCE4E4",
             "Positive": GREEN, "UI": "EAF1FB", "Boundary": AMBER}
pri_fill = {"P0": "F4B183", "P1": "FFE699", "P2": "D9D9D9"}

r = 2
last = None
for (tcid, mod, screen, title, typ, pri, pre, steps, exp, loc) in C:
    top = mod.split(" > ")[0]
    if top != last:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(headers))
        b = ws.cell(r, 1, f"▌ {top}")
        b.font = Font(name=FONT, bold=True, size=10, color=NAVY)
        b.fill = PatternFill("solid", fgColor=LIGHT)
        b.alignment = Alignment(vertical="center")
        for col in range(1, len(headers)+1):
            ws.cell(r, col).border = BORDER
        r += 1; last = top
    vals = [tcid, mod, screen, title, typ, pri, pre, steps, exp, loc, "", "", "Both", ""]
    for col, v in enumerate(vals, 1):
        c = ws.cell(r, col, v)
        mono = col == 10
        c.font = Font(name="Consolas" if mono else FONT, size=8 if mono else 9, bold=(col == 1))
        c.alignment = Alignment(vertical="top", wrap_text=True,
                                horizontal="center" if col in (1,5,6,12,13) else "left")
        c.border = BORDER
        if col == 5 and v in type_fill: c.fill = PatternFill("solid", fgColor=type_fill[v])
        if col == 6 and v in pri_fill:  c.fill = PatternFill("solid", fgColor=pri_fill[v])
        if col in (11, 12): c.fill = PatternFill("solid", fgColor="FFFDE7")
    nlines = max(steps.count("\n")+1, len(exp)//38 + 1, len(loc)//30 + 1, len(pre)//26 + 1)
    ws.row_dimensions[r].height = max(34, 12 * nlines)
    r += 1

r += 1
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(headers))
lg = ws.cell(r, 1,
    "Legend:  Pri P0=blocker / P1=high / P2=medium.  Type colour: red=Negative/Regression/Safety, green=Positive, blue=UI, amber=Boundary.  "
    "Yellow 'Actual Result' & 'Status' = filled by tester (Pass/Fail/Blocked).  'Locators' = Android resource-ids for automation (iOS to be mapped).  "
    "Platform 'Both' = automate on Android + iOS.  Safety: never tap OK on Delete/Logout where the case says Cancel; restore PIN after Change-PIN tests.")
lg.font = Font(name=FONT, size=9, italic=True, color="7F6000")
lg.fill = PatternFill("solid", fgColor=AMBER)
lg.alignment = Alignment(vertical="center", wrap_text=True)
ws.row_dimensions[r].height = 58

wb.save(OUT)
print(f"Saved: {OUT}")
print(f"Test cases: {len(C)}")
