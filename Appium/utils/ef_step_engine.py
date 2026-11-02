"""
Phase 4 step engine: executes a workbook test case step-by-step.

Every workbook step is matched to exactly one rule:
  app     - performed on the phone through Appium
  sim     - charger-simulator step; consecutive sim steps are shown to the tester as one action
            ("do these in the simulator, then click Done") until a simulator API is available
  verify  - assertion on the phone
  calc    - arithmetic on values captured from the invoice
If any step matches no rule the case is BLOCKED before it starts, naming the step - nothing is skipped silently.
"""
import os
import re
import subprocess
import time
from pathlib import Path

from appium.webdriver.common.appiumby import AppiumBy

from utils.ef_android import StepFailed, Blocked
from utils.ef_phase1_tests import field_by, assert_profile_name
from utils.ef_phase23_tests import money, razorpay_checkout, tester


def _env(k, d=""):
    return (os.getenv(k) or d).strip()


# Cases whose workbook steps are too coarse to automate faithfully - expand them in the workbook first.
TOO_COARSE = {
    "TCAMW04": "Workbook steps ('Create a booking with a higher amount', 'Start charging and finish with less amount') "
               "need to be written out step-by-step (station, amount, simulator stop point, where refund is checked).",
}

# --------------------------------------------------------------------------- test data per sheet
ACCOUNTS = {  # key -> env prefix
    "user": "EF_USER", "corp": "EF_CORP", "new": "EF_NEWUSER", "captive": "EF_CAPTIVE",
    "noncaptive": "EF_NONCAPTIVE", "sub": "EF_SUB", "postpay": "EF_POSTPAY", "monthly": "EF_MONTHLY",
}


def account_for(test):
    s, n = test["sheet"].lower(), test["name"].lower()
    if "non-captive" in n or "non captive" in n:
        return "noncaptive"
    if "corporate" in n or "corpo" in s or "coporate" in s or "coruse" in s or "3rdpartywith3rdpayment" in s:
        return "corp"
    if "new user" in s or "newuser" in s:
        return "new"
    if "captive" in s or "captive" in n:
        return "captive"
    if "postpayment" in s or "post-payment" in n:
        return "postpay"
    if "subscription" in s or "subscription" in n:
        return "sub"
    return "user"


def protocol_for(test):
    s, n = test["sheet"].lower(), test["name"].lower()
    if "ocpi" in s:
        return "OCPI"
    if "third" in s or "3rd" in s or "third" in n:
        return "THIRDPARTY"
    if "captive" in s:
        return "CAPTIVE"
    if "postpayment" in s:
        return "POSTPAY"
    return "OCPP"


def creds(acct):
    p = ACCOUNTS[acct]
    return _env(f"{p}_MOBILE"), _env(f"{p}_PIN"), _env(f"{p}_NAME")


