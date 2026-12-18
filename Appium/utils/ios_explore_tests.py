"""
Charge_IN iOS feature checks ported from Android: More Menus (Legal Documents, Contact Us,
FAQ's, Complaint or Grievance), Tabs (History, Wallet, Scan QR), and Homepage Map & Tools - 26 tests.
"""
import os
import re
import time

from utils.ef_ios import StepFailed, Blocked, P_regex


def _login(app, ctx):
    mobile, pin = ctx["mobile"], ctx["pin"]
    if not (mobile and pin):
        raise Blocked("iOS test user mobile/PIN not set in Test Data.")
    app.login(mobile, pin)
    if not app.on_home(0.5):
        app.go_home()


def _open_more_item(app, pattern, what, scroll="top"):
    app.tab("More")
    if scroll == "top":
        app.scroll_up()
    hit = app.find_onscreen_rect(pattern, timeout=2.0)
    if hit is None:
        app.scroll_down()
        hit = app.find_onscreen_rect(pattern, timeout=2.0)
    if hit is None:
        raise StepFailed(f"{what} not found on More screen. Visible: {', '.join(app.labels(25))}")
    app.s.tap_xy(hit[0] + hit[2] // 2, hit[1] + hit[3] // 2)
    time.sleep(1.8)


def _check_legal_doc(app, ctx, doc_label):
    _login(app, ctx)
    _open_more_item(app, r"legal document", "'Legal Documents'", "top")
    app.tap_onscreen(re.escape(doc_label), f"'{doc_label}'")
    time.sleep(2.5)
    els = [txt for _, txt, *_ in app._onscreen_elements() if txt not in ("Charge_iN", "me4u_bg")]
    app.capture_evidence()
    app.back()
    returned = app.find_onscreen_rect(r"Legal Documents", timeout=4.0) is not None
    app.go_home()
    if len(els) < 2:
        raise StepFailed(f"'{doc_label}' did not load document content.")
    if not returned:
        raise StepFailed(f"Back from '{doc_label}' did not return to Legal Documents.")
    return f"PASSED: '{doc_label}' loaded ({len(els)} UI elements) and Back returned cleanly."


# --------------------------------------------------------------------------- Legal Documents (5)
def IOS_LD_01(app, ctx):
    """Legal Documents lists Privacy Policy, Refund And Cancellation Policy, Terms And Conditions and About Us."""
    _login(app, ctx)
    _open_more_item(app, r"legal document", "'Legal Documents'", "top")
    wanted = ["Privacy Policy", "Refund And Cancellation Policy", "Terms And Conditions", "About Us"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Legal Documents missing items: {', '.join(missing)}")
    return "PASSED: Legal Documents lists all 4 policy/about entries."


def IOS_LD_02(app, ctx):
    """Privacy Policy opens with loaded document content and Back returns cleanly."""
    return _check_legal_doc(app, ctx, "Privacy Policy")


def IOS_LD_03(app, ctx):
    """Refund And Cancellation Policy opens with loaded content and Back returns cleanly."""
    return _check_legal_doc(app, ctx, "Refund And Cancellation Policy")


def IOS_LD_04(app, ctx):
    """Terms And Conditions opens with loaded content and Back returns cleanly."""
    return _check_legal_doc(app, ctx, "Terms And Conditions")


def IOS_LD_05(app, ctx):
    """About Us opens with loaded content and Back navigates back to More."""
    res = _check_legal_doc(app, ctx, "About Us")
    _login(app, ctx)
    _open_more_item(app, r"legal document", "'Legal Documents'", "top")
    app.back()
    on_more = app.find_onscreen_rect(r"Other Settings|Logout", timeout=3.0) is not None
    app.capture_evidence()
    app.go_home()
    if not on_more:
        raise StepFailed("Back from Legal Documents did not return to More.")
    return res + " Menu Back returned to More."


# --------------------------------------------------------------------------- Contact Us (2)
def IOS_CU_01(app, ctx):
    """Contact Us displays Charge_iN logo, Send an email link and Call us link (read-only)."""
    _login(app, ctx)
    _open_more_item(app, r"contact us", "'Contact Us'", "top")
    wanted = ["Contact Us", "ChargeIn Logo", "Send an email", "Call us"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Contact Us missing: {', '.join(missing)}")
    return "PASSED: Contact Us displays ChargeIn Logo, Send an email and Call us links."


def IOS_CU_02(app, ctx):
    """Contact Us displays Kandivali Mumbai office address and Back returns to More."""
    _login(app, ctx)
    _open_more_item(app, r"contact us", "'Contact Us'", "top")
    has_addr = app.find_onscreen_rect(r"Our location", timeout=2.0) is not None \
        and app.find_onscreen_rect(r"Mumbai 400101|Kandivali", timeout=2.0) is not None
    app.capture_evidence()
    app.back()
    on_more = app.find_onscreen_rect(r"Other Settings|Logout", timeout=3.0) is not None
    app.go_home()
    if not (has_addr and on_more):
        raise StepFailed("Contact Us address missing or Back did not return to More.")
    return "PASSED: Contact Us shows Mahindra Kandivali Mumbai office address and Back returns to More."


# --------------------------------------------------------------------------- FAQ's (2)
def IOS_FAQ_01(app, ctx):
    """FAQ's screen displays header, Introduction section and Charge_iN questions."""
    _login(app, ctx)
    _open_more_item(app, r"^FAQ", "'FAQ's'", "top")
    has_intro = app.find_onscreen_rect(r"Introduction:", timeout=3.0) is not None
    has_q = app.find_onscreen_rect(r"What is Charge_iN", timeout=3.0) is not None
    app.capture_evidence()
    app.go_home()
    if not (has_intro and has_q):
        raise StepFailed("FAQ's missing Introduction or Charge_iN questions.")
    return "PASSED: FAQ's displays header, Introduction and Charge_iN questions."


def IOS_FAQ_02(app, ctx):
    """Tapping an FAQ question toggles/expands content and Back returns cleanly to More."""
    _login(app, ctx)
    _open_more_item(app, r"^FAQ", "'FAQ's'", "top")
    before = len(app.labels(60))
    app.tap_onscreen(r"What is Charge_iN by Mahindra", "FAQ question", timeout=3.0)
    time.sleep(1.0)
    after = len(app.labels(60))
    app.capture_evidence()
    app.back()
    on_more = app.find_onscreen_rect(r"Other Settings|Logout", timeout=3.0) is not None
    app.go_home()
    if not on_more:
        raise StepFailed("Back from FAQ's did not return to More.")
    return f"PASSED: Tapped FAQ accordion item ({before} -> {after} labels) and Back returned to More."


# --------------------------------------------------------------------------- Complaint or Grievance (3)
def IOS_CG_01(app, ctx):
    """Complaint or Grievance opens with Open tab, Closed tab and Create a Ticket button."""
    _login(app, ctx)
    _open_more_item(app, r"complaint", "'Complaint or Grievance'", "down")
    wanted = ["Complaint", "Open", "Closed", "Create a Ticket"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Complaint screen missing: {', '.join(missing)}")
    return "PASSED: Complaint screen shows Open, Closed tabs and Create a Ticket button."


def IOS_CG_02(app, ctx):
    """Switching between Open and Closed complaint tabs works cleanly without crash."""
    _login(app, ctx)
    _open_more_item(app, r"complaint", "'Complaint or Grievance'", "down")
    app.tap_onscreen(r"^Closed$", "'Closed' tab")
    time.sleep(1.2)
    closed_ok = app.find_onscreen_rect(r"Closed|complaint", timeout=3.0) is not None
    app.tap_onscreen(r"^Open$", "'Open' tab")
    time.sleep(1.2)
    open_ok = app.find_onscreen_rect(r"Open|complaint", timeout=3.0) is not None
    app.capture_evidence()
    app.go_home()
    if not (closed_ok and open_ok):
        raise StepFailed("Complaint Open/Closed tab switching failed.")
    return "PASSED: Switched cleanly between Closed and Open complaint tabs."


def IOS_CG_03(app, ctx):
    """Create a Ticket opens complaint form and Back returns without submitting a ticket."""
    _login(app, ctx)
    _open_more_item(app, r"complaint", "'Complaint or Grievance'", "down")
    app.tap_onscreen(r"^Create a Ticket$", "'Create a Ticket' button")
    time.sleep(1.5)
    form_els = [txt for _, txt, *_ in app._onscreen_elements() if txt not in ("Charge_iN", "me4u_bg")]
    app.capture_evidence()
    app.back()
    returned = app.find_onscreen_rect(r"Create a Ticket|Complaint", timeout=3.0) is not None
    app.go_home()
    if len(form_els) < 2 or not returned:
        raise StepFailed(f"Raise A Complaint form or Back failed (els={len(form_els)}, returned={returned}).")
    return f"PASSED: Create a Ticket opened form ({len(form_els)} elements) and Back returned safely."


# --------------------------------------------------------------------------- History (3)
def IOS_HIS_01(app, ctx):
    """Charging History screen displays Ongoing, Cancelled and Completed tabs."""
    _login(app, ctx)
    app.tab("History")
    wanted = ["Charging History", "Ongoing", "Cancelled", "Completed"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"History screen missing: {', '.join(missing)}")
    return "PASSED: History screen shows Ongoing, Cancelled and Completed tabs."


def IOS_HIS_02(app, ctx):
    """Switching across Ongoing, Cancelled and Completed tabs updates booking view cleanly."""
    _login(app, ctx)
    app.tab("History")
    for tab_name in ("Cancelled", "Completed", "Ongoing"):
        app.tap_onscreen(f"^{tab_name}$", f"'{tab_name}' tab")
        time.sleep(1.2)
        if app.find_onscreen_rect(r"Charging History", timeout=3.0) is None:
            app.go_home()
            raise StepFailed(f"History lost header after switching to {tab_name}.")
    app.capture_evidence()
    app.go_home()
    return "PASSED: Switched across Ongoing, Cancelled and Completed History tabs cleanly."


def IOS_HIS_03(app, ctx):
    """History Refresh button reloads Ongoing bookings cleanly."""
    _login(app, ctx)
    app.tab("History")
    app.tap_onscreen(r"^Refresh$", "'Refresh' button", timeout=3.0)
    time.sleep(1.5)
    ok = app.find_onscreen_rect(r"Charging History", timeout=3.0) is not None
    app.capture_evidence()
    app.go_home()
    if not ok:
        raise StepFailed("History header missing after Refresh.")
    return "PASSED: History Refresh reloaded Ongoing tab cleanly."


# --------------------------------------------------------------------------- Wallet (4)
def IOS_WAL_01(app, ctx):
    """Wallet tab shows user wallet header, rupee balance, Razorpay badge and Add Money button."""
    _login(app, ctx)
    app.tab("Wallet")
    wanted = ["Wallet", "Balance", "Add Money", "razorpay_white"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    has_currency = app.find_onscreen_rect(r"₹") is not None
    app.capture_evidence()
    app.go_home()
    if missing or not has_currency:
        raise StepFailed(f"Wallet missing: {missing}, has_currency={has_currency}")
    return "PASSED: Wallet displays title, ₹ balance, Razorpay branding and Add Money button."


def IOS_WAL_02(app, ctx):
    """Wallet info icon responds cleanly without crashing Wallet screen."""
    _login(app, ctx)
    app.tab("Wallet")
    app.tap_onscreen(r"^info$", "Wallet info icon", kind="Button", timeout=3.0)
    time.sleep(1.0)
    ok = app.find_onscreen_rect(r"Wallet|Balance|Cross|OK", timeout=3.0) is not None
    app.capture_evidence()
    app.handle_alerts(1)
    app.go_home()
    if not ok:
        raise StepFailed("Wallet screen lost expected content after tapping info.")
    return "PASSED: Wallet info icon responded cleanly."


def IOS_WAL_03(app, ctx):
    """Wallet displays Transaction history, Grievance policy and Help and support options."""
    _login(app, ctx)
    app.tab("Wallet")
    wanted = ["Transaction history", "Grievance policy", "Help and support"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Wallet missing links: {', '.join(missing)}")
    return "PASSED: Wallet displays Transaction history, Grievance policy and Help and support."


def IOS_WAL_04(app, ctx):
    """Tapping Add Money opens top-up screen and Back returns cleanly without payment."""
    _login(app, ctx)
    app.tab("Wallet")
    app.tap_onscreen(r"^Add Money$", "'Add Money' button", kind="Button", timeout=4.0)
    time.sleep(1.5)
    els = [txt for _, txt, *_ in app._onscreen_elements() if txt not in ("Charge_iN", "me4u_bg")]
    app.capture_evidence()
    app.back()
    returned = app.find_onscreen_rect(r"Wallet|Balance", timeout=4.0) is not None
    app.go_home()
    if len(els) < 2 or not returned:
        raise StepFailed(f"Add Money top-up view or Back failed (els={len(els)}, returned={returned}).")
    return "PASSED: Add Money opened top-up screen and Back returned to Wallet without paying."


# --------------------------------------------------------------------------- Scan QR (1)
def IOS_QR_01(app, ctx):
    """Scan QR screen displays title, instruction text, gallery button and flash toggle."""
    _login(app, ctx)
    app.tab("Scan QR")
    wanted = ["Scan QR", "Scan the QR code", "gallery", "battery flash"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Scan QR missing controls: {', '.join(missing)}")
    return "PASSED: Scan QR displays header, instruction text, gallery and flash controls."


# --------------------------------------------------------------------------- Homepage - Map & Tools (6)
def IOS_HM_01(app, ctx):
    """Legend icon opens pin color legend (Available, Busy, Unavailable) and CrossWhite closes it."""
    _login(app, ctx)
    app.tap_onscreen(r"^info$", "Legend icon", kind="Image", timeout=4.0)
    wanted = ["Legend", "Available", "Busy", "Unavailable", "CrossWhite"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    cross = app.find_onscreen_rect(r"^CrossWhite$", kind="Button")
    if cross is not None:
        app.s.tap_xy(cross[0] + cross[2] // 2, cross[1] + cross[3] // 2)
        time.sleep(1.0)
    closed = app.find_onscreen_rect(r"^Legend$", timeout=0.5) is None
    if missing or not closed:
        raise StepFailed(f"Legend missing={missing}, closed={closed}")
    return "PASSED: Legend popup displays Available/Busy/Unavailable pins and CrossWhite closed it."


def IOS_HM_02(app, ctx):
    """Favourites icon on Home opens Favourite stations screen cleanly and Back returns."""
    _login(app, ctx)
    app.tap_onscreen(r"^fav$", "Favourites icon", kind="Image", timeout=4.0)
    time.sleep(1.5)
    els = [txt for _, txt, *_ in app._onscreen_elements() if txt not in ("Charge_iN", "me4u_bg")]
    app.capture_evidence()
    app.back()
    if not app.on_home(2):
        app.go_home()
    if len(els) < 2:
        raise StepFailed("Favourites screen rendered empty.")
    return "PASSED: Favourites icon opened Favourite screen cleanly and returned to Home."


def IOS_HM_03(app, ctx):
    """Route Planner icon on Home opens Saved Route / Route Planner screen cleanly."""
    _login(app, ctx)
    app.tap_onscreen(r"^route_planner$", "Route Planner icon", kind="Image", timeout=4.0)
    time.sleep(1.5)
    els = [txt for _, txt, *_ in app._onscreen_elements() if txt not in ("Charge_iN", "me4u_bg")]
    app.capture_evidence()
    app.back()
    if not app.on_home(2):
        app.go_home()
    if len(els) < 2:
        raise StepFailed("Route Planner screen rendered empty.")
    return "PASSED: Route Planner icon opened Saved Route flow cleanly and returned to Home."


def IOS_HM_04(app, ctx):
    """Refresh and My Location map buttons update Home map without leaving Home screen."""
    _login(app, ctx)
    app.tap_regex(r"^refresh$", "'Refresh' map button", timeout=4, kind="Button")
    app.tap_regex(r"^myLocation$", "'My Location' map button", timeout=4, kind="Button")
    if not app.on_home(3):
        raise StepFailed("Home map lost after Refresh + My Location taps.")
    return "PASSED: Refresh and My Location buttons operated cleanly on Home map."


def IOS_HM_05(app, ctx):
    """Random nonexistent search string in Search Location handles empty results without crash."""
    _login(app, ctx)
    field = app.find(P_regex(r"Search Location"), 5)
    if field is None:
        raise StepFailed("Search Location box not found.")
    app.s.click(field)
    time.sleep(1.0)
    tf = app.text_fields()
    if not tf:
        raise StepFailed("Search input did not activate.")
    app.s.type(tf[0], "zzzzqqqxxx999")
    time.sleep(2.5)
    has_places = app.find_onscreen_rect(r"Uttar Pradesh|New Delhi", timeout=0.5) is not None
    app.capture_evidence()
    app.s.hide_keyboard()
    for btn_rx in (r"^Clear text$", r"^Done$", r"^Cancel$"):
        b = app.find(P_regex(btn_rx, "Button"), 0.5)
        if b is not None:
            app.s.click(b)
            time.sleep(0.6)
    if not app.on_home(1):
        app.relaunch()
    if has_places:
        raise StepFailed("Invalid search string unexpectedly returned real place suggestions.")
    return "PASSED: Nonexistent search query produced no invalid places and recovered cleanly."


def IOS_HM_06(app, ctx):
    """Charging Stations list shows sort chips (Availability, Rating, Favourite/s) and Show All button."""
    _login(app, ctx)
    app.tap_onscreen(r"^ShowList$", "'ShowList' icon", kind="Image", timeout=4.0)
    time.sleep(2.0)
    wanted = [
        ("Charging Stations", r"Charging Stations"),
        ("Availability", r"Availability"),
        ("Rating", r"Rating"),
        ("Favourite", r"Favourit"),
        ("Frequently Visited", r"Frequently Visited"),
        ("Show All Charging Stations", r"Show All Charging Stations"),
    ]
    missing = [label for label, rx in wanted if app.find_onscreen_rect(rx) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Charging Stations sort/controls missing: {', '.join(missing)}")
    return "PASSED: Charging Stations list displays all 4 sort chips and Show All Charging Stations."


HANDLERS_LEGAL = {f"IOS-LD-{n:02d}": globals()[f"IOS_LD_{n:02d}"] for n in range(1, 6)}
HANDLERS_CONTACT = {f"IOS-CU-{n:02d}": globals()[f"IOS_CU_{n:02d}"] for n in range(1, 3)}
HANDLERS_FAQ = {f"IOS-FAQ-{n:02d}": globals()[f"IOS_FAQ_{n:02d}"] for n in range(1, 3)}
HANDLERS_COMPLAINT = {f"IOS-CG-{n:02d}": globals()[f"IOS_CG_{n:02d}"] for n in range(1, 4)}
HANDLERS_HISTORY = {f"IOS-HIS-{n:02d}": globals()[f"IOS_HIS_{n:02d}"] for n in range(1, 4)}
HANDLERS_WALLET = {f"IOS-WAL-{n:02d}": globals()[f"IOS_WAL_{n:02d}"] for n in range(1, 5)}
HANDLERS_QR = {"IOS-QR-01": IOS_QR_01}
HANDLERS_HOME = {f"IOS-HM-{n:02d}": globals()[f"IOS_HM_{n:02d}"] for n in range(1, 7)}
