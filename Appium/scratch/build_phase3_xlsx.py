"""Charge_IN Phase 3 release — App (Android + iOS) feature/regression test cases."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = Path(r"D:\Charge_IN App\Phase 3 Test Cases\Charge_IN_Phase3_App_TestCases.xlsx")
OUT.parent.mkdir(parents=True, exist_ok=True)

FONT = "Arial"
NAVY = "1F3864"; BLUE = "2E5496"; LIGHT = "D9E1F2"; AMBER = "FFF2CC"; GREEN = "E2EFDA"; WHITE = "FFFFFF"
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
wb = Workbook()

# ---------------- Cover
cover = wb.active
cover.title = "Cover & Scope"
cover.sheet_view.showGridLines = False
cover.column_dimensions["A"].width = 24
cover.column_dimensions["B"].width = 100
cover.merge_cells("A1:B1")
t = cover.cell(1, 1, "Charge_IN — Phase 3 Release Test Cases (Android + iOS App)")
t.font = Font(name=FONT, bold=True, size=17, color=WHITE)
t.fill = PatternFill("solid", fgColor=NAVY)
t.alignment = Alignment(horizontal="center", vertical="center")
cover.row_dimensions[1].height = 34
rows = [
    ("Client / App", "Mahindra — Charge_IN (EV charging app), Android + iOS. App version 1.1.13+ (release build)."),
    ("Release", "Phase 3"),
    ("Prepared on", "23-Oct-2026"),
    ("Scope", "APP features only (Android + iOS). CMS / Web Portal features are DEFERRED and not covered in this sheet."),
    ("Status", "DRAFT — for review before the release regression run"),
    ("", ""),
    ("Phase 3 app features under test",
     "F1. Standardize app title across screens (Charge_iN) + icon.\n"
     "F2. Show an indication when filters are active (internal filters; designs pending from designer).\n"
     "F3. Quick filter and modal (Filter screen) must stay in sync — incl. fixes:\n"
     "      i.  BUG: applying 'Available' still shows unavailable pins on the map.\n"
     "      ii. iOS: tapping 'Nearby Stations' does not zoom the map in.\n"
     "      iii.'Nearby' label must show the distance in brackets, e.g. 'Nearby Stations (20 Km)'.\n"
     "F4. Fix Back-navigation / map-pin issue.\n"
     "F5. Amber colour palette for the 'Busy' station state."),
    ("", ""),
    ("App areas involved (verified in-app)",
     "Home map (BottomNavigationBarActivity): 'Available' and 'Nearby Stations (20 Km)' quick toggles, Filter icon, "
     "map markers/pins, map legend (information_legends).  Filter screen (FilterActivity): Radius (km), Connectors, "
     "Availability, Clear, Apply."),
    ("Legend", "Pri P0=release blocker / P1=high / P2=medium.  Type: Regression (fix verification), UI, Functional, Negative.  "
     "Platform = Android / iOS / Both.  Yellow 'Actual Result' & 'Status' filled by the tester (Pass/Fail/Blocked)."),
    ("Note", "F2 indicator design is pending; verify an active-filter indication exists and matches the final design when available. "
     "Confirm exact pin/colour hex values with the design spec for F5."),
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
        fill = AMBER if label in ("Phase 3 app features under test", "Scope", "Note") else LIGHT
        crow(r, label, value, fill)
        cover.row_dimensions[r].height = max(18, 15 * (value.count("\n") + 1 + len(value) // 100))
    r += 1

# ---------------- Test cases
ws = wb.create_sheet("Phase 3 App Test Cases")
ws.sheet_view.showGridLines = False
headers = ["TC ID", "Feature", "Scenario / Title", "Platform", "Type", "Pri",
           "Preconditions", "Test Steps", "Expected Result", "Locators / Screen",
           "Actual Result", "Status", "Remarks"]
widths = [9, 20, 32, 10, 12, 6, 22, 44, 42, 26, 20, 9, 18]
for i, (h, w) in enumerate(zip(headers, widths), 1):
    c = ws.cell(1, i, h)
    c.font = Font(name=FONT, bold=True, size=10, color=WHITE)
    c.fill = PatternFill("solid", fgColor=BLUE)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = BORDER
    ws.column_dimensions[get_column_letter(i)].width = w
ws.row_dimensions[1].height = 30
ws.freeze_panes = "A2"
PRE = "Charge_IN release build installed; user logged in; on Home map."

# id, feature, title, platform, type, pri, precond, steps, expected, locators
C = [
 # F1 — Title & icon
 ("P3-001","F1 Title & Icon","App launcher icon is the standard Charge_iN icon","Both","UI","P1",
  "App installed on home screen.","1. View the app icon on the launcher.","Icon is the official Charge_iN icon (correct art, not a placeholder/old icon).","Launcher"),
 ("P3-002","F1 Title & Icon","App name/title is consistently 'Charge_iN' across screens","Both","UI","P1",
  PRE,"1. Open Login, Home, and each More sub-screen header.\n2. Read every title/brand text.","All screens spell the brand the same way ('Charge_iN'); no mixed casing like 'Charge_IN' / 'CHARGEIN' / 'ChargeiN' across headers.","header_txt (all activities)"),
 ("P3-003","F1 Title & Icon","Splash / login branding shows Charge_iN","Both","UI","P2",
  "App just launched.","1. Observe splash and login logo.","Branding/logo reads Charge_iN by Mahindra, consistent with the standard.","login_logo"),

 # F2 — active filter indication
 ("P3-010","F2 Filter Indicator","Active-filter indicator appears when a filter is applied","Both","UI","P0",
  PRE,"1. Open Filter.\n2. Change Radius / pick a Connector / set Availability.\n3. Apply.\n4. Return to Home and look at the Filter icon.","The Filter icon (or Home) shows a clear 'filters active' indication (badge/dot/highlight) per the approved design.","filter_icon, filter_layout"),
 ("P3-011","F2 Filter Indicator","No indicator at default / after Clear","Both","UI","P1",
  PRE,"1. Ensure no filter set (or open Filter > Clear > Apply).\n2. Look at the Filter icon.","No active-filter indicator is shown when filters are at default or cleared.","filter_icon, reset_btn"),
 ("P3-012","F2 Filter Indicator","Indicator persists while the filter is active","Both","UI","P2",
  "A filter is applied.","1. Apply a filter.\n2. Navigate to another tab and back to Home.","The active-filter indicator still shows while the filter remains applied.","filter_icon"),

 # F3 — quick & modal filter sync
 ("P3-020","F3 Filter Sync","Applying 'Available' shows ONLY available pins (bug fix 3.i)","Both","Regression","P0",
  PRE,"1. Tap the 'Available' quick toggle on Home.\n2. Inspect the map pins.","Map shows only AVAILABLE station pins; NO unavailable pins remain. (Regression for the reported bug.)","available_constl, Map Marker"),
 ("P3-021","F3 Filter Sync","Quick filter and modal Filter stay in sync","Both","Functional","P0",
  PRE,"1. Set 'Available' via the quick toggle.\n2. Open the Filter screen and check Availability.\n3. Change Availability in the modal, Apply.\n4. Check the quick toggle state.","The state matches both ways — quick selection is reflected in the modal, and modal changes reflect on the quick toggle/map.","available_constl, availability_header_txt, apply_btn"),
 ("P3-022","F3 Filter Sync","iOS: tapping 'Nearby Stations' zooms the map in (bug fix 3.ii)","iOS","Regression","P0",
  PRE,"1. Tap 'Nearby Stations (20 Km)'.","Map zooms in to the nearby stations area (iOS parity with Android). (Regression for the iOS no-zoom bug.)","nearby_station_constll"),
 ("P3-023","F3 Filter Sync","'Nearby' label shows distance in brackets (fix 3.iii)","Both","UI","P2",
  PRE,"1. Read the Nearby toggle label on Home.","Label shows the distance in brackets, e.g. 'Nearby Stations (20 Km)', consistently on Android and iOS.","nearby_station_txt"),
 ("P3-024","F3 Filter Sync","Modal Availability filter result matches quick toggle","Both","Functional","P1",
  PRE,"1. Open Filter > set Availability = Available > Apply.\n2. Compare map with the quick 'Available' toggle result.","Both produce the same filtered set of available pins.","availability_header_txt, apply_btn, available_constl"),
 ("P3-025","F3 Filter Sync","Clear resets both modal and quick filter state","Both","Functional","P1",
  "A filter is applied.","1. Open Filter > Clear > Apply.\n2. Check quick toggles and map.","Filters reset everywhere; map shows the default (all) pins; quick toggles return to default.","reset_btn, apply_btn"),

 # F4 — back / pin issue
 ("P3-030","F4 Back / Pin","Back from station detail returns to map with pins intact","Both","Regression","P0",
  PRE,"1. Tap a station pin/marker to open its detail.\n2. Press Back (hardware/toolbar).","Returns to the Home map with all pins still shown correctly; no blank map, no missing pins, no crash. (Pin-issue fix.)","Map Marker, backBtn"),
 ("P3-031","F4 Back / Pin","Back respects the screen stack (no unexpected exit)","Both","Negative","P1",
  PRE,"1. Navigate Home > Filter > station detail.\n2. Press Back repeatedly.","Back steps through screens in order and does not skip screens or exit the app unexpectedly.","backBtn"),
 ("P3-032","F4 Back / Pin","Applied filter is retained after Back from a station","Both","Functional","P1",
  "A filter is applied and the map is filtered.","1. Apply a filter.\n2. Open a station detail.\n3. Press Back.","The map returns still filtered (filter and pins preserved), not reset to all pins.","backBtn, filter_icon"),

 # F5 — Amber (Busy) colour
 ("P3-040","F5 Amber (Busy)","Busy stations render in Amber on the map","Both","UI","P1",
  PRE,"1. Locate a station in 'Busy' state on the map.","The busy station pin uses the approved Amber colour (distinct from Available/Unavailable). Confirm hex against the design spec.","Map Marker"),
 ("P3-041","F5 Amber (Busy)","Map legend shows Amber = Busy","Both","UI","P1",
  PRE,"1. Open the map legend (information/legend button).","Legend lists the 'Busy' state with the Amber swatch matching the pins.","information_legends"),
 ("P3-042","F5 Amber (Busy)","Amber used consistently for Busy in list/details","Both","UI","P2",
  PRE,"1. Open a busy station's details / connector status.","The Busy state uses the same Amber consistently across map, list and details.","chargingStationBottom"),
]

type_fill = {"Regression": "FCE4E4", "Negative": "FCE4E4", "Functional": GREEN, "UI": "EAF1FB"}
pri_fill = {"P0": "F4B183", "P1": "FFE699", "P2": "D9D9D9"}
plat_fill = {"iOS": "E7E6F7", "Android": "E2F0D9", "Both": "FFFFFF"}

r = 2
last = None
for (tcid, feat, title, plat, typ, pri, pre, steps, exp, loc) in C:
    if feat != last:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(headers))
        b = ws.cell(r, 1, f"▌ {feat}")
        b.font = Font(name=FONT, bold=True, size=10, color=NAVY)
        b.fill = PatternFill("solid", fgColor=LIGHT)
        b.alignment = Alignment(vertical="center")
        for col in range(1, len(headers)+1):
            ws.cell(r, col).border = BORDER
        r += 1; last = feat
    vals = [tcid, feat, title, plat, typ, pri, pre, steps, exp, loc, "", "", ""]
    for col, v in enumerate(vals, 1):
        c = ws.cell(r, col, v)
        mono = col == 10
        c.font = Font(name="Consolas" if mono else FONT, size=8 if mono else 9, bold=(col == 1))
        c.alignment = Alignment(vertical="top", wrap_text=True,
                                horizontal="center" if col in (1,4,5,6,12) else "left")
        c.border = BORDER
        if col == 4 and v in plat_fill: c.fill = PatternFill("solid", fgColor=plat_fill[v])
        if col == 5 and v in type_fill: c.fill = PatternFill("solid", fgColor=type_fill[v])
        if col == 6 and v in pri_fill:  c.fill = PatternFill("solid", fgColor=pri_fill[v])
        if col in (11, 12): c.fill = PatternFill("solid", fgColor="FFFDE7")
    nlines = max(steps.count("\n")+1, len(exp)//40 + 1, len(pre)//24 + 1)
    ws.row_dimensions[r].height = max(34, 12 * nlines)
    r += 1

r += 1
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(headers))
lg = ws.cell(r, 1,
    "Legend:  Pri P0=release blocker / P1=high / P2=medium.  Type colour: red=Regression/Negative, green=Functional, blue=UI.  "
    "Platform: iOS-only cases are the iOS-specific fixes (e.g. Nearby zoom); all others run on Android AND iOS.  "
    "Yellow 'Actual Result' & 'Status' = filled by tester (Pass/Fail/Blocked).  F2 indicator & F5 Amber hex: confirm against the design spec.")
lg.font = Font(name=FONT, size=9, italic=True, color="7F6000")
lg.fill = PatternFill("solid", fgColor=AMBER)
lg.alignment = Alignment(vertical="center", wrap_text=True)
ws.row_dimensions[r].height = 50

wb.save(OUT)
print(f"Saved: {OUT}")
print(f"Test cases: {len(C)}")