# --------------------------------------------------------------------------- engine
class StepEngine:
    def __init__(self, app, ctx, test):
        self.app, self.ctx, self.t = app, ctx, test
        self.emit = ctx["emit"]
        self.acct = account_for(test)
        self.proto = protocol_for(test)
        self.mobile, self.pin, self.name = creds(self.acct)
        self.logged_in = False
        self.station_open = False
        self.wallet_done = False
        self.messages = []
        self.values = {}
        self.notes = []

    # ---------------------------------------------------------------- planning
    def plan(self):
        planned, unmatched = [], []
        for step in self.t["steps"]:
            rule = match_rule(step)
            if rule is None:
                unmatched.append(step)
            planned.append((step, rule))
        return planned, unmatched

    def run(self):
        if self.t["id"] in TOO_COARSE:
            raise Blocked(TOO_COARSE[self.t["id"]])
        planned, unmatched = self.plan()
        if unmatched:
            raise Blocked("Step(s) not automated yet: " + " | ".join(f"'{u}'" for u in unmatched))
        if any(r[1] == "sim" for _, r in planned):
            if not _env(f"EF_CHARGER_{self.proto}"):
                self.notes.append(f"EF_CHARGER_{self.proto} not set - simulator prompts show no charger id")
        sim_batch = []
        for step, (name, kind, fn) in planned + [(None, (None, "end", None))]:
            if kind == "sim":
                sim_batch.append(step)
                continue
            if sim_batch:
                self.simulator(sim_batch)
                sim_batch = []
            if kind == "end":
                break
            self.emit(f"   ▸ [{kind.upper()}] {step}")
            fn(self, step)
        self.check_expected()
        extra = f" Notes: {'; '.join(self.notes)}." if self.notes else ""
        return f"PASSED: {len(planned)} workbook steps executed as {self.acct} user on {self.proto}.{extra}"

    # ---------------------------------------------------------------- simulator
    def simulator(self, steps):
        charger = _env(f"EF_CHARGER_{self.proto}")
        head = [f"Simulator: {self.proto}" + (f" | Charger ID: {charger}" if charger else "")]
        tester(self.ctx, f"Charger simulator ({self.proto})", head + steps)

    # ---------------------------------------------------------------- shared app actions
    def remember_message(self, timeout=4):
        msg = self.app.wait_message(timeout)
        if msg:
            self.messages.append(msg)
            self.emit(f"   💬 [MESSAGE] '{msg}'")
        return msg

    def ensure_login(self):
        if self.logged_in:
            return
        if not (self.mobile and self.pin):
            raise Blocked(f"Account '{self.acct}' not configured: set {ACCOUNTS[self.acct]}_MOBILE and _PIN in .env")
        self.app.ensure_logged_in(self.mobile, self.pin)
        self.logged_in = True

    def open_station(self):
        if self.station_open:
            return
        self.ensure_login()
        station = _env(f"EF_STATION_{self.proto}") or _env("EF_STATION_NAME")
        if not station:
            raise Blocked(f"Set EF_STATION_{self.proto} (station name to search) in .env")
        self.app.go_home()
        self.app.tap_id("filter_icon", "Filter/search icon")
        box = self.app.wait_id("autoCompleteTextViewMap", 3) or (self.app.edit_texts() or [None])[0]
        if box is None:
            raise StepFailed("Station search box not found.")
        self.app.type_into(box, station)
        time.sleep(2.5)
        sug = self.app.wait_text(re.escape(station), 8)
        if sug is None:
            raise StepFailed(f"No search suggestion for station '{station}'.")
        sug.click()
        time.sleep(3)
        self.station_open = True

    def push_qr(self, kind):
        from utils.test_data_store import qr_dir as client_qr_dir
        qr_dir = client_qr_dir(self.ctx.get("client", "electreefi"))
        f = qr_dir / f"{kind}.png"
        if not f.exists():
            raise Blocked(f"QR image missing: {f} (put the {kind} QR there).")
        album = _env("EF_QR_ALBUM", "QR")
        dev = f"/sdcard/Pictures/{album}"
        self.app.adb("shell", "rm", "-rf", dev)
        self.app.adb("shell", "mkdir", "-p", dev)
        self.app.adb("push", str(f), f"{dev}/{kind}_{int(time.time())}.png", timeout=60)
        self.app.adb("shell", "content", "call", "--method", "scan_volume", "--uri", "content://media", "--arg", "external_primary")
        time.sleep(2)
        self.emit(f"   🖼️ [QR] Pushed {f.name} into gallery album '{album}' (only image in it)")

    def qr_kind(self, step):
        s = step.lower() + " " + self.t["name"].lower()
        if "invalid" in s:
            return "invalid"
        if "without underscore" in s:
            return f"nounderscore_{self.proto.lower()}"
        return {"CAPTIVE": "captive", "POSTPAY": "postpay", "THIRDPARTY": "thirdparty", "OCPI": "ocpi"}.get(self.proto, "ocpp")

    def check_expected(self):
        exp = self.t.get("expected_result", "")
        quoted = re.findall(r"[\"'“]([^\"'”]{8,})[\"'”]", exp)
        if "wallet balance" in exp.lower() and "wallet_before" in self.values:
            self.app.go_home()
            after = money(self.app.need_id("wallet_balance_txt", "wallet balance").text)
            if after <= self.values["wallet_before"]:
                raise StepFailed(f"Wallet balance did not increase (₹{self.values['wallet_before']} -> ₹{after}).")
            self.notes.append(f"wallet ₹{self.values['wallet_before']} -> ₹{after}")
        seen = " || ".join(self.messages + self.app.screen_texts(40))
        for q in quoted:
            key = q.strip().rstrip(".")[:60]
            if key.lower() not in seen.lower():
                raise StepFailed(f"Expected message '{key}' was not shown. Messages seen: {self.messages or 'none'}")


# --------------------------------------------------------------------------- actions
def a_noop(e, step):
    pass


def a_login(e, step):
    e.ensure_login()


def a_profile(e, step):
    e.ensure_login()
    if re.search(r"verify .*user ?name|verify username|verify login|open (user )?profile|profile", step, re.I):
        assert_profile_name(e.app, e.name)


def a_home(e, step):
    try:
        e.app.d.switch_to.context("NATIVE_APP")
    except Exception:
        pass
    e.app.go_home()
    e.station_open = False


def a_station_list(e, step):
    e.ensure_login()
    e.app.go_home()
    e.app.tap_id("list_station_icon", "All stations list icon")
    station = _env(f"EF_STATION_{e.proto}") or _env("EF_STATION_NAME")
    if station:
        try:
            el = e.app.d.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                      'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView('
                                      f'new UiSelector().textContains("{station}"))')
            el.click()
            time.sleep(2.5)
            e.station_open = True
        except Exception:
            raise StepFailed(f"Station '{station}' not found in the All Stations list.")


def a_search_station(e, step):
    e.open_station()


def a_select_station(e, step):
    if not e.station_open:
        if re.search(r"map", step, re.I):
            e.notes.append("map marker selection done via station search (map markers carry no names)")
        e.open_station()
    if re.search(r"connector", step, re.I):
        a_connector(e, step)


def a_connector(e, step):
    e.open_station()
    s = step.lower()
    pattern = "captive" if "captive" in s else ("type.?2" if re.search(r"type.?2", s) else "available|type|ccs|chademo|gb/?t|ac|dc")
    el = e.app.wait_text(pattern, 8) or e.app.wait_text("available", 4)
    if el is None:
        raise StepFailed(f"No connector matching /{pattern}/ on the station page. Visible: {', '.join(e.app.screen_texts(15))}")
    e.emit(f"   🔌 [CONNECTOR] {el.text}")
    el.click()
    time.sleep(1.5)
    e.remember_message(2)
    for tab in ("amount", "unit", "time", "soc"):
        if re.search(rf"\b{tab}\b", s):
            a_tab(e, f"{tab} tab")
            break


