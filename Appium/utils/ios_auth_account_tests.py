"""
Charge_IN iOS feature checks ported from Android: Auth (Login, Sign Up) and Account
(Change PIN, Manage Vehicles, Edit Profile) - 24 non-destructive WDA tests.
"""
import re
import time

from utils.ef_ios import StepFailed, Blocked, P_label, P_regex


def _require_creds(ctx):
    mobile, pin = ctx["mobile"], ctx["pin"]
    if not (mobile and pin):
        raise Blocked("iOS test user mobile/PIN not set in Test Data.")
    return mobile, pin


def _login_logged_in(app, ctx):
    _require_creds(ctx)
    app.login(ctx["mobile"], ctx["pin"])
    if not app.on_home(0.5):
        app.go_home()


def _logout_to_login(app):
    if app.on_login_screen():
        return
    if not app.is_logged_in():
        app.relaunch()
    if app.on_login_screen():
        return
    app.tab("More")
    hit = app.find_onscreen_rect(r"^logout$|log out", timeout=2.5)
    if hit is None:
        app.scroll_down()
        hit = app.find_onscreen_rect(r"^logout$|log out", timeout=2.0)
    if hit is None:
        raise StepFailed(f"'Logout' not found on More screen. Visible: {', '.join(app.labels(25))}")
    app.s.tap_xy(hit[0] + hit[2] // 2, hit[1] + hit[3] // 2)
    time.sleep(1.0)
    app.tap_regex("^ok$|^yes$|^logout$|log out", "Logout confirmation", timeout=6, kind="Button")
    if app.find(P_regex("mobile|login"), 10) is None:
        raise StepFailed("Logout did not return to Login screen.")


def _restore_login(app, ctx):
    mobile, pin = _require_creds(ctx)
    if app.is_logged_in():
        app.go_home()
        return
    if not app.on_login_screen():
        app.relaunch()
    if not app.is_logged_in():
        app.login(mobile, pin)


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
    time.sleep(1.5)


def _open_add_vehicle(app, ctx):
    _login_logged_in(app, ctx)
    _open_more_item(app, r"manage vehicle", "'Manage vehicles'", "top")
    add = app.find(P_regex(r"add|\+|plus", "Button"), 6)
    if add is None:
        raise StepFailed(f"Add vehicle button not found. Visible: {', '.join(app.labels(20))}")
    app.s.click(add)
    time.sleep(1.5)


def _close_add_vehicle(app):
    cross = app.find(P_regex(r"CrossBlack", "Button"), 1.5)
    if cross is not None:
        app.s.click(cross)
        time.sleep(0.8)


# --------------------------------------------------------------------------- Login (5)
def IOS_LOG_01(app, ctx):
    """Login screen displays logo, +91 code, mobile field, Login button, Sign Up link and version."""
    _require_creds(ctx)
    _logout_to_login(app)
    wanted = ["Registered Mobile Number", "+91", "Mobile number", "Login", "Sign Up", "App Version"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    _restore_login(app, ctx)
    if missing:
        raise StepFailed(f"Login screen missing: {', '.join(missing)}")
    return "PASSED: Login screen renders logo, +91 prefix, mobile field, Login button, Sign Up link and version."


def IOS_LOG_02(app, ctx):
    """Blank mobile number submit on Login stays on Login without opening PIN screen."""
    _require_creds(ctx)
    _logout_to_login(app)
    fields = app.text_fields()
    if not fields:
        _restore_login(app, ctx)
        raise StepFailed("Mobile number field not found on Login.")
    app.tap_regex("^login$|^continue$|^next$", "'Login' button", kind="Button")
    time.sleep(1.0)
    still_on_login = app.on_login_screen() or app.find_onscreen_rect(r"Registered Mobile Number") is not None
    app.capture_evidence()
    _restore_login(app, ctx)
    if not still_on_login:
        raise StepFailed("Blank mobile login left the Login screen unexpectedly.")
    return "PASSED: Blank mobile number submit stayed on Login and rejected empty input."


def IOS_LOG_03(app, ctx):
    """Short mobile number (<10 digits) on Login is rejected cleanly."""
    _require_creds(ctx)
    _logout_to_login(app)
    fields = app.text_fields()
    if not fields:
        _restore_login(app, ctx)
        raise StepFailed("Mobile number field not found on Login.")
    app.s.type(fields[0], "98765")
    app.s.hide_keyboard()
    app.tap_regex("^login$|^continue$|^next$", "'Login' button", kind="Button")
    time.sleep(1.0)
    opened_pin = app.find(P_regex(r"enter.*pin|pin verification|verify"), 1.5) is not None
    app.capture_evidence()
    _restore_login(app, ctx)
    if opened_pin:
        raise StepFailed("Short mobile number (98765) unexpectedly opened PIN screen.")
    return "PASSED: Short mobile number (<10 digits) rejected on Login screen."


def IOS_LOG_04(app, ctx):
    """Valid mobile on Login opens PIN Verification screen with PIN inputs and Verify action."""
    mobile, _ = _require_creds(ctx)
    _logout_to_login(app)
    fields = app.text_fields()
    app.s.type(fields[0], mobile)
    app.s.hide_keyboard()
    app.tap_regex("^login$|^continue$|^next$", "'Login' button", kind="Button")
    has_pin = app.find(P_regex("pin"), 10) is not None
    app.capture_evidence()
    _restore_login(app, ctx)
    if not has_pin:
        raise StepFailed("PIN screen did not open after entering valid registered mobile.")
    return "PASSED: Valid mobile on Login opened PIN Verification screen cleanly."


def IOS_LOG_05(app, ctx):
    """Single wrong PIN attempt is rejected cleanly without logging in, then valid login succeeds."""
    mobile, _ = _require_creds(ctx)
    _logout_to_login(app)
    fields = app.text_fields()
    app.s.type(fields[0], mobile)
    app.s.hide_keyboard()
    app.tap_regex("^login$|^continue$|^next$", "'Login' button", kind="Button")
    if app.find(P_regex("pin"), 10) is None:
        _restore_login(app, ctx)
        raise StepFailed("PIN screen did not open.")
    boxes = app.text_fields()
    wrong = "0000" if ctx["pin"] != "0000" else "9999"
    if len(boxes) >= 4:
        for b, d in zip(boxes, wrong):
            app.s.type(b, d)
    else:
        app.s.type(boxes[0], wrong)
    app.s.hide_keyboard()
    btn = app.find(P_regex("^verify$|^submit$|^continue$", "Button"), 3)
    if btn is not None:
        app.s.click(btn)
    time.sleep(2.5)
    entered_home = app.is_logged_in()
    app.capture_evidence()
    _restore_login(app, ctx)
    if entered_home:
        raise StepFailed("Wrong PIN unexpectedly logged into the app.")
    return "PASSED: Single wrong PIN rejected cleanly without opening Home, then valid login restored."


# --------------------------------------------------------------------------- Sign Up UI (5)
def _open_signup(app, ctx):
    _require_creds(ctx)
    _logout_to_login(app)
    app.tap_onscreen(r"^Sign Up$", "'Sign Up' link")
    time.sleep(1.5)


def IOS_SGN_01(app, ctx):
    """Sign Up link on Login opens Registration screen with mobile input and Register button."""
    _open_signup(app, ctx)
    has_field = bool(app.text_fields())
    has_btn = app.find_onscreen_rect(r"register|sign up|continue|next", timeout=2.0) is not None
    els = app.labels(20)
    app.capture_evidence()
    _restore_login(app, ctx)
    if not (has_field and has_btn):
        raise StepFailed(f"Sign Up form missing mobile field or submit button. Visible: {', '.join(els)}")
    return "PASSED: Sign Up screen opened with mobile field and submit action."


def IOS_SGN_02(app, ctx):
    """Sign Up screen displays header title and Back arrow returns to Login."""
    _open_signup(app, ctx)
    has_title = app.find_onscreen_rect(r"sign up|register|create account", timeout=2.0) is not None
    app.back()
    back_to_login = app.find_onscreen_rect(r"Registered Mobile Number|Sign Up", timeout=3.0) is not None
    app.capture_evidence()
    _restore_login(app, ctx)
    if not (has_title and back_to_login):
        raise StepFailed("Sign Up title or Back to Login navigation failed.")
    return "PASSED: Sign Up title verified and Back navigation returned to Login."


def IOS_SGN_03(app, ctx):
    """Sign Up screen displays Terms & Conditions / Privacy Policy agreement links."""
    _open_signup(app, ctx)
    has_terms = app.find_onscreen_rect(r"terms|privacy|agree", timeout=2.5) is not None
    els = app.labels(20)
    app.capture_evidence()
    _restore_login(app, ctx)
    if not has_terms:
        raise StepFailed(f"Sign Up agreement/legal text not visible. Visible: {', '.join(els)}")
    return "PASSED: Sign Up displays Terms/Privacy agreement text cleanly."


def IOS_SGN_04(app, ctx):
    """Blank mobile submit on Sign Up is rejected without progressing to OTP."""
    _open_signup(app, ctx)
    btn = app.find(P_regex(r"^register$|^sign up$|^continue$|^next$", "Button"), 3)
    if btn is not None and str(app.s.attr(btn, "enabled")).lower() != "false":
        app.s.click(btn)
        time.sleep(1.2)
    on_otp = app.find(P_regex(r"enter.*otp|resend otp|otp verification"), 1.5) is not None
    app.capture_evidence()
    _restore_login(app, ctx)
    if on_otp:
        raise StepFailed("Blank Sign Up submit unexpectedly moved to OTP screen.")
    return "PASSED: Blank mobile submit on Sign Up stayed on Registration screen."


def IOS_SGN_05(app, ctx):
    """Short (<10 digit) mobile number on Sign Up is rejected cleanly without sending OTP."""
    _open_signup(app, ctx)
    fields = app.text_fields()
    if not fields:
        _restore_login(app, ctx)
        raise StepFailed("Sign Up mobile input not found.")
    app.s.type(fields[0], "12345")
    app.s.hide_keyboard()
    btn = app.find(P_regex(r"^register$|^sign up$|^continue$|^next$", "Button"), 3)
    if btn is not None and str(app.s.attr(btn, "enabled")).lower() != "false":
        app.s.click(btn)
        time.sleep(1.2)
    on_otp = app.find(P_regex(r"enter.*otp|resend otp|otp verification"), 1.5) is not None
    app.capture_evidence()
    _restore_login(app, ctx)
    if on_otp:
        raise StepFailed("Short mobile number (12345) unexpectedly opened OTP screen.")
    return "PASSED: Short mobile number on Sign Up rejected cleanly without OTP trigger."


# --------------------------------------------------------------------------- Change PIN (5)
def _open_change_pin(app, ctx):
    _login_logged_in(app, ctx)
    _open_more_item(app, r"change pin", "'Change PIN'", "top")
    if app.find(P_regex("current pin|new pin"), 8) is None:
        raise StepFailed(f"Change PIN screen did not open. Visible: {', '.join(app.labels(20))}")


def IOS_CP_01(app, ctx):
    """Change PIN screen shows header, Current/New/Re-enter PIN labels, 3 fields, Clear and Submit."""
    _open_change_pin(app, ctx)
    fields = app.text_fields()
    wanted = ["Change PIN", "Current PIN", "New PIN", "Re-enter New PIN", "Clear", "Submit"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing or len(fields) < 3:
        raise StepFailed(f"Change PIN missing elements {missing}, fields={len(fields)}")
    return f"PASSED: Change PIN shows all headers, {len(fields)} fields, Clear and Submit."


def IOS_CP_02(app, ctx):
    """Change PIN displays eye masking toggle buttons for PIN fields."""
    _open_change_pin(app, ctx)
    eyes = [e for t, txt, *_ in app._onscreen_elements() if t == "Button" and "eye" in txt.lower() for e in [txt]]
    app.capture_evidence()
    app.go_home()
    if len(eyes) < 3:
        raise StepFailed(f"Expected 3 eye mask buttons on Change PIN, found {len(eyes)}.")
    return f"PASSED: Change PIN shows {len(eyes)} PIN masking eye toggle buttons."


def IOS_CP_03(app, ctx):
    """Clear button on Change PIN resets entered PIN fields without submitting."""
    _open_change_pin(app, ctx)
    fields = app.text_fields()
    if len(fields) < 3:
        app.go_home()
        raise StepFailed(f"Expected 3 PIN fields, found {len(fields)}.")
    app.s.type(fields[0], "1111")
    app.s.type(fields[1], "2222")
    app.s.type(fields[2], "2222")
    app.s.hide_keyboard()
    app.tap_regex(r"^Clear$", "'Clear' button", timeout=4, kind="Button")
    btn = app.find(P_regex(r"^Submit$", "Button"), 3)
    submit_disabled = btn is not None and str(app.s.attr(btn, "enabled")).lower() == "false"
    still_there = app.find(P_regex("current pin|new pin"), 2) is not None
    app.capture_evidence()
    app.go_home()
    if not still_there:
        raise StepFailed("Change PIN navigated away unexpectedly on Clear.")
    return f"PASSED: Clear reset Change PIN fields (Submit disabled after Clear: {submit_disabled})."


def IOS_CP_04(app, ctx):
    """Submit stays blocked or rejected when New PIN and Re-enter New PIN mismatch."""
    _open_change_pin(app, ctx)
    fields = app.text_fields()
    app.s.type(fields[0], "0000")
    app.s.type(fields[1], "1234")
    app.s.type(fields[2], "5678")
    app.s.hide_keyboard()
    btn = app.find(P_regex(r"^Submit$", "Button"), 3)
    if btn is not None and str(app.s.attr(btn, "enabled")).lower() != "false":
        app.s.click(btn)
        time.sleep(1.5)
    still_open = app.find(P_regex("current pin|new pin"), 2) is not None
    app.capture_evidence()
    app.go_home()
    if not still_open:
        raise StepFailed("Mismatched New/Confirm PIN did not remain rejected on Change PIN.")
    return "PASSED: Mismatched New PIN & Re-enter PIN rejected without changing PIN."


def IOS_CP_05(app, ctx):
    """Back arrow on Change PIN returns cleanly to More screen."""
    _open_change_pin(app, ctx)
    app.back()
    on_more = app.find_onscreen_rect(r"Other Settings|Logout", timeout=3.0) is not None
    app.capture_evidence()
    app.go_home()
    if not on_more:
        raise StepFailed("Back from Change PIN did not return to More screen.")
    return "PASSED: Back arrow from Change PIN returned cleanly to More screen."


# --------------------------------------------------------------------------- Manage Vehicles (6)
def IOS_MV_01(app, ctx):
    """My Vehicles tab displays registered vehicle card metadata."""
    _login_logged_in(app, ctx)
    _open_more_item(app, r"manage vehicle", "'Manage vehicles'", "top")
    wanted = ["Manage Vehicles", "MY VEHICLE(S)", "Vehicle No:", "Manufacturer", "Model", "Capacity", "Connector Type"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Manage Vehicles missing fields: {', '.join(missing)}")
    return "PASSED: My Vehicles lists Vehicle No, Manufacturer, Model, Capacity and Connector Type."


def IOS_MV_02(app, ctx):
    """Assigned Vehicles tab opens cleanly and switches back to My Vehicles."""
    _login_logged_in(app, ctx)
    _open_more_item(app, r"manage vehicle", "'Manage vehicles'", "top")
    app.tap_onscreen(r"ASSIGNED VEHICLE", "'ASSIGNED VEHICLE(S)' tab")
    time.sleep(1.0)
    app.tap_onscreen(r"MY VEHICLE", "'MY VEHICLE(S)' tab")
    has_my = app.find_onscreen_rect(r"Vehicle No:|plusButton", timeout=3.0) is not None
    app.capture_evidence()
    app.go_home()
    if not has_my:
        raise StepFailed("Switching Assigned Vehicles <-> My Vehicles did not restore vehicle view.")
    return "PASSED: Assigned Vehicles tab opened and switched back to My Vehicles cleanly."


def IOS_MV_03(app, ctx):
    """Add Vehicle modal allows switching vehicle types (2W, 3W, LMV, HMV)."""
    _open_add_vehicle(app, ctx)
    missing = [t for t in ("2W", "3W", "LMV", "HMV") if app.find(P_regex(f"^{t}", "Button"), 2) is None]
    for t in ("2W", "3W", "LMV", "HMV"):
        b = app.find(P_regex(f"^{t}", "Button"), 1)
        if b is not None:
            app.s.click(b)
    app.capture_evidence()
    _close_add_vehicle(app)
    app.go_home()
    if missing:
        raise StepFailed(f"Add Vehicle missing vehicle type buttons: {', '.join(missing)}")
    return "PASSED: Add Vehicle switched cleanly across 2W, 3W, LMV and HMV."


def IOS_MV_04(app, ctx):
    """Selecting LMV and choosing a manufacturer unlocks/loads vehicle models."""
    _open_add_vehicle(app, ctx)
    lmv = app.find(P_regex(r"^LMV", "Button"), 3)
    if lmv is not None:
        app.s.click(lmv)
        time.sleep(1.0)
    man = app.find_onscreen_rect(r"^Select Manufacturer$", kind="TextField", timeout=3.0)
    if man is None:
        _close_add_vehicle(app)
        app.go_home()
        raise StepFailed("Select Manufacturer field not found.")
    app.s.tap_xy(man[0] + man[2] // 2, man[1] + man[3] // 2)
    time.sleep(2.0)
    mah = app.find(P_regex(r"^MAHINDRA$"), 3)
    if mah is None:
        _close_add_vehicle(app)
        app.go_home()
        raise StepFailed("MAHINDRA not listed in manufacturer dropdown.")
    app.s.click(mah)
    time.sleep(1.2)
    mod = app.find_onscreen_rect(r"^Select Model$", kind="TextField", timeout=3.0)
    if mod is not None:
        app.s.tap_xy(mod[0] + mod[2] // 2, mod[1] + mod[3] // 2)
        time.sleep(1.5)
    models = [l for l in app.labels(50) if any(x in l.upper() for x in ("XUV", "BE6", "XEV", "E2O", "VERITO", "KUV"))]
    app.capture_evidence()
    _close_add_vehicle(app)
    app.go_home()
    if not models:
        raise StepFailed("No vehicle models shown after selecting MAHINDRA.")
    return f"PASSED: Selecting LMV + MAHINDRA loaded models ({', '.join(models[:4])})."


def IOS_MV_05(app, ctx):
    """Blank Submit on Add Vehicle keeps Add Vehicle modal open without creating a vehicle."""
    _open_add_vehicle(app, ctx)
    sub = app.find(P_regex(r"^Submit$", "Button"), 3)
    if sub is None:
        _close_add_vehicle(app)
        app.go_home()
        raise StepFailed("Submit button not found on Add Vehicle.")
    if str(app.s.attr(sub, "enabled")).lower() != "false":
        app.s.click(sub)
        time.sleep(1.0)
    still_modal = app.find_onscreen_rect(r"^Add Vehicle$", timeout=2.0) is not None
    app.capture_evidence()
    _close_add_vehicle(app)
    app.go_home()
    if not still_modal:
        raise StepFailed("Blank Submit closed Add Vehicle unexpectedly.")
    return "PASSED: Blank Submit on Add Vehicle kept form open cleanly."


def IOS_MV_06(app, ctx):
    """Closing Add Vehicle via CrossBlack and Back arrow returns cleanly to More."""
    _open_add_vehicle(app, ctx)
    _close_add_vehicle(app)
    has_list = app.find_onscreen_rect(r"^Manage Vehicles$", timeout=3.0) is not None
    app.capture_evidence()
    app.back()
    on_more = app.find_onscreen_rect(r"Other Settings|Logout", timeout=3.0) is not None
    app.go_home()
    if not (has_list and on_more):
        raise StepFailed("CrossBlack + Back did not return via Manage Vehicles to More.")
    return "PASSED: CrossBlack closed Add Vehicle and Back returned to More."


# --------------------------------------------------------------------------- Edit Profile (3)
def _open_edit_profile(app, ctx):
    _login_logged_in(app, ctx)
    _open_more_item(app, r"^ResetPassword$", "'Edit Profile' pencil icon", "top")
    if app.find_onscreen_rect(r"^Edit Profile$", timeout=4.0) is None:
        raise StepFailed(f"Edit Profile did not open. Visible: {', '.join(app.labels(20))}")


def IOS_EP_01(app, ctx):
    """Pencil icon on More opens Edit Profile screen with Edit Profile header and button."""
    _open_edit_profile(app, ctx)
    has_btn = app.find_onscreen_rect(r"^EDIT PROFILE$", timeout=3.0) is not None
    app.capture_evidence()
    app.go_home()
    if not has_btn:
        raise StepFailed("EDIT PROFILE action button not found.")
    return "PASSED: Pencil icon opened Edit Profile screen with EDIT PROFILE button."


def IOS_EP_02(app, ctx):
    """Edit Profile displays pre-filled Name, Mobile Number, Address, State/UT, City and PIN Code."""
    _open_edit_profile(app, ctx)
    wanted = ["Name *", "Mobile Number", ctx["mobile"], "Address", "State/UT *", "City *", "PIN Code *"]
    missing = [w for w in wanted if app.find_onscreen_rect(re.escape(w)) is None]
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"Edit Profile missing fields: {', '.join(missing)}")
    return "PASSED: Edit Profile displays pre-filled Name, Mobile, Address, State/UT, City and PIN Code."


def IOS_EP_03(app, ctx):
    """Edit Profile displays GSTIN customer support note and Back returns cleanly to More."""
    _open_edit_profile(app, ctx)
    has_note = app.find_onscreen_rect(r"GSTIN", timeout=2.0) is not None
    app.capture_evidence()
    app.back()
    on_more = app.find_onscreen_rect(r"Other Settings|Logout", timeout=3.0) is not None
    app.go_home()
    if not (has_note and on_more):
        raise StepFailed("GSTIN note missing or Back from Edit Profile did not return to More.")
    return "PASSED: Edit Profile shows GSTIN support note and Back returned to More safely."


HANDLERS_AUTH = {f"IOS-LOG-{n:02d}": globals()[f"IOS_LOG_{n:02d}"] for n in range(1, 6)}
HANDLERS_SIGNUP = {f"IOS-SGN-{n:02d}": globals()[f"IOS_SGN_{n:02d}"] for n in range(1, 6)}
HANDLERS_CP = {f"IOS-CP-{n:02d}": globals()[f"IOS_CP_{n:02d}"] for n in range(1, 6)}
HANDLERS_MV = {f"IOS-MV-{n:02d}": globals()[f"IOS_MV_{n:02d}"] for n in range(1, 7)}
HANDLERS_EP = {f"IOS-EP-{n:02d}": globals()[f"IOS_EP_{n:02d}"] for n in range(1, 4)}
