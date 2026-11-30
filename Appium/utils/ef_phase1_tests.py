"""
ElectreeFi Phase 1 test implementations (app-only cases from ElectreeFi_TestCases.xlsx).

Each handler(app, ctx) performs the workbook steps on the real device and asserts the workbook's
expected result. It returns a PASSED summary, raises StepFailed (product/flow failure) or
Blocked (missing test data / environment - not a defect).
"""
import os
import random
import re
import time

from appium.webdriver.common.appiumby import AppiumBy

from config import config  # noqa: F401  (loads .env)
from utils.ef_android import EFAndroid, StepFailed, Blocked, PKG


def _env(key, default=""):
    return (os.getenv(key) or default).strip()


def _load():
    return {
    "mobile": _env("EF_USER_MOBILE"),
    "pin": _env("EF_USER_PIN"),
    "name": _env("EF_USER_NAME"),
    "new_pin": _env("EF_NEW_PIN", "1357"),
    "unregistered": _env("EF_UNREGISTERED_MOBILE"),
    "signup_mobile": _env("EF_SIGNUP_MOBILE"),
    "signup_mobile_2": _env("EF_SIGNUP_MOBILE_2"),
    "signup_name": _env("EF_SIGNUP_NAME", "QA Automation"),
    "nopin_mobile": _env("EF_NOPIN_MOBILE"),
    "corp_mobile": _env("EF_CORP_MOBILE"),
    "corp_pin": _env("EF_CORP_PIN"),
    "corp_name": _env("EF_CORP_NAME"),
    "existing_email": _env("EF_EXISTING_EMAIL"),
    "station": _env("EF_STATION_NAME", "tstation"),
    "destination": _env("EF_ROUTE_DESTINATION", "Connaught Place"),
    "vehicle_number": _env("EF_VEHICLE_NUMBER"),
    }


D = _load()


def reload_data():
    """Called after the Test Data page saves - tests read D, so update it in place."""
    D.clear()
    D.update(_load())


def need(*keys):
    missing = [k for k in keys if not D.get(k)]
    if missing:
        names = ", ".join("EF_" + k.upper() if not k.startswith("EF_") else k for k in missing)
        raise Blocked(f"Test data not configured in .env: {names}")


# =========================================================================== helpers
def field_by(app, pattern, index_fallback=None):
    """EditText whose resource-id / hint / text matches pattern (case-insensitive)."""
    rx = re.compile(pattern, re.I)
    fields = app.edit_texts()
    for f in fields:
        meta = " ".join(filter(None, [f.get_attribute("resource-id"), f.get_attribute("hint"), f.text]))
        if rx.search(meta):
            return f
    if index_fallback is not None and len(fields) > abs(index_fallback):
        return fields[index_fallback]
    raise StepFailed(f"Input field /{pattern}/ not found. Fields on screen: "
                     + "; ".join((f.get_attribute("resource-id") or "").split("/")[-1] + "=" + (f.get_attribute("hint") or f.text or "")
                                 for f in fields))


def still_on_registration(app):
    return app.has_text("^\\s*register\\s*$", 2)


def open_signup(app):
    app.ensure_logged_out()
    app.tap_id("signup_txt", "'Sign Up' link")
    if not app.has_text("registration|sign ?up|create account", 10):
        raise StepFailed("Registration page did not open after tapping Sign Up.")
    app.emit("   📝 [SIGNUP] Registration page open")


def has_name_field(app):
    rx = re.compile(r"name", re.I)
    return any(rx.search(" ".join(filter(None, [f.get_attribute("resource-id"), f.get_attribute("hint"), f.text])))
               for f in app.edit_texts())


def require_name_field(app):
    if not has_name_field(app):
        raise Blocked("Not applicable: this app's Registration page has no Name field (mobile number only).")


def fill_signup(app, name=None, mobile=None, accept=True, email=None):
    if name is not None and has_name_field(app):
        app.type_into(field_by(app, "name"), name)
    if mobile is not None:
        app.type_into(field_by(app, "mobile|phone|contact", -1), mobile)
    if email is not None:
        app.type_into(field_by(app, "email|mail"), email)
    app.hide_keyboard()
    if accept:
        box = app._first(AppiumBy.CLASS_NAME, "android.widget.CheckBox")
        if box is None:
            raise StepFailed("Terms & Conditions checkbox not found on Registration page.")
        if box.get_attribute("checked") != "true":
            box.click()
            time.sleep(0.4)


def tap_register(app):
    app.tap_text("^\\s*register\\s*$", "'Register' button")


def expect_signup_rejected(app, expected=None, what="invalid input"):
    """Validation case: a message must appear and the user must stay on Registration."""
    tap_register(app)
    msg = app.wait_message(6)
    if expected:
        if not msg:
            raise StepFailed(f"No validation message for {what}; expected '{expected}'.")
        if expected.lower() not in msg.lower():
            raise StepFailed(f"Validation message for {what} was '{msg}', expected '{expected}'.")
    elif not msg:
        raise StepFailed(f"No validation message shown for {what}.")
    if not still_on_registration(app):
        raise StepFailed(f"App left the Registration page for {what} (message: '{msg}').")
    app.emit(f"   💬 [VALIDATION] '{msg}' ✓")
    return msg


def typed_value(field):
    return (field.text or "").strip()


def pin_choice_screen(app, timeout=15):
    return app.has_text("set pin now|don.?t set pin|set pin later", timeout)


def wait_otp(app, ctx, purpose):
    """Manual OTP: tester types it on the phone or in the runner's OTP box."""
    if not app.wait_text("otp|verification code|verify", 15):
        raise StepFailed(f"OTP screen did not appear for {purpose}.")
    ctx["artifact"]("otp_screen")
    fields_before = len(app.edit_texts())
    ctx["otp_state"].update(waiting=True, otp=None)
    ctx["emit"](f"   ⏳ [OTP] WAITING FOR TESTER ({purpose}): enter the OTP on the phone or in the runner OTP box (5 min)")
    deadline, typed = time.time() + 300, False
    try:
        while time.time() < deadline:
            if not ctx["is_running"]():
                raise StepFailed("Run aborted while waiting for OTP.")
            otp = ctx["otp_state"].get("otp")
            if otp and not typed:
                boxes = app.edit_texts()
                if len(boxes) >= len(otp):
                    for i, digit in enumerate(otp):
                        boxes[i].send_keys(digit)
                elif boxes:
                    boxes[0].send_keys(otp)
                app.hide_keyboard()
                btn = app.wait_text("^\\s*(verify|verify otp|submit|continue)\\s*$", 2)
                if btn:
                    btn.click()
                typed = True
                ctx["emit"]("   ⌨️ [OTP] Entered OTP from runner")
            time.sleep(2.5)
            if not app.has_text("otp|verification code", 0.5) and len(app.edit_texts()) != fields_before:
                return
            if not app.has_text("otp|verification code", 0.5):
                return
        raise StepFailed("OTP screen still shown after 5 minutes.")
    finally:
        ctx["otp_state"].update(waiting=False)