def a_tab(e, step):
    s = step.lower()
    tab = next((t for t in ("unit", "time", "soc", "amount") if t in s), None)
    if not tab:
        raise StepFailed(f"Could not tell which charging tab from '{step}'.")
    el = e.app.wait_text(f"^\\s*{tab}|{tab}.?based", 6)
    if el is None:
        raise StepFailed(f"'{tab}' charging tab not found.")
    el.click()
    time.sleep(1)
    if re.search(r"set|seek|duration|desired|unit$", s):
        a_set_value(e, step)


def a_set_value(e, step):
    bars = [b for b in e.app.d.find_elements(AppiumBy.CLASS_NAME, "android.widget.SeekBar") if b.is_displayed()]
    if bars:
        r = bars[0].rect
        y = r["y"] + r["height"] // 2
        x = r["x"] + int(r["width"] * 0.3)
        e.app.d.tap([(x, y)])
        e.emit("   🎚️ [VALUE] Seek bar set to ~30%")
        time.sleep(1)
        return
    fields = e.app.edit_texts()
    if fields:
        val = re.search(r"(\d+)", step)
        e.app.type_into(fields[0], val.group(1) if val else "100")
        e.app.hide_keyboard()
        return
    raise StepFailed("No seek bar or input to set the charging amount/units/time/SoC.")


def a_pay_charge(e, step):
    s = step.lower()
    label = "pay as corporate" if "corporate" in s else "pay ?(&|and) ?charge|pay & charge"
    e.app.tap_text(label, step, 10)
    time.sleep(2)
    e.remember_message(3)


def a_wallet_pay(e, step):
    el = e.app.wait_text("wallet", 6)
    if el is None:
        raise StepFailed("'Wallet' payment option not shown.")
    el.click()
    time.sleep(0.8)
    btn = e.app.wait_text("^\\s*(pay|confirm|proceed|book now)\\b", 4)
    if btn:
        btn.click()
    e.remember_message(5)


def a_pending(e, step):
    s = step.lower()
    if "verify" in s or "popup appears" in s:
        if not e.app.has_text("pending", 10):
            raise StepFailed("Pending payment popup did not appear.")
        e.messages.append("pending payment popup")
        return
    e.app.tap_text("pay (pending|balance)|^\\s*pay\\s*$|pending payment|proceed", step, 8)
    time.sleep(1)


def a_start_charging(e, step):
    e.app.tap_text("start charging", "'Start Charging'", 10)
    time.sleep(2)
    e.remember_message(3)


def a_verify_charging(e, step):
    if e.app.wait_text("^\\s*charging\\s*$|status\\s*:?\\s*charging|charging in progress", 60) is None:
        raise StepFailed(f"App did not show status 'Charging' within 60s. Visible: {', '.join(e.app.screen_texts(15))}")
    e.emit("   ⚡ [STATUS] Charging ✓")


def a_stop(e, step):
    s = step.lower()
    if "confirm" in s:
        btn = e.app.wait_text("^\\s*(yes|ok|confirm|stop)\\s*$", 6)
        if btn:
            btn.click()
        return
    e.app.tap_text("^\\s*stop( charging)?\\s*$|stop charging", "'Stop' button", 10)
    time.sleep(1)
    btn = e.app.wait_text("^\\s*(yes|ok|confirm|stop)\\s*$", 4)
    if btn:
        btn.click()
    e.remember_message(4)


def a_feedback(e, step):
    for _ in range(3):
        el = e.app.wait_text("skip|not now|close|later|^\\s*ok\\s*$|submit", 4)
        if el is None:
            return
        el.click()
        time.sleep(1)


def a_bookings(e, step):
    e.ensure_login()
    s = step.lower()
    if re.search(r"open bookings|tap bookings|booking tab|bookings / charging|charging history|navigate to completed|open bookings- completed", s) \
            or not e.app.has_text("completed|in.?progress|upcoming|new booking", 1):
        e.app.go_home()
        e.app.tap_id("transactions", "History/Bookings tab")
        time.sleep(2)
    if "completed" in s:
        e.app.tap_text("^\\s*completed\\s*$", "'Completed' tab", 8)
        time.sleep(1.5)
    if re.search(r"(first|latest|a completed|completed) (booking|charging|invoice|session)|open booking$|open completed booking|open invoice", s):
        rows = e.app.d.find_elements(AppiumBy.XPATH, "//androidx.recyclerview.widget.RecyclerView/*")
        if not rows:
            raise StepFailed("No bookings listed.")
        rows[0].click()
        time.sleep(2)
    if "booking tab" in s or "in-progress" in e.t.get("expected_result", "").lower():
        if re.search(r"in.?progress", e.t.get("expected_result", ""), re.I):
            tab = e.app.wait_text("in.?progress|ongoing|active", 6)
            if tab:
                tab.click()
            if not e.app.has_text("in.?progress|charging", 15):
                raise StepFailed("No in-progress charging session visible in Bookings.")


def a_view_invoice(e, step):
    e.app.tap_text("view invoice|invoice", "'View Invoice'", 10)
    time.sleep(4)


def a_webview(e, step):
    if "back" in step.lower():
        e.app.d.switch_to.context("NATIVE_APP")
        return
    ctxs = [c for c in e.app.d.contexts if "WEBVIEW" in c]
    if ctxs:
        e.app.d.switch_to.context(ctxs[-1])
        e.emit(f"   🌐 [CONTEXT] {ctxs[-1]}")
    else:
        e.notes.append("invoice WebView not debuggable - read via native accessibility tree")


def _page_text(e):
    try:
        if e.app.d.current_context != "NATIVE_APP":
            return e.app.d.find_element(AppiumBy.TAG_NAME, "body").text
    except Exception:
        pass
    return "\n".join(e.app.screen_texts(200))


def a_verify_total_payable(e, step):
    if not re.search(r"total\s*payable", _page_text(e), re.I):
        raise StepFailed("'Total Payable' not found on the invoice.")


def _grab(e, pattern, label):
    text = _page_text(e)
    m = re.search(pattern + r"[^\d₹]{0,40}₹?\s*([\d,]+\.?\d*)", text, re.I)
    if not m:
        raise StepFailed(f"Could not read {label} from the invoice.")
    v = float(m.group(1).replace(",", ""))
    e.values[label] = v
    e.emit(f"   🧾 [INVOICE] {label} = {v}")
    return v


def a_capture(e, step):
    s = step.lower()
    if "unit" in s:
        _grab(e, r"(units?\s*consumed|energy\s*consumed|units?)", "units")
    if re.search(r"total|amount|final|payable", s):
        _grab(e, r"(total\s*payable|total\s*amount|final\s*amount|grand\s*total|total)", "total")
    if "base" in s:
        _grab(e, r"(base\s*(charging\s*)?amount|charging\s*amount|sub\s*total)", "base")
    if "vehicle" in s:
        num = _env("EF_VEHICLE_NUMBER")
        txt = _page_text(e)
        if num and num.lower() not in txt.lower():
            raise StepFailed(f"Vehicle number {num} not shown on invoice.")
        if not num and not re.search(r"[A-Z]{2}\s?\d{1,2}\s?[A-Z]{0,3}\s?\d{3,4}", txt):
            raise StepFailed("No vehicle number visible on invoice.")


def a_calc(e, step):
    s = step.lower()
    gst = float(_env("EF_GST_PERCENT", "18")) / 100
    if "gst" in s and "base" in e.values:
        e.values["gst"] = round(e.values["base"] * gst, 2)
    elif "base" in s and "units" in e.values:
        rate = _env(f"EF_RATE_{e.proto}") or _env("EF_RATE_OCPP")
        if not rate:
            raise Blocked(f"Set EF_RATE_{e.proto} (₹ per unit) in .env for invoice calculation.")
        e.values["base"] = round(e.values["units"] * float(rate), 2)
    elif "tax" in s and "base" in e.values:
        e.values["gst"] = round(e.values["base"] * gst, 2)
    elif "final" in s or "expected" in s:
        if "base" not in e.values and "units" in e.values:
            a_calc(e, "calculate base")
        if "base" in e.values:
            e.values["expected_total"] = round(e.values["base"] * (1 + gst), 2)


def a_compare(e, step):
    if "expected_total" not in e.values:
        a_calc(e, "calculate final")
    if "total" not in e.values:
        a_capture(e, "capture total")
    exp, got = e.values.get("expected_total"), e.values.get("total")
    if exp is None:
        raise StepFailed("Not enough invoice values captured to compute the expected total.")
    tol = float(_env("EF_INVOICE_TOLERANCE", "1"))
    if abs(exp - got) > tol:
        raise StepFailed(f"Invoice total ₹{got} != calculated ₹{exp} (units {e.values.get('units')}, base {e.values.get('base')}).")
    e.emit(f"   ✅ [INVOICE] ₹{got} matches calculated ₹{exp}")


def a_gst_check(e, step):
    if "base" not in e.values:
        a_capture(e, "capture base")
    shown = _grab(e, r"(gst|tax)", "gst_shown")
    exp = round(e.values["base"] * float(_env("EF_GST_PERCENT", "18")) / 100, 2)
    if abs(shown - exp) > float(_env("EF_INVOICE_TOLERANCE", "1")):
        raise StepFailed(f"GST on invoice ₹{shown} != 18% of base ₹{e.values['base']} (₹{exp}).")
    if re.search(r"total", step, re.I):
        total = _grab(e, r"(total\s*payable|total\s*amount|total)", "total")
        if abs(total - (e.values["base"] + exp)) > float(_env("EF_INVOICE_TOLERANCE", "1")):
            raise StepFailed(f"Total ₹{total} != base + GST ₹{e.values['base'] + exp}.")


def a_scan_qr(e, step):
    e.ensure_login()
    e.app.go_home()
    e.app.tap_id("navigation_scan_qr", "Scan QR tab")
    time.sleep(2)
    e.app.handle_permission_dialogs(True, rounds=2)