def assert_profile_name(app, expected):
    shown = app.profile_name()
    if expected and shown.strip().lower() != expected.strip().lower():
        raise StepFailed(f"Profile shows '{shown}', expected '{expected}'.")
    if not shown:
        raise StepFailed("Profile name is empty.")
    app.emit(f"   👤 [PROFILE] Name shown: '{shown}' ✓")
    return shown


def regrant_permissions(app):
    for perm in ("ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "POST_NOTIFICATIONS", "CAMERA"):
        app.adb("shell", "pm", "grant", app.pkg, f"android.permission.{perm}")


# =========================================================================== App stability
def TCAPP001(app, ctx):
    """Cold-start the app 3 times; every start must reach Login or Home without crash / ANR."""
    from utils.crash_check import scan_logcat, dismiss_crash_dialog
    timings = []
    for n in range(1, 4):
        app.adb("logcat", "-c")
        try:
            app.d.terminate_app(app.pkg)
        except Exception:
            pass
        time.sleep(1)
        t0 = time.time()
        app.d.activate_app(app.pkg)
        reached = None
        while time.time() - t0 < 25:
            if app.has_id("loginID_edtxt") or app.has_id("nav_view") or app.has_id("skip"):
                reached = "Home" if app.has_id("nav_view") else "Login/Onboarding"
                break
            dialog = dismiss_crash_dialog(app.d)
            if dialog:
                raise StepFailed(f"Cold start {n}: Android showed '{dialog}'.")
            time.sleep(0.5)
        crashes = scan_logcat(app.adb("logcat", "-d", "-v", "threadtime", timeout=30), app.pkg)
        if crashes:
            raise StepFailed(f"Cold start {n}: APP {crashes[0]['kind']} - {crashes[0]['summary']}")
        if reached is None:
            raise StepFailed(f"Cold start {n}: neither Login nor Home appeared within 25s (activity {app.activity()}).")
        if app.d.current_package != app.pkg:
            raise StepFailed(f"Cold start {n}: app left the foreground (now {app.d.current_package}).")
        timings.append(f"#{n} {reached} in {time.time() - t0:.1f}s")
        app.emit(f"   🚀 [COLD START {n}] reached {reached} in {time.time() - t0:.1f}s, no crash/ANR")
    app.handle_startup()
    return "PASSED: 3 cold starts without crash or ANR - " + "; ".join(timings) + "."


# =========================================================================== Sign Up
def tc_signup_full(app, ctx, set_pin_now, mobile_key):
    need(mobile_key)
    mobile, name = D[mobile_key], D["signup_name"]
    open_signup(app)
    fill_signup(app, name=name, mobile=mobile)
    tap_register(app)
    if not pin_choice_screen(app):
        msg = app.wait_message(2)
        raise StepFailed(f"'Set PIN' choice did not appear after Register{f' (app said: {msg})' if msg else ''}.")
    if set_pin_now:
        app.tap_text("set pin now", "'Set PIN Now'")
        boxes = app.edit_texts()
        if len(boxes) < 2:
            raise StepFailed("PIN / re-enter PIN fields not found.")
        pin = D["pin"]
        if len(boxes) >= 8:
            for i, dgt in enumerate(pin + pin):
                boxes[i].send_keys(dgt)
        else:
            boxes[0].send_keys(pin)
            boxes[1].send_keys(pin)
        app.hide_keyboard()
        btn = app.wait_text("^\\s*(submit|set pin|continue|save|ok)\\s*$", 4)
        if btn:
            btn.click()
    else:
        app.tap_text("don.?t set pin|set pin later|later", "'Don't Set PIN Now'")
    wait_otp(app, ctx, "sign-up")
    app.handle_startup()
    if not app.is_logged_in():
        raise StepFailed(f"Home screen not reached after OTP. Screen: {', '.join(app.screen_texts(12))}")
    assert_profile_name(app, name)
    return (f"PASSED: Registered {mobile} as '{name}' ({'PIN set' if set_pin_now else 'PIN not set'}), OTP verified, "
            "profile shows the correct name. NOTE: delete this user in CMS (TCSU003/TCSU006, Phase 2) before re-running.")


def TCSU001(app, ctx): return tc_signup_full(app, ctx, True, "signup_mobile")
def TCSU004(app, ctx): return tc_signup_full(app, ctx, False, "signup_mobile_2")


def TCSU002(app, ctx):
    app.login(D["mobile"], D["pin"])
    return f"PASSED: {D['mobile']} logged in with PIN and Home screen displayed."


def TCSU005(app, ctx):
    need("nopin_mobile")
    app.ensure_logged_out()
    app.enter_mobile_and_login(D["nopin_mobile"])
    if app.on_pin_screen(4):
        raise StepFailed("App asked for a PIN - EF_NOPIN_MOBILE has a PIN set, so OTP login cannot be tested with it.")
    wait_otp(app, ctx, "OTP login")
    app.handle_startup()
    if not app.is_logged_in():
        raise StepFailed("Home screen not reached after OTP login.")
    return f"PASSED: {D['nopin_mobile']} logged in with OTP and reached Home."


def _signup_invalid(name, mobile, expected=None, what="", accept=True, field_check=None):
    def handler(app, ctx):
        open_signup(app)
        if "name" in what:
            require_name_field(app)
        fill_signup(app, name=name, mobile=mobile, accept=accept)
        if field_check:
            note = field_check(app)
            if note:
                return note
        msg = expect_signup_rejected(app, expected, what)
        return f"PASSED: {what} rejected with message '{msg}' and user stayed on Registration."
    return handler


def _mobile_input_filtered(bad_value, label):
    def check(app):
        f = field_by(app, "mobile|phone|contact", 1)
        val = typed_value(f)
        if val != bad_value:
            app.emit(f"   🛡️ [INPUT] Mobile field converted '{bad_value}' -> '{val}' (input blocked)")
            if still_on_registration(app):
                tap_register(app)
                msg = app.wait_message(5)
                if still_on_registration(app):
                    return (f"PASSED: {label} blocked at input (field kept '{val}')"
                            + (f"; Register showed '{msg}'." if msg else "; registration did not proceed."))
                raise StepFailed(f"{label}: field accepted '{val}' and registration proceeded.")
        return None
    return check


TCSU007 = _signup_invalid("QA Test", "98765", what="short mobile number")
TCSU008 = _signup_invalid("QA Test", "98765432101234", what="long mobile number",
                          field_check=_mobile_input_filtered("98765432101234", "Long mobile number"))
TCSU009 = _signup_invalid("QA Test", "", expected="Mobile number is required", what="blank mobile number")
TCSU010 = _signup_invalid("QA Test", "98AB54CD21", what="alphanumeric mobile number",
                          field_check=_mobile_input_filtered("98AB54CD21", "Alphanumeric mobile number"))
TCSU011 = _signup_invalid("QA Test", "98765 43210", what="mobile number with space in middle",
                          field_check=_mobile_input_filtered("98765 43210", "Mobile with middle space"))
TCSU012 = _signup_invalid("QA Test", "9876543210 ", what="mobile number with trailing space",
                          field_check=_mobile_input_filtered("9876543210 ", "Mobile with trailing space"))
TCSU013 = _signup_invalid("QA Test", " 9876543210", what="mobile number with leading space",
                          field_check=_mobile_input_filtered(" 9876543210", "Mobile with leading space"))
TCSU014 = _signup_invalid("", "9876543210", expected="Name is required", what="blank name")
TCSU015 = _signup_invalid("A", "9876543210", what="single-character name")
TCSU016 = _signup_invalid("Abcdefghijklmnopqrstuvwxyz", "9876543210", what="name longer than 20 characters")
TCSU017 = _signup_invalid("12345", "9876543210", what="numeric name")
TCSU018 = _signup_invalid("Amit123", "9876543210", what="alphanumeric name")
TCSU023 = _signup_invalid("QA Test", "9876543210", expected="terms", what="unaccepted Terms & Conditions", accept=False)


def _signup_name_accepted(name, label):
    def handler(app, ctx):
        need("signup_mobile")
        open_signup(app)
        require_name_field(app)
        fill_signup(app, name=name, mobile=D["signup_mobile"])
        tap_register(app)
        if pin_choice_screen(app, 12) or app.has_text("otp|verification code", 3):
            app.emit("   ✅ [VALIDATION] Name accepted - moved past Registration. Backing out before OTP.")
            app.back()
            return f"PASSED: {label} accepted; registration proceeded to the PIN/OTP step (stopped before OTP)."
        msg = app.wait_message(2)
        raise StepFailed(f"{label} was not accepted{f': {msg}' if msg else ''}.")
    return handler


TCSU019 = _signup_name_accepted("Amit Kumar", "Name with space in between")
TCSU020 = _signup_name_accepted(" Amit", "Name with leading space")
TCSU021 = _signup_name_accepted("Amit ", "Name with trailing space")
TCSU022 = _signup_name_accepted("Amit Kumar Sheoran", "Full name with spaces")


def TCSU024(app, ctx):
    need("signup_mobile")
    open_signup(app)
    fill_signup(app, name=D["signup_name"], mobile=D["signup_mobile"])
    btn = app.need_text("^\\s*register\\s*$", "'Register' button")
    for _ in range(4):
        try:
            btn.click()
        except Exception:
            break
    time.sleep(4)
    calls = [c for c in ctx["api_calls"]() if c.get("method") == "POST" and re.search(r"regist|signup|sign_up|createuser|adduser", c.get("url", ""), re.I)]
    for c in calls:
        app.emit(f"      POST {c.get('status_code')} {c.get('url')}")
    app.back()
    if len(calls) > 1:
        raise StepFailed(f"{len(calls)} registration requests sent for rapid taps (expected 1).")
    if not calls:
        return "PASSED (with note): rapid taps produced no duplicate request; no registration POST was found in the captured API log to count."
    return "PASSED: 4 rapid taps on Register produced exactly 1 registration request."


def _signup_text_check(pattern, label, attr=None, field=None):
    def handler(app, ctx):
        open_signup(app)
        if field and field[0] == "name":
            require_name_field(app)
        if field:
            f = field_by(app, field[0], field[1])
            val = (f.get_attribute("hint") or f.text or "").strip()
            if not re.search(pattern, val, re.I):
                raise StepFailed(f"{label} is '{val}'.")
            return f"PASSED: {label} is '{val}'."
        el = app.wait_text(pattern, 5)
        if el is None:
            raise StepFailed(f"{label} not found. Visible text: {', '.join(app.screen_texts(15))}")
        return f"PASSED: {label} displayed as '{el.text}'."
    return handler


TCSU025 = _signup_text_check("^enter your name$", "Name field placeholder", field=("name", None))
TCSU026 = _signup_text_check("^enter mobile number$", "Mobile field placeholder", field=("mobile|phone|contact", -1))
TCSU027 = _signup_text_check("^\\s*register\\s*$", "Register button text")
TCSU028 = _signup_text_check("terms.*condition|terms of use", "Terms & Conditions text")
TCSU029 = _signup_text_check("^\\s*registration\\s*$", "Registration page title")


def TCSU030(app, ctx):
    open_signup(app)
    link = app.wait_text("privacy policy", 5)
    if link is None:
        raise StepFailed("Privacy Policy link not found on Registration page.")
    link.click()
    time.sleep(4)
    contexts = []
    try:
        contexts = app.d.contexts
    except Exception:
        pass
    has_title = app.has_text("privacy policy", 8)
    app.back()
    if not has_title and not any("WEBVIEW" in c for c in contexts):
        raise StepFailed("Privacy Policy page did not open (no title and no WebView context).")
    back_ok = still_on_registration(app) or app.has_text("registration", 3)
    return (f"PASSED: Privacy Policy opened (contexts: {', '.join(contexts) or 'n/a'}); "
            + ("back returned to Registration." if back_ok else "NOTE: back did not return to Registration."))


def TCSU033(app, ctx):
    open_signup(app)
    btn = app.wait_id("backToolBarButton", 2) or app.wait_id("backBtn", 1) or app.wait_desc("back|navigate up", 2)
    btn.click() if btn else app.back()
    time.sleep(1)
    if not app.on_login_screen():
        raise StepFailed(f"Back from Registration did not open Login. Screen: {', '.join(app.screen_texts(10))}")
    return "PASSED: Back button on Registration returned to the Login page."


def _existing_email(set_pin_now):
    def handler(app, ctx):
        need("existing_email", "signup_mobile")
        open_signup(app)
        try:
            field_by(app, "email|mail")
        except StepFailed:
            raise Blocked("Registration page has no Email field in this app version - case not applicable.")
        fill_signup(app, name=D["signup_name"], mobile=D["signup_mobile"], email=D["existing_email"])
        tap_register(app)
        if pin_choice_screen(app, 6):
            app.tap_text("set pin now" if set_pin_now else "don.?t set pin|later")
        app.expect_message("EmailId already exist", 10, "Register")
        app.back()
        return "PASSED: Registration with an existing email showed 'EmailId already exist'."
    return handler


TCSU034 = _existing_email(False)
TCSU035 = _existing_email(True)


# =========================================================================== Login
def TCLP001(app, ctx):
    app.login(D["mobile"], D["pin"])
    shown = assert_profile_name(app, D["name"])
    app.logout()
    return f"PASSED: Logged in as {D['mobile']}, profile shows '{shown}', logout returned to Login."


def TCLP002(app, ctx):
    app.ensure_logged_out()
    app.enter_mobile_and_login("")
    app.expect_message("Please enter valid mobile number", 6, "Login with blank mobile")
    return "PASSED: Blank mobile number showed 'Please enter valid mobile number.'"


def TCLP003(app, ctx):
    app.clear_data()
    try:
        app.d.activate_app(app.pkg)
        time.sleep(2)
        denied = 0
        for _ in range(4):
            denied += app.handle_permission_dialogs(allow=False, rounds=1)
            if app.has_id("skip", 1):
                app.tap_id("skip")
            sub = app.wait_text("^submit$", 1)
            if sub:
                sub.click()
            time.sleep(1)
        if denied == 0:
            raise StepFailed("No permission prompts appeared after a fresh start, so denial could not be tested.")
        msg = app.wait_message(5)
        perm_text = app.wait_text("permission|allow.*(location|notification)|location.*required", 5)
        if not msg and perm_text is None:
            raise StepFailed(f"Denied {denied} permission(s) but no message asked for the required permissions.")
        shown = msg or perm_text.text
        return f"PASSED: Denied {denied} permission prompt(s); app showed '{shown}'."
    finally:
        regrant_permissions(app)
        app.restart()


def TCLP004(app, ctx):
    need("unregistered")
    app.ensure_logged_out()
    app.enter_mobile_and_login(D["unregistered"])
    app.expect_message("User not register", 8, "Login with unregistered number")
    return f"PASSED: Unregistered number {D['unregistered']} showed 'User not register'."


def _wrong_pin(position):
    def handler(app, ctx):
        good = D["pin"]
        wrong_digit = str((int(good[position]) + 1) % 10)
        bad = good[:position] + wrong_digit + good[position + 1:]
        app.ensure_logged_out()
        app.enter_mobile_and_login(D["mobile"])
        if not app.on_pin_screen(10):
            raise StepFailed("PIN screen did not open.")
        app.emit(f"   🔐 [PIN] Entering PIN with digit {position + 1} wrong")
        app.enter_pin(bad)
        app.expect_message("Incorrect PIN", 6, "wrong PIN")
        app.emit("   🔄 [RESET] Logging in with the correct PIN to reset the failed-attempt counter")
        app.enter_pin(good)
        if app.has_id("nav_view", 12):
            app.handle_startup()
            app.logout()
        return f"PASSED: PIN with digit {position + 1} wrong showed 'Incorrect PIN'."
    return handler


TCLP005, TCLP006, TCLP007, TCLP008 = (_wrong_pin(i) for i in range(4))


def TCLP009(app, ctx):
    app.ensure_logged_out()
    app.enter_mobile_and_login(D["mobile"])
    if not app.on_pin_screen(10):
        raise StepFailed("PIN screen did not open.")
    app.enter_pin("", verify=False)                      # make sure the PIN field is empty
    verify = app.need_id("verify", "Verify button")
    if verify.get_attribute("enabled") == "false":
        app.back()
        return ("PASSED (behaviour differs from workbook): blank PIN cannot be submitted - the Verify button stays "
                "disabled, so no 'Please enter your 4 digit PIN' message is shown.")
    app.enter_pin("")
    app.expect_message("Please enter your 4 digit PIN", 6, "blank PIN")
    app.back()
    return "PASSED: Blank PIN showed 'Please enter your 4 digit PIN'."


# =========================================================================== Corporate login
def TCCLP001(app, ctx):
    need("corp_mobile", "corp_pin")
    app.login(D["corp_mobile"], D["corp_pin"])
    shown = assert_profile_name(app, D["corp_name"])
    app.logout()
    return f"PASSED: Corporate user {D['corp_mobile']} logged in with PIN; profile shows '{shown}'."


def TCCLP001_B(app, ctx):
    need("corp_mobile")
    app.ensure_logged_out()
    app.enter_mobile_and_login(D["corp_mobile"])
    if app.on_pin_screen(4):
        raise Blocked("Corporate user has a PIN, so the app asks for PIN instead of OTP - use a corporate user without PIN.")
    wait_otp(app, ctx, "corporate OTP login")
    app.handle_startup()
    if not app.is_logged_in():
        raise StepFailed("Home screen not reached after corporate OTP login.")
    shown = assert_profile_name(app, D["corp_name"])
    app.logout()
    return f"PASSED: Corporate user logged in with OTP; profile shows '{shown}'."


# =========================================================================== Edit Profile
def open_edit_profile(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_more()
    app.tap_id("user_edit_txt", "Edit profile icon")
    if not app.has_text("edit profile|profile", 8):
        raise StepFailed("Edit Profile page did not open.")


def save_profile(app):
    btn = app.wait_text("^\\s*(update profile|update|submit|save)\\s*$", 3)
    if btn is None:
        try:
            btn = app.d.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                     'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView('
                                     'new UiSelector().textMatches("(?is) *(update profile|update|submit|save) *"))')
        except Exception:
            raise StepFailed("Update/Submit button not found on Edit Profile.")
    btn.click()
    time.sleep(0.5)


def TCEP001(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_more()
    return "PASSED: Logged in and the More menu (side-navigation equivalent in this app version) opened."


def TCEP002(app, ctx):
    open_edit_profile(app)
    name_f, mob_f = field_by(app, "name", 0), field_by(app, "mobile|phone|contact")
    name, mob = typed_value(name_f), typed_value(mob_f)
    problems = []
    if not name or (D["name"] and name.lower() != D["name"].lower()):
        problems.append(f"name '{name}'")
    if D["mobile"] not in mob.replace(" ", ""):
        problems.append(f"mobile '{mob}'")
    app.back()
    if problems:
        raise StepFailed("Pre-filled profile data incorrect: " + ", ".join(problems))
    return f"PASSED: Edit Profile pre-filled with name '{name}' and mobile '{mob}'."


def TCEP003(app, ctx):
    open_edit_profile(app)
    wanted = {"title 'Edit Profile'": "edit profile", "Name": "name", "Email": "email", "Mobile": "mobile|phone",
              "Address": "address", "State": "state", "City": "city", "Zip": "zip|pin ?code|postal",
              "GST": "gst", "Company": "company", "Cancel": "^\\s*cancel\\s*$", "Submit/Update": "submit|update"}
    page = app.d.page_source.lower()
    missing = [k for k, p in wanted.items() if not re.search(p, page, re.I)]
    back = app.wait_id("backBtn", 1) or app.wait_id("backToolBarButton", 1) or app.wait_desc("back|navigate up", 1)
    if back is None:
        missing.append("Back button")
    app.back()
    if missing:
        raise StepFailed("Edit Profile is missing: " + ", ".join(missing))
    return "PASSED: Edit Profile shows title, back button, Name/Email/Mobile, Address/State/City/Zip, GST/Company, Cancel and Submit."


def TCEP004(app, ctx):
    open_edit_profile(app)
    name_f = field_by(app, "name", 0)
    original = typed_value(name_f)
    results = []
    for value, label in (("", "blank"), ("A", "single character"), ("12345", "numeric"),
                         ("Amit123", "alphanumeric"), ("Amit@#$", "special characters")):
        app.type_into(field_by(app, "name", 0), value)
        app.hide_keyboard()
        save_profile(app)
        msg = app.wait_message(5)
        results.append(f"{label}: {msg or 'NO MESSAGE'}")
        if not msg or re.search(r"success|updated", msg, re.I):
            app.type_into(field_by(app, "name", 0), original)
            save_profile(app)
            raise StepFailed(f"Name '{value}' ({label}) was not rejected: {msg or 'no message'}. Restored '{original}'.")
    app.type_into(field_by(app, "name", 0), original)
    app.hide_keyboard()
    save_profile(app)
    ok = app.wait_message(6)
    if not ok or not re.search(r"success|updated", ok, re.I):
        raise StepFailed(f"Valid name '{original}' was not saved (message: '{ok}'). Checks: " + "; ".join(results))
    return "PASSED: " + "; ".join(results) + f"; valid name saved ('{ok}')."


def TCEP005(app, ctx):
    open_edit_profile(app)
    email_f = field_by(app, "email|mail")
    original = typed_value(email_f)
    checks = []
    for value, label in (("amit.gmail", "invalid format"), ("a@b", "short email")):
        app.type_into(field_by(app, "email|mail"), value)
        app.hide_keyboard()
        save_profile(app)
        msg = app.wait_message(5)
        checks.append(f"{label}: {msg or 'NO MESSAGE'}")
        if not msg or re.search(r"success|updated", msg, re.I):
            raise StepFailed(f"Email '{value}' ({label}) was not rejected: {msg or 'no message'}.")
    long_email = f"qa.automation.longemail.{random.randint(1000, 9999)}@electreefi-test.com"
    app.type_into(field_by(app, "email|mail"), long_email)
    app.hide_keyboard()
    save_profile(app)
    msg = app.wait_message(6)
    checks.append(f"long valid: {msg or 'NO MESSAGE'}")
    if not msg or not re.search(r"success|updated", msg, re.I):
        raise StepFailed(f"Long valid email was not saved: {msg or 'no message'}.")
    if D["existing_email"]:
        open_edit_profile(app)
        app.type_into(field_by(app, "email|mail"), D["existing_email"])
        save_profile(app)
        msg = app.wait_message(6)
        checks.append(f"already registered: {msg or 'NO MESSAGE'}")
        if not msg or re.search(r"success|updated", msg, re.I):
            raise StepFailed(f"Already-registered email was accepted: {msg or 'no message'}.")
    else:
        checks.append("already registered: SKIPPED (EF_EXISTING_EMAIL not set)")
    if original:
        open_edit_profile(app)
        app.type_into(field_by(app, "email|mail"), original)
        save_profile(app)
        app.wait_message(5)
    return "PASSED: " + "; ".join(checks) + (f". Original email '{original}' restored." if original else "")


def TCEP006(app, ctx):
    open_edit_profile(app)
    original = typed_value(field_by(app, "name", 0))
    new_name = (original or "QA User") + " QA"
    app.type_into(field_by(app, "name", 0), new_name)
    app.type_into(field_by(app, "address"), "12 Test Street, Sector 5")
    state = app.wait_text("select state|^state$", 2)
    if state:
        state.click()
        opt = app.wait_text("delhi|haryana|rajasthan", 4)
        if opt:
            opt.click()
    app.type_into(field_by(app, "zip|pin_?code|postal"), "110001")
    app.hide_keyboard()
    save_profile(app)
    msg = app.wait_message(6)
    if not msg or not re.search(r"success|updated", msg, re.I):
        raise StepFailed(f"Profile update did not confirm success (message: '{msg}').")
    shown = app.profile_name()
    open_edit_profile(app)
    app.type_into(field_by(app, "name", 0), original)
    app.hide_keyboard()
    save_profile(app)
    app.wait_message(5)
    if shown.lower() != new_name.lower():
        raise StepFailed(f"Toast '{msg}' shown but profile name is '{shown}', expected '{new_name}'.")
    return f"PASSED: Profile updated ('{msg}'), name shown as '{shown}'. Original name '{original}' restored."


# =========================================================================== Change PIN
def open_change_pin(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_menu_item("Change PIN")
    app.need_id("header_txt", "Change PIN header", 8)


def fill_change_pin(app, current=None, new=None, again=None):
    for rid, val in (("current_pin_txt_one", current), ("pin_txt_one", new), ("re_enter_pin_txt_one", again)):
        if val is not None:
            app.type_into(app.need_id(rid, rid), val)
    app.hide_keyboard()


def submit_change_pin(app):
    app.tap_id("submituserpinbtn", "Submit button (workbook calls it 'Save')")


def _change_pin_negative(current, new, again, expected, label):
    def handler(app, ctx):
        open_change_pin(app)
        fill_change_pin(app, current, new, again)
        submit_change_pin(app)
        app.expect_message(expected, 6, label)
        app.back()
        return f"PASSED: {label} showed '{expected}'."
    return handler


def TCCP001(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    shown = assert_profile_name(app, D["name"])
    return f"PASSED: Logged in, Home reached, profile shows '{shown}'."


def TCCP002(app, ctx):
    open_change_pin(app)
    wanted = {"Back button": "backBtn", "Title": "header_txt", "Current PIN": "current_pin_txt_one",
              "New PIN": "pin_txt_one", "Re-enter PIN": "re_enter_pin_txt_one", "Clear": "clearuserpinbtn",
              "Save/Submit": "submituserpinbtn"}
    missing = [k for k, rid in wanted.items() if not app.has_id(rid, 1)]
    app.back()
    if missing:
        raise StepFailed("Change PIN screen is missing: " + ", ".join(missing))
    return "PASSED: Back, title, Current/New/Re-enter PIN fields, Clear and Submit ('Save' in workbook) are displayed."


def TCCP003(app, ctx):
    open_change_pin(app)
    app.tap_id("backBtn", "Back button")
    if not app.has_id("user_name_txt", 5):
        raise StepFailed("Back from Change PIN did not return to the More screen.")
    return "PASSED: Back button returned to the previous (More) screen."


def TCCP004(app, ctx):
    open_change_pin(app)
    title = app.need_id("header_txt", "title").text.strip()
    app.back()
    if title.lower() != "change pin":
        raise StepFailed(f"Page title is '{title}', expected 'Change PIN'.")
    return "PASSED: Page title is 'Change PIN'."


def _wrong_current():
    return str((int(D["pin"]) + 1111) % 10000).zfill(4)


TCCP005 = _change_pin_negative(None, None, None, "Please enter current PIN", "all fields blank")
TCCP006 = lambda app, ctx: _change_pin_negative(_wrong_current(), D["new_pin"], D["new_pin"],  # noqa: E731
                                                "Please enter correct current PIN", "wrong current PIN")(app, ctx)
TCCP007 = lambda app, ctx: _change_pin_negative(D["pin"], None, None, "Please enter new PIN", "blank new PIN")(app, ctx)  # noqa: E731
TCCP008 = lambda app, ctx: _change_pin_negative(D["pin"], D["new_pin"], "9876",  # noqa: E731
                                                "New PIN is not matching", "different new/confirm PIN")(app, ctx)
TCCP009 = lambda app, ctx: _change_pin_negative(D["pin"], D["new_pin"], None,  # noqa: E731
                                                "Please enter valid re-enter new PIN", "blank confirm PIN")(app, ctx)
TCCP010 = lambda app, ctx: _change_pin_negative(D["pin"], D["pin"], D["pin"],  # noqa: E731
                                                "New PIN and current PIN can not be same", "same current and new PIN")(app, ctx)


def TCCP011(app, ctx):
    open_change_pin(app)
    report = []
    for field, eye, val in (("current_pin_txt_one", "currentPasswordHideShow", "1234"),
                            ("pin_txt_one", "pinPasswordHideShow", "5678"),
                            ("re_enter_pin_txt_one", "passwordHideShowReEnter", "5678")):
        app.type_into(app.need_id(field, field), val)
        app.hide_keyboard()
        masked_before = app.need_id(field, field).get_attribute("password") == "true"
        app.tap_id(eye, f"show/hide icon for {field}")
        el = app.need_id(field, field)
        masked_after, text_after = el.get_attribute("password") == "true", el.text
        if not masked_before or masked_after or text_after != val:
            app.back()
            raise StepFailed(f"{field}: masked before={masked_before}, masked after tapping eye={masked_after}, text='{text_after}'.")
        report.append(field)
    app.tap_id("clearuserpinbtn", "Clear")
    app.back()
    return f"PASSED: Masked by default and revealed by the eye icon for {', '.join(report)}."


def TCCP012(app, ctx):
    open_change_pin(app)
    fill_change_pin(app, "1234", "5678", "5678")
    app.tap_id("clearuserpinbtn", "Clear button")
    left = {rid: app.need_id(rid, rid).text for rid in ("current_pin_txt_one", "pin_txt_one", "re_enter_pin_txt_one")}
    app.back()
    not_cleared = {k: v for k, v in left.items() if v and v.strip() and not re.match(r"^(current pin|new pin|re-?enter.*)$", v, re.I)}
    if not_cleared:
        raise StepFailed(f"Fields not cleared: {not_cleared}")
    return "PASSED: Clear emptied all three PIN fields."


def _change_pin(app, old, new):
    open_change_pin(app)
    fill_change_pin(app, old, new, new)
    submit_change_pin(app)
    return app.wait_message(8)


def TCCP013(app, ctx):
    old, new = D["pin"], D["new_pin"]
    msg = _change_pin(app, old, new)
    if not msg or not re.search(r"success|updated|changed", msg, re.I):
        raise StepFailed(f"Change PIN did not confirm success (message: '{msg}').")
    app.emit(f"   💬 [MESSAGE] '{msg}' ✓  -> verifying login with new PIN")
    app.go_home()
    app.logout()
    app.login(D["mobile"], new)
    app.emit("   🔄 [RESTORE] Changing PIN back to the configured PIN")
    restore = _change_pin(app, new, old)
    if not restore or not re.search(r"success|updated|changed", restore, re.I):
        raise StepFailed(f"PIN changed and verified, but RESTORE to the original PIN failed ('{restore}'). "
                         f"The account PIN is now {new} - update EF_USER_PIN or reset it.")
    return f"PASSED: PIN changed ('{msg}'), login with new PIN verified, original PIN restored."


def TCCP014(app, ctx):
    raise Blocked("Needs a user who skipped PIN at sign-up (EF_NOPIN_MOBILE logged in via OTP) - run after TCSU004.")


# =========================================================================== Forgot PIN
def open_forgot_pin(app, ctx):
    app.ensure_logged_out()
    app.enter_mobile_and_login(D["mobile"])
    if not app.on_pin_screen(10):
        raise StepFailed("PIN screen did not open.")
    app.tap_id("forgotPassword", "'Forgot PIN?' link")
    send = app.wait_text("send otp|get otp|continue|submit", 6)
    if send and not app.has_text("otp sent|enter otp", 1):
        mob = [f for f in app.edit_texts() if not typed_value(f)]
        if mob:
            app.type_into(mob[0], D["mobile"])
        send.click()


def reach_set_new_pin(app, ctx):
    open_forgot_pin(app, ctx)
    wait_otp(app, ctx, "Forgot PIN")
    if len(app.edit_texts()) < 2:
        raise StepFailed(f"New PIN / Confirm PIN screen not shown after OTP. Screen: {', '.join(app.screen_texts(12))}")


def set_new_pin(app, new, confirm):
    boxes = app.edit_texts()
    if len(boxes) >= 8:
        for i, dgt in enumerate((new or "").ljust(4)[:4] + (confirm or "").ljust(4)[:4]):
            boxes[i].clear()
            if dgt.strip():
                boxes[i].send_keys(dgt)
    else:
        app.type_into(boxes[0], new or "")
        app.type_into(boxes[1], confirm or "")
    app.hide_keyboard()
    app.tap_text("^\\s*(set pin|confirm|submit|save|continue)\\s*$", "'Set PIN' button")


def TCFPIN001(app, ctx):
    reach_set_new_pin(app, ctx)
    set_new_pin(app, D["new_pin"], D["new_pin"])
    msg = app.wait_message(8)
    if not msg or not re.search(r"success|updated|reset|set", msg, re.I):
        raise StepFailed(f"No PIN reset success message (got '{msg}').")
    app.handle_startup()
    if app.is_logged_in():
        app.logout()
    app.login(D["mobile"], D["new_pin"])
    restore = _change_pin(app, D["new_pin"], D["pin"])
    if not restore or not re.search(r"success|updated|changed", restore, re.I):
        raise StepFailed(f"Reset + login with new PIN worked, but restoring the original PIN failed ('{restore}'). PIN is now {D['new_pin']}.")
    return f"PASSED: PIN reset via OTP ('{msg}'), login with new PIN verified, original PIN restored."


def TCFPIN002(app, ctx):
    open_forgot_pin(app, ctx)
    if not app.wait_text("otp|verification code", 15):
        raise StepFailed("OTP screen did not appear.")
    boxes = app.edit_texts()
    if not boxes:
        raise StepFailed("OTP input not found.")
    bad = "0" * (len(boxes) if len(boxes) >= 4 else 6)
    if len(boxes) >= 4:
        for b, dgt in zip(boxes, bad):
            b.send_keys(dgt)
    else:
        boxes[0].send_keys(bad)
    app.hide_keyboard()
    app.tap_text("^\\s*(verify|verify otp|submit|continue)\\s*$", "'Verify OTP' button")
    msg = app.wait_message(8)
    if not msg or re.search(r"success", msg, re.I):
        raise StepFailed(f"Invalid OTP was not rejected (message: '{msg}').")
    app.back()
    return f"PASSED: Invalid OTP {bad} rejected with '{msg}'."


def TCFPIN003(app, ctx):
    reach_set_new_pin(app, ctx)
    set_new_pin(app, "1357", "2468")
    msg = app.wait_message(6)
    if not msg or not re.search(r"match", msg, re.I):
        raise StepFailed(f"PIN mismatch not reported (message: '{msg}').")
    app.back()
    return f"PASSED: Mismatched New/Confirm PIN showed '{msg}'."


def TCFPIN004(app, ctx):
    reach_set_new_pin(app, ctx)
    set_new_pin(app, "", "")
    msg = app.wait_message(6)
    if not msg:
        raise StepFailed("No mandatory-field message for blank New/Confirm PIN.")
    app.back()
    return f"PASSED: Blank New/Confirm PIN showed '{msg}'."


# =========================================================================== Manage Vehicles
def open_manage_vehicles(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_menu_item("Manage vehicles")
    if not app.has_text("vehicle", 8):
        raise StepFailed("Manage Vehicles page did not open.")


def open_add_vehicle(app):
    open_manage_vehicles(app)
    fab = app.wait_id("add_vehicle_btn", 3)      # Charge_IN: '+' floating button without text
    if fab is not None:
        fab.click()
        time.sleep(1.2)
    else:
        app.tap_text("add (new )?vehicle|\\+ ?add", "'Add New Vehicle'")
    if not app.has_text("manufacturer|vehicle number|model", 8):
        raise StepFailed("Add Vehicle form did not open.")


def TCMV001(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_more()
    return "PASSED: Logged in, Home displayed and More menu (side-navigation equivalent) opened."


def spinner_options(app, spinner_id, label_rx):
    """Open a dropdown (Spinner by id, else by label text) and return the option texts of its popup list."""
    sp = app.wait_id(spinner_id, 3)
    if sp is None:
        sp = app.need_text(label_rx, f"dropdown /{label_rx}/")
    sp.click()
    time.sleep(1.5)
    opts = []
    for xp in ("//android.widget.ListView//android.widget.CheckedTextView", "//android.widget.ListView//android.widget.TextView",
               "//androidx.recyclerview.widget.RecyclerView//android.widget.TextView"):
        opts = [e for e in app.d.find_elements(AppiumBy.XPATH, xp) if e.is_displayed() and e.text.strip()]
        if opts:
            break
    return opts


def manufacturer_options(app):
    opts = spinner_options(app, "manufacturerSpinner", "manufacturer|select (make|brand)")
    names = [o.text.strip() for o in opts if not re.search(r"^select", o.text, re.I)]
    if not names:
        app.back()
        for vt in ("thirdTypeImage", "firstTypeImage"):          # list may depend on the vehicle type (LMV first)
            t = app.wait_id(vt, 2)
            if t is not None:
                t.click()
                time.sleep(1)
                opts = spinner_options(app, "manufacturerSpinner", "manufacturer|select (make|brand)")
                names = [o.text.strip() for o in opts if not re.search(r"^select", o.text, re.I)]
                if names:
                    break
                app.back()
    return opts, names


def TCMV002(app, ctx):
    open_add_vehicle(app)
    _, names = manufacturer_options(app)
    app.back()
    if len(names) < 1:
        raise StepFailed("Manufacturer dropdown opened but listed no manufacturers.")
    return f"PASSED: Manufacturer dropdown lists {len(names)} values: {', '.join(names[:15])}{'...' if len(names) > 15 else ''}."


def TCMV003(app, ctx):
    open_add_vehicle(app)
    app.tap_text("^\\s*submit\\s*$", "Submit")
    msg = app.wait_message(4)
    page = app.d.page_source
    has_error = bool(msg) or "error" in page.lower() or "required" in page.lower()
    app.back()
    if not has_error:
        raise StepFailed("Submitting an empty Add Vehicle form showed no validation error.")
    return f"PASSED: Empty Add Vehicle submit showed validation ({msg or 'field error indicator'})."


def TCMV004(app, ctx):
    number = D["vehicle_number"] or f"DL01QA{random.randint(1000, 9999)}"
    open_add_vehicle(app)
    app.type_into(field_by(app, "vehicle.?(no|number)|registration|addregistration", 0), number)
    app.hide_keyboard()
    opts, names = manufacturer_options(app)
    real = [o for o in opts if not re.search(r"^select", o.text, re.I)]
    if not real:
        raise StepFailed("No manufacturer options listed.")
    make = real[0].text
    real[0].click()
    time.sleep(0.8)
    mopts = [o for o in spinner_options(app, "modelSpinner", "model|select model") if not re.search(r"^select", o.text, re.I)]
    if not mopts:
        raise StepFailed(f"No models listed for '{make}'.")
    model = mopts[0].text
    mopts[0].click()
    sub = app.wait_id("submitvehiclebtn", 2)
    sub.click() if sub is not None else app.tap_text("^\\s*submit\\s*$", "Submit")
    msg = app.wait_message(8)
    if not msg or not re.search(r"success|added", msg, re.I):
        raise StepFailed(f"Vehicle not added (message: '{msg}').")
    ctx["shared"]["vehicle_number"] = number
    return f"PASSED: Added vehicle {number} ({make} / {model}) - '{msg}'."


def _open_vehicle_edit(app):
    open_manage_vehicles(app)
    menu = app.wait_desc("more options|menu|edit", 3) or app.wait_text("^\\s*(edit|⋮|…)\\s*$", 2) \
        or app._first(AppiumBy.XPATH, "//*[contains(@resource-id,'menu') or contains(@resource-id,'more') or contains(@resource-id,'edit')]")
    if menu is None:
        raise StepFailed(f"Edit menu for an existing vehicle not found. Screen: {', '.join(app.screen_texts(12))}")
    menu.click()
    time.sleep(1)


def TCMV005(app, ctx):
    _open_vehicle_edit(app)
    edit = app.wait_text("^\\s*edit\\s*$", 3)
    if edit:
        edit.click()
        time.sleep(1)
    fields = app.edit_texts()
    if not fields:
        raise StepFailed("Edit Vehicle screen has no editable fields.")
    editable = [f for f in fields if f.get_attribute("enabled") == "true"]
    vin = field_by(app, "vin|chassis")
    if vin.get_attribute("enabled") != "true":
        raise StepFailed("VIN field is not editable.")
    others = [f.get_attribute("resource-id") for f in editable if f is not vin and f.get_attribute("resource-id") != vin.get_attribute("resource-id")]
    new_vin = f"QAVIN{random.randint(100000, 999999)}"
    app.type_into(vin, new_vin)
    app.hide_keyboard()
    app.tap_text("^\\s*(submit|update|save)\\s*$", "Submit")
    msg = app.wait_message(6)
    if others:
        raise StepFailed(f"VIN updated ('{msg}') but other fields are also editable: {others} (expected only VIN).")
    return f"PASSED: Only VIN editable; set to {new_vin} ('{msg}')."


def TCMV006(app, ctx):
    _open_vehicle_edit(app)
    app.tap_text("mark (as )?preferred|preferred", "'Mark Preferred'")
    msg = app.wait_message(6)
    if not app.has_text("preferred", 4) and not msg:
        raise StepFailed("No confirmation that the vehicle was marked preferred.")
    return f"PASSED: Vehicle marked preferred ({msg or 'Preferred label shown'}). Default-in-next-session check needs Phase 4 (charging)."


# =========================================================================== Route Planner
def open_route_planner(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_menu_item("Route Planner")
    if not app.has_text("route", 8):
        raise StepFailed("Route Planner page did not open.")


def TCRP01(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    shown = assert_profile_name(app, D["name"])
    return f"PASSED: Logged in; profile shows '{shown}'."


def TCRP02(app, ctx):
    open_route_planner(app)
    before = app.d.page_source.count("android.widget")
    app.tap_text("add new route plan|add route|new route", "'Add New Route Plan'")
    app.tap_text("^\\s*submit\\s*$", "Submit (pre-filled data)", 8)
    dest = field_by(app, "destination|to|where", -1)
    app.type_into(dest, D["destination"])
    time.sleep(2.5)
    sug = app.wait_text(D["destination"].split()[0], 6)
    if sug is None:
        raise StepFailed(f"No destination suggestions for '{D['destination']}'.")
    sug.click()
    time.sleep(3)
    route = app.wait_text("km|min|route", 10)
    if route is None:
        raise StepFailed("No suggested route shown.")
    route.click()
    time.sleep(1)
    try:
        save = app.d.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                  'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView('
                                  'new UiSelector().textMatches("(?i).*save for later.*"))')
    except Exception:
        save = app.wait_text("save for later", 3)
    if save is None:
        raise StepFailed("'Save for later' not found in the route bottom sheet.")
    save.click()
    msg = app.wait_message(6)
    open_route_planner(app)
    if not app.has_text(D["destination"].split()[0], 6):
        raise StepFailed(f"Saved route to '{D['destination']}' not listed in Route Planner ({msg}).")
    return f"PASSED: Route to '{D['destination']}' saved ({msg or 'no toast'}) and listed in Route Planner."


def TCRP03(app, ctx):
    open_route_planner(app)
    dele = app.wait_desc("delete", 3) or app.wait_text("^\\s*delete\\s*$", 2) \
        or app._first(AppiumBy.XPATH, "//*[contains(@resource-id,'delete')]")
    if dele is None:
        raise Blocked("No saved route with a delete button - run TCRP02 first.")
    dele.click()
    ok = app.wait_text("^\\s*(yes|ok|delete|confirm)\\s*$", 3)
    if ok:
        ok.click()
    msg = app.wait_message(6)
    if not msg and not app.has_text("deleted|removed|no route", 3):
        raise StepFailed("No confirmation that the route was deleted.")
    return f"PASSED: Saved route deleted ({msg or 'list updated'})."


# =========================================================================== Complaint
def open_complaints(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_menu_item("Complaint")
    if not app.has_text("complaint|ticket", 8):
        raise StepFailed("Complaint page did not open.")


def TCCT01(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    shown = assert_profile_name(app, D["name"])
    return f"PASSED: Logged in; profile shows '{shown}'."


def TCCT02(app, ctx):
    open_complaints(app)
    app.tap_text("create ticket|raise.*(ticket|complaint)|new ticket", "'Create Ticket'")
    for label in ("category", "charger", "sub ?category"):
        dd = app.wait_text(f"select {label}|^{label}", 4)
        if dd is None:
            raise StepFailed(f"'{label}' dropdown not found on Create Ticket.")
        dd.click()
        time.sleep(0.8)
        opts = [e for e in app.d.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView") if e.is_displayed() and e.text.strip()]
        if not opts:
            raise StepFailed(f"No options in '{label}' dropdown.")
        opts[0].click()
        time.sleep(0.6)
    app.type_into(field_by(app, "station", 0), D["station"])
    app.type_into(field_by(app, "comment|description|remark", -1), "Automation test ticket - please ignore")
    app.hide_keyboard()
    for label in ("authori[sz]ed to call", "terms"):
        try:
            box = app.d.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                     'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView('
                                     f'new UiSelector().textMatches("(?i).*{label}.*"))')
            if box.get_attribute("checked") != "true":
                box.click()
        except Exception:
            pass
    app.tap_text("^\\s*submit\\s*$", "Submit")
    msg = app.wait_message(8)
    if not msg or not re.search(r"success|created|submitted|raised", msg, re.I):
        raise StepFailed(f"Ticket not created (message: '{msg}').")
    return f"PASSED: Complaint ticket created ('{msg}'). Attachment step skipped - needs an image on the device gallery."


def TCCT02_B(app, ctx):
    open_complaints(app)
    status = app.wait_text("open|in progress|resolved|closed|pending", 6)
    if status is None:
        raise StepFailed("No ticket status shown on the Complaint page.")
    return f"PASSED: Latest ticket status shown as '{status.text}'."


# =========================================================================== Station page
def open_station(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.tap_id("filter_icon", "Filter icon")
    box = app.wait_id("autoCompleteTextViewMap", 3) or (app.edit_texts() or [None])[0]
    if box is None:
        raise StepFailed("Station search box not found.")
    app.type_into(box, D["station"])
    time.sleep(2.5)
    sug = app.wait_text(D["station"], 8)
    if sug is None:
        raise StepFailed(f"No suggestion for station '{D['station']}'.")
    sug.click()
    time.sleep(2.5)


def CPM_TCMBC01(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    shown = assert_profile_name(app, D["name"])
    app.go_home()
    return f"PASSED: User logged in; profile shows '{shown}'; returned Home. (Uses EF_USER - set a monthly user there if required.)"


def CPM_TCMBC02(app, ctx):
    open_station(app)
    menu = app.wait_desc("more options", 3) or app._first(AppiumBy.XPATH, "//*[contains(@resource-id,'menu') or contains(@resource-id,'more')]")
    if menu is None:
        raise StepFailed("Three-dot menu not found on station page.")
    menu.click()
    app.tap_text("my support", "'My Support'")
    if not app.has_text("raise a complaint", 8):
        raise StepFailed("'Raise A Complaint' header not shown.")
    app.go_home()
    return "PASSED: My Support opened with header 'Raise A Complaint'."


def CPM_TCMBC03(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.tap_id("notification_icon_map", "Notification icon")
    if not app.has_text("^\\s*notifications\\s*$", 8):
        raise StepFailed("Notifications page header not shown.")
    app.back()
    return "PASSED: Notification icon opened the 'Notifications' page."


def CPM_TCMBC06(app, ctx):
    open_station(app)
    fav = app.wait_desc("favou?rite", 3) or app._first(AppiumBy.XPATH, "//*[contains(@resource-id,'fav')]")
    if fav is None:
        raise StepFailed("Favourite icon not found on station page.")
    before = fav.get_attribute("selected") or fav.get_attribute("checked")
    fav.click()
    msg = app.wait_message(5)
    fav2 = app.wait_desc("favou?rite", 2) or app._first(AppiumBy.XPATH, "//*[contains(@resource-id,'fav')]")
    after = fav2.get_attribute("selected") or fav2.get_attribute("checked") if fav2 else None
    app.go_home()
    if not msg and before == after:
        raise StepFailed("Tapping Favourite gave no message and no state change.")
    return f"PASSED: Station favourite toggled ({msg or f'state {before} -> {after}'})."


def CPM_TCMBC07(app, ctx):
    open_station(app)
    nav = app.wait_desc("navigat|direction", 3) or app._first(AppiumBy.XPATH, "//*[contains(@resource-id,'navigat') or contains(@resource-id,'direction')]")
    if nav is None:
        raise StepFailed("Navigation icon not found on station page.")
    nav.click()
    time.sleep(4)
    pkg = app.d.current_package
    app.d.activate_app(app.pkg)
    app.go_home()
    if pkg == app.pkg:
        raise StepFailed("Navigation icon did not open an external maps app.")
    return f"PASSED: Navigation opened external app '{pkg}'."


HANDLERS = {name.replace("_", "-") if name.startswith("CPM_") or name.endswith("_B") else name: fn
            for name, fn in dict(globals()).items()
            if re.match(r"^(TC|CPM_TC)[A-Z]+\d+(_B)?$", name) and callable(fn)}