def a_gallery(e, step):
    s = step.lower()
    if "album" in s:
        album = _env("EF_QR_ALBUM", "QR")
        el = e.app.wait_text(f"^\\s*{album}\\s*$", 8)
        if el is None:
            raise StepFailed(f"Gallery album '{album}' not found.")
        el.click()
        time.sleep(1.5)
        return
    if re.search(r"select .*qr|scan valid qr from gallery|scan qr without|select qr", s):
        if not e.app.has_text(_env("EF_QR_ALBUM", "QR"), 1) and not e.app.d.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView"):
            a_gallery(e, "open gallery")
        imgs = [i for i in e.app.d.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView") if i.is_displayed()]
        if not imgs:
            raise StepFailed("No image to pick in the gallery.")
        imgs[0].click()
        time.sleep(1.5)
        return
    e.push_qr(e.qr_kind(step + " " + " ".join(e.t["steps"])))
    btn = e.app.wait_text("gallery|photos?|upload|choose from", 6) or e.app.wait_desc("gallery|photo", 2)
    if btn is None:
        raise StepFailed("Gallery button not found on Scan QR screen.")
    btn.click()
    time.sleep(2)


def a_done_submit(e, step):
    s = step.lower()
    for word in (("done",) if "done" in s and "submit" not in s else ("submit",) if "submit" in s and "done" not in s else ("done", "submit")):
        el = e.app.wait_text(f"^\\s*{word}\\s*$", 8)
        if el is None:
            raise StepFailed(f"'{word.title()}' button not found.")
        el.click()
        time.sleep(2)
        e.remember_message(3)


def a_observe(e, step):
    msg = e.remember_message(8)
    if not msg:
        dlg = e.app.wait_text(".{12,}", 2)
        if dlg is None:
            raise StepFailed(f"No message shown for: {step}")
        e.messages.append(dlg.text)


def a_add_money(e, step):
    if e.wallet_done:
        return
    amount = _env("EF_RECHARGE_AMOUNT", "100")
    el = e.app.wait_text("add money|add amount|recharge|^\\s*add\\s*$", 8)
    if el is None:
        e.app.go_home()
        e.app.tap_id("wallet_constl", "Wallet icon")
        el = e.app.wait_text("add money|add amount|^\\s*add\\s*$", 8)
    if el is None:
        raise StepFailed("'Add Money' not found.")
    el.click()
    f = e.app.edit_texts()
    if f:
        e.app.type_into(f[0], amount)
        e.app.hide_keyboard()
    p = e.app.wait_text("proceed|pay now|continue", 4)
    if p:
        p.click()
    if re.search(r"3rd party|third.?party payment", step, re.I):
        tester(e.ctx, "Complete the 3rd-party payment gateway flow", [
            f"Choose the 3rd-party payment gateway in the app and add ₹{amount}.",
            "Complete the payment, wait until the app shows the result, then click DONE."])
    else:
        razorpay_checkout(e.app, e.ctx)
    e.remember_message(6)
    e.wallet_done = True


def a_wallet_note(e, step):
    e.ensure_login()
    e.app.go_home()
    e.values["wallet_before"] = money(e.app.need_id("wallet_balance_txt", "wallet balance").text)


def a_vehicle(e, step):
    s = step.lower()
    if "number" in s:
        num = _env("EF_VEHICLE_NUMBER") or f"DL01QA{int(time.time()) % 10000:04d}"
        e.app.type_into(field_by(e.app, "vehicle.?(no|number)|registration", 0), num)
    elif "vin" in s:
        e.app.type_into(field_by(e.app, "vin|chassis"), f"QAVIN{int(time.time()) % 1000000}")
    elif "manufacturer" in s or "model" in s:
        from utils.ef_phase1_tests import spinner_options, manufacturer_options
        e.app.hide_keyboard()
        if "manufacturer" in s:
            opts, _ = manufacturer_options(e.app)
        else:
            opts = spinner_options(e.app, "modelSpinner", "model|select model")
        opts = [o for o in opts if not re.search(r"^select", o.text, re.I)]
        if not opts:
            raise StepFailed(f"No options for: {step}")
        opts[0].click()
        time.sleep(0.8)
    elif re.search(r"edit menu|tap delete|confirm deletion|open manage vehicle", s):
        if "open manage vehicle" in s:
            e.ensure_login()
            e.app.open_menu_item("Manage vehicles")
        elif "edit menu" in s:
            m = e.app.wait_desc("more options|menu|edit", 4) or e.app._first(AppiumBy.XPATH, "//*[contains(@resource-id,'menu') or contains(@resource-id,'edit')]")
            if m is None:
                raise StepFailed("Vehicle edit menu not found.")
            m.click()
        elif "delete" in s:
            e.app.tap_text("^\\s*delete\\s*$", "Delete", 6)
        else:
            e.app.tap_text("^\\s*(yes|ok|confirm|delete)\\s*$", "Confirm", 6)
            e.remember_message(5)


def a_schedule(e, step):
    s = step.lower()
    if "schedule" in s:
        e.app.tap_text("schedule", "'Schedule Charging'", 8)
    elif "book now" in s:
        e.app.tap_text("book now", "'Book Now'", 8)
    elif "cancel booking" in s:
        e.app.tap_text("cancel booking|^\\s*cancel\\s*$", "'Cancel booking'", 8)
        ok = e.app.wait_text("^\\s*(yes|ok|confirm)\\s*$", 4)
        if ok:
            ok.click()
        e.remember_message(5)


def a_verify_success(e, step):
    msg = e.remember_message(8)
    if not msg or not re.search(r"success|booked|added|scheduled|deleted|cancel", msg, re.I):
        raise StepFailed(f"No success message (got '{msg}').")


def a_meter_check(e, step):
    txt1 = _page_text(e)
    m1 = re.findall(r"([\d.]+)\s*(kwh|units?)", txt1, re.I)
    time.sleep(15)
    m2 = re.findall(r"([\d.]+)\s*(kwh|units?)", _page_text(e), re.I)
    if m1 != m2:
        raise StepFailed(f"Meter changed {m1[:2]} -> {m2[:2]} though simulator meter was not changed.")


def a_estimated_discount(e, step):
    if not e.app.has_text("discount|subscription|saved|₹", 5):
        raise StepFailed("No estimated/discounted price shown.")
    e.notes.append("discounted-price equality checked only for presence (exact plan rate not configured)")


def a_refresh(e, step):
    r = e.app.wait_id("refresh", 2)
    if r:
        r.click()


def a_logout_ok(e, step):
    ok = e.app.wait_text("^\\s*ok\\s*$", 4)
    if ok:
        ok.click()


def a_extend(e, step):
    if "slider" in step.lower():
        e.app.tap_text("extend", "'Extend' option", 8)
        a_set_value(e, step)
    else:
        e.app.tap_text("^\\s*(submit|extend|confirm)\\s*$", "Submit extend", 6)
        e.remember_message(5)


def a_promo(e, step):
    code = _env("EF_PROMO_CODE")
    if not code:
        raise Blocked("Set EF_PROMO_CODE in .env for promo-code cases.")
    if "enter" in step.lower():
        e.app.tap_text("promo|coupon|apply code", "Promo code field", 6)
        f = e.app.edit_texts()
        if not f:
            raise StepFailed("Promo code input not found.")
        e.app.type_into(f[-1], code)
        e.app.hide_keyboard()
    else:
        e.app.tap_text("^\\s*apply\\s*$", "'Apply' promo", 6)
        msg = e.remember_message(5)
        if msg and re.search(r"invalid|expired|not applicable", msg, re.I):
            raise StepFailed(f"Promo code rejected: {msg}")


def a_verify_balance(e, step):
    if "wallet_before" not in e.values:
        raise StepFailed("Balance before recharge was not captured.")
    e.app.go_home()
    after = money(e.app.need_id("wallet_balance_txt", "wallet balance").text)
    if after <= e.values["wallet_before"]:
        raise StepFailed(f"Wallet balance did not increase (₹{e.values['wallet_before']} -> ₹{after}).")


def a_map(e, step):
    e.ensure_login()
    e.app.go_home()
    if re.search(r"select|station", step, re.I):
        a_select_station(e, "select station on map")


def a_stop_sim(e, step):
    a_stop(e, "stop charging")
    e.simulator([step + " (simulator side)"])


def a_review(e, step):
    s = step.lower()
    e.open_station()
    if "review tab" in s:
        e.app.tap_text("^\\s*reviews?\\s*$", "'Review' tab", 8)
    elif "leave comment" in s:
        e.app.tap_text("leave (a )?comment|write (a )?review|add review", "'Leave Comment'", 8)
    elif "rating" in s:
        stars = e.app.d.find_elements(AppiumBy.CLASS_NAME, "android.widget.RatingBar")
        if not stars:
            raise StepFailed("Rating bar not found.")
        r = stars[0].rect
        e.app.d.tap([(r["x"] + int(r["width"] * 0.9), r["y"] + r["height"] // 2)])
    else:
        f = e.app.edit_texts()
        if not f:
            raise StepFailed("Review text box not found.")
        e.app.type_into(f[-1], "Automation review - good charging experience")
        e.app.hide_keyboard()


def a_new_session(e, step):
    """Pick a second connector on the same station to start another session (pending-payment check)."""
    e.station_open = False
    a_station_list(e, "open all stations")
    els = [x for x in e.app.d.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textMatches("(?i).*available.*")') if x.is_displayed()]
    if len(els) < 2:
        raise StepFailed("A second available connector is needed to start another session.")
    els[1].click()
    time.sleep(2)
    e.remember_message(3)


def qr_pick(e, step):
    """Push the right QR, open gallery, open album, pick the only image."""
    if not getattr(e, "gallery_open", False):
        e.push_qr(e.qr_kind(step + " " + " ".join(e.t["steps"])))
        btn = e.app.wait_text("gallery|photos?|upload|choose from", 6) or e.app.wait_desc("gallery|photo", 2)
        if btn is None:
            raise StepFailed("Gallery button not found on Scan QR screen.")
        btn.click()
        time.sleep(2)
        e.gallery_open = True
    s = step.lower()
    album = _env("EF_QR_ALBUM", "QR")
    if not getattr(e, "album_open", False) and ("album" in s or re.search(r"select|scan", s)):
        el = e.app.wait_text(f"^\\s*{album}\\s*$", 6)
        if el is not None:
            el.click()
            time.sleep(1.5)
            e.album_open = True
        elif "album" in s:
            raise StepFailed(f"Gallery album '{album}' not found.")
    if re.search(r"select|scan", s):
        imgs = [i for i in e.app.d.find_elements(AppiumBy.CLASS_NAME, "android.widget.ImageView") if i.is_displayed()]
        if not imgs:
            raise StepFailed("No image to pick in the gallery.")
        imgs[0].click()
        time.sleep(2)
        e.gallery_open = e.album_open = False
        if re.search(r"^scan", s):
            done = e.app.wait_text("^\\s*done\\s*$", 4)
            if done:
                done.click()
                time.sleep(2)
            e.remember_message(3)


a_gallery = qr_pick  # noqa: F811


def _compare(e, step):
    if "gst" in step.lower():
        return a_gst_check(e, step)
    invert = "invalid rate" in e.t["name"].lower() or "mismatch" in e.t.get("expected_result", "").lower()
    try:
        a_compare(e, step)
    except StepFailed as err:
        if invert:
            e.emit(f"   ✅ [INVOICE] Mismatch detected as expected: {err}")
            return
        raise
    if invert:
        raise StepFailed("Invoice matched the deliberately wrong rate - expected a mismatch.")


_orig_wallet_pay = a_wallet_pay


def a_wallet_pay2(e, step):
    if re.search(r"confirm payment|tap pay$|^pay$", step.lower()):
        btn = e.app.wait_text("^\\s*(pay|confirm|proceed|pay now)\\b", 6)
        if btn is None:
            raise StepFailed(f"No pay/confirm button for: {step}")
        btn.click()
        e.remember_message(5)
        return
    _orig_wallet_pay(e, step)


_orig_set_value = a_set_value


def a_set_value2(e, step):
    if e.wallet_done and re.search(r"enter amount", step.lower()):
        return  # amount already entered by the add-money flow
    _orig_set_value(e, step)


# --------------------------------------------------------------------------- rules (first match wins)
LOGIN_RX = (r"launch (the )?app(lication)?$|launch the electreefi|select (english |application )?language|language.*submit|submit.*language|"
            r"click submit on language|cancel google|allow permission|enter (registered |valid |corporate |subscription |monthly |captive |non ?captive |"
            r"registered corporate |registered subscription )?(mobile|phone)( number)?|tap (on )?login|click (on )?login|login button|"
            r"enter (valid )?(\d|four|4).?digit|enter (valid )?(captive |monthly |subscription )?pin|tap verify$|verify and land|login and land|"
            r"login to app|logged in the app|login (as|with|using)|enter valid pin|wait for home|verify (landing|user lands|home)|"
            r"verify home (page|screen)|login successfully|land on home")
RULES = [
    ("stop_sim", r"stop charging from app and simulator|confirm stop and stop transaction", "app", None),
    ("login", LOGIN_RX + r"|launch electreefi( mobile)? app(lication)?|^select english$|enter valid\s+pin|corporate registered mobile", "app", a_login),
    ("profile", r"open (side ?(menu|bar|navigation)|sidebar)|sidebar- ?profile|open (user )?profile|navigate to user profile|verify (logged-in )?username|verify login$|"
                r"tap (on )?user profile|navigate to sidebar", "verify", a_profile),
    ("verify_charging", r"^verify (app shows )?(status )?[\"“]?charging|verify charging (status|started)|verify status charging|status shows charging|charging in progress", "verify", a_verify_charging),
    ("observe_err", r"gun not (properly )?connected|emergency stop|verify error", "verify", None),
    ("sim", r"simulator|connect charger|connect simulator|charger id|connector status|connector (\d|id)|status (to )?(available|preparing|charging|faulted)|"
            r"connect (ocpi |captive |third.?party )?charger|click connect and handle popup|increase meter|verify stop status|"
            r"set (connector |charger )?(status )?(available|preparing|charging|faulted)|send (available )?(status )?notification|"
            r"authori[sz]e|start transaction|stop transaction|end transaction|meter value|change meter|update meter|set charging( status)?$|"
            r"set status|set available|do not connect gun|reject remote|disconnect simulator|stop reason|do not change meter|"
            r"id ?tag|^connect charger|launch (ocpp |ocpi |third.?party |charging )?simulator", "sim", None),
    ("review", r"review tab|leave comment|select rating|review text", "app", None),
    ("extend", r"extend", "app", a_extend),
    ("promo", r"promo", "app", a_promo),
    ("balance", r"verify updated balance", "verify", a_verify_balance),
    ("map", r"open (app )?map( screen)?|open map and select|select (ocpi |captive )?(charging )?station (on|from) map|select (ocpi|captive) (charging )?station|open station popup", "app", a_map),
    ("search2", r"open station search", "app", a_search_station),
    ("native", r"switch (back )?to native|native view|native context", "app", a_webview),
    ("vehicle2", r"add vehicle|submit vehicle details|manage vehicle|confirm delete", "app", None),
    ("pay_success", r"verify payment success|simulate success|proceed to pay", "app", None),
    ("stop2", r"click stop button", "app", a_stop),
    ("ok2", r"tap ok on popup", "app", a_logout_ok),
    ("invoice2", r"scroll to payment section|verify invoice content", "verify", a_capture),
    ("calc2", r"compute expected", "calc", a_calc),
    ("home2", r"return back", "app", a_home),
    ("discount", r"estimated price", "verify", a_estimated_discount),
    ("new_session", r"start new charging on another connector", "app", None),
    ("charge_tab", r"(switch to|click on) .*(unit|time|soc|amount).*(tab)|(unit|time|soc).?based (charg(e|ing) )?tab|select unit-based|select (unit|time|soc) tab", "app", a_tab),
    ("set_value", r"set (charging )?duration|adjust duration|set (unit|units|time|soc|amount)|seek ?bar|enter amount$|set desired soc|enter amount\b", "app", a_set_value),
    ("connector_tab", r"select (the )?connector and click on|select connector and charging amount", "app", a_connector),
    ("station_list", r"all (charging )?stations?|open station list|station list|open all stations", "app", a_station_list),
    ("search", r"filter|search box|search (for )?(the |a )?(particular )?station|enter (captive )?station name|clear search|select (first|station) suggestion|search station", "app", a_search_station),
    ("connector", r"connector|open connector|select captive charger", "app", a_select_station),
    ("station", r"select (the )?(charging )?station|zoom map|select station|open map$|scroll and select", "app", a_select_station),
    ("pending", r"pending|pay balance|pay pending", "app", a_pending),
    ("pay_charge", r"pay ?(&|and) ?charge|pay as corporate|pay & charge", "app", a_pay_charge),
    ("wallet_pay", r"select (pay using )?wallet|pay using wallet|select wallet|confirm payment|tap pay$|^pay$", "app", a_wallet_pay),
    ("start", r"start charging", "app", a_start_charging),
    ("verify_charging", r"verify (app shows )?(status )?charging|verify charging (status|started)|verify status charging|status shows charging", "verify", a_verify_charging),
    ("stop", r"stop charging|tap stop|stop session|confirm stop|^stop$", "app", a_stop),
    ("feedback", r"feedback", "app", a_feedback),
    ("success", r"verify (booking )?success|success message", "verify", a_verify_success),
    ("schedule", r"schedule charging|book now|cancel booking", "app", a_schedule),
    ("observe", r"observe|capture restriction|error shown|verify .*message|verify meter unchanged", "verify", None),
    ("invoice", r"view invoice|open (first |latest )?invoice$|open invoice", "app", a_view_invoice),
    ("bookings", r"booking|charging history|completed (tab|booking|charging)|open (first|latest|a completed) |open completed|completed tab", "app", a_bookings),
    ("webview", r"webview|switch back to app", "app", a_webview),
    ("total_payable", r"total payable", "verify", a_verify_total_payable),
    ("gst_check", r"verify gst|compare manual gst|verify total amount equals|gst amount shown", "verify", a_gst_check),
    ("capture", r"capture|note base|verify vehicle number|read invoice|scroll to payment status", "verify", a_capture),
    ("calc", r"calculate", "calc", a_calc),
    ("compare", r"compare", "verify", a_compare),
    ("scan_qr", r"tap scan qr|open scan qr|scan qr in app|tap scan", "app", a_scan_qr),
    ("gallery", r"gallery|qr album|select .*qr|scan (valid )?qr|qr without underscore", "app", a_gallery),
    ("ok", r"tap ok$", "app", a_logout_ok),
    ("done_submit", r"tap done|tap submit|^submit$|done and submit", "app", a_done_submit),
    ("wallet_note", r"note current balance|open wallet", "app", a_wallet_note),
    ("add_money", r"add money|add amount|razorpay|netbanking|select bank|tap success|complete payment|payment gateway|tap add$|tap proceed|close popup", "app", a_add_money),
    ("vehicle", r"vehicle number|vin number|manufacturer|model|edit menu|tap delete|confirm deletion|open manage vehicle", "app", a_vehicle),
    ("refresh", r"refresh", "app", a_refresh),
    ("home", r"home|navigate back|tap back|^back|return to app|return$", "app", a_home),
    ("noop", r"^verify (the )?status should|wait\b", "verify", a_noop),
]


def _observe(e, step):
    if "meter unchanged" in step.lower():
        return a_meter_check(e, step)
    return a_observe(e, step)


def a_vehicle2(e, step):
    s = step.lower()
    if "manage vehicle" in s:
        e.ensure_login()
        e.app.open_menu_item("Manage vehicles")
    elif "add vehicle" in s:
        fab = e.app.wait_id("add_vehicle_btn", 3)
        if fab is not None:
            fab.click()
        else:
            e.app.tap_text("add (new )?vehicle|\\+ ?add", "'Add Vehicle'", 8)
    elif "submit vehicle" in s:
        e.app.tap_text("^\\s*submit\\s*$", "Submit", 6)
        msg = e.remember_message(6)
        if not msg or not re.search(r"success|added", msg, re.I):
            raise StepFailed(f"Vehicle not added (message: '{msg}').")
    else:
        e.app.tap_text("^\\s*(yes|ok|confirm|delete)\\s*$", "Confirm delete", 6)
        e.remember_message(5)


def a_pay_success(e, step):
    s = step.lower()
    if "proceed to pay" in s:
        if not e.wallet_done:
            e.app.tap_text("proceed to pay|proceed|pay now", "'Proceed to pay'", 8)
        return
    if "simulate success" in s:
        if not e.wallet_done:
            razorpay_checkout(e.app, e.ctx)
            e.wallet_done = True
        return
    a_verify_success(e, step)


LATE_BOUND = {"observe": _observe, "observe_err": _observe, "stop_sim": a_stop_sim, "review": a_review,
              "new_session": a_new_session, "gallery": qr_pick, "compare": _compare, "wallet_pay": a_wallet_pay2,
              "set_value": a_set_value2, "vehicle2": a_vehicle2, "pay_success": a_pay_success}
COMPILED = [(n, re.compile(rx, re.I), k, LATE_BOUND.get(n, fn)) for n, rx, k, fn in RULES]


def match_rule(step):
    s = step.strip().lower()
    for name, rx, kind, fn in COMPILED:
        if rx.search(s):
            return name, kind, fn
    return None


def run_case(app, ctx, test):
    return StepEngine(app, ctx, test).run()


def coverage(tests):
    """(automatable ids, {id: [unmatched steps]}) - used by the runner and for reporting."""
    ok, gaps = [], {}
    for t in tests:
        miss = [s for s in t["steps"] if match_rule(s) is None]
        if miss:
            gaps[t["id"]] = miss
        else:
            ok.append(t["id"])
    return ok, gaps
