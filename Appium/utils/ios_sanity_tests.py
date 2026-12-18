"""
iOS Basic Sanity (Charge_IN / ElectreeFi iOS) - 18 read-only checks run through WebDriverAgent.

Read-only by design: nothing is booked, paid, saved or changed (Add Vehicle and Logout are opened and cancelled).
Each handler(app, ctx) returns a PASSED summary or raises StepFailed / Blocked.
"""
import time

from utils import ios_device
from utils.ef_ios import IOSApp, StepFailed, Blocked, P_label, P_regex


def _login(app, ctx):
    mobile, pin = ctx["mobile"], ctx["pin"]
    if not (mobile and pin):
        raise Blocked("iOS test user mobile/PIN not set - fill 'iOS test user' on the Config page.")
    app.login(mobile, pin)
    app.go_home()


# --------------------------------------------------------------------------- app
def IOS_01(app, ctx):
    """App launch stability: 3 cold starts, each must reach Login or Home with no crash log."""
    before = set(ios_device.crash_files())
    timings = []
    for n in range(1, 4):
        ios_device.kill(app.bundle)
        time.sleep(1.5)
        t0 = time.time()
        if not ios_device.launch(app.bundle):
            raise StepFailed(f"Cold start {n}: app did not launch.")
        reached = None
        while time.time() - t0 < 25:
            app.handle_alerts()
            if app.on_home(1):
                reached = "Home"
                break
            if app.text_fields() and app.find(P_regex("mobile|login"), 0.5):
                reached = "Login"
                break
            time.sleep(0.5)
        if reached is None:
            raise StepFailed(f"Cold start {n}: neither Login nor Home appeared within 25 s. Visible: {', '.join(app.labels(15))}")
        timings.append(f"#{n} {reached} in {time.time() - t0:.1f}s")
        app.emit(f"   🚀 [COLD START {n}] {reached} in {time.time() - t0:.1f}s")
    new = [f for f in ios_device.crash_files() if f not in before and ios_device.crash_is_app(f, app.bundle)]
    if new:
        raise StepFailed(f"Crash log(s) created during cold starts: {', '.join(new)}")
    return "PASSED: 3 cold starts without crash - " + "; ".join(timings) + "."


def IOS_02(app, ctx):
    """Login with the registered mobile number and PIN."""
    if app.is_logged_in():
        _logout(app)
    _login(app, ctx)
    return f"PASSED: Logged in with {ctx['mobile']} and PIN; Home map displayed."


def _find_on_more(app, pattern, what, scroll_first="top"):
    if scroll_first == "top":
        app.scroll_up()
    hit = app.find_onscreen_rect(pattern, timeout=2.0)
    if hit is None:
        app.scroll_down()
        hit = app.find_onscreen_rect(pattern, timeout=2.0)
    if hit is None and scroll_first != "top":
        app.scroll_up()
        hit = app.find_onscreen_rect(pattern, timeout=2.0)
    if hit is None:
        raise StepFailed(f"{what} not found on More screen. Visible: {', '.join(app.labels(25))}")
    return hit


def _tap_on_more(app, pattern, what, scroll_first="top"):
    x, y, w, h, _ = _find_on_more(app, pattern, what, scroll_first=scroll_first)
    app.s.tap_xy(x + w // 2, y + h // 2)
    time.sleep(1.5)


def _logout(app):
    app.tab("More")
    _tap_on_more(app, r"^logout$|log out", "'Logout'", scroll_first="none")
    app.tap_regex("^ok$|^yes$|^logout$|log out", "Logout confirmation", timeout=6, kind="Button")
    if app.find(P_regex("mobile|login"), 10) is None:
        raise StepFailed("Logout did not return to the Login screen.")
    app.emit("   🚪 [LOGOUT] back on Login screen")


# --------------------------------------------------------------------------- More / profile
def IOS_03(app, ctx):
    """More tab: profile name, mobile number and menu items."""
    _login(app, ctx)
    app.tab("More")
    app.scroll_up()
    wanted = {"Change PIN": r"change pin", "Manage vehicles": r"manage vehicle", "Logout": r"^logout$|log out"}
    found = {k for k, rx in wanted.items() if app.find_onscreen_rect(rx) is not None}
    for _ in range(2):
        if len(found) == len(wanted):
            break
        app.scroll_down()
        for k, rx in wanted.items():
            if k not in found and app.find_onscreen_rect(rx) is not None:
                found.add(k)
    missing = [k for k in wanted if k not in found]
    mob = app.has(ctx["mobile"], 1.5)
    shown_more = app.labels(25)
    app.capture_evidence()
    app.go_home()
    if missing:
        raise StepFailed(f"More screen is missing: {', '.join(missing)}. Visible: {', '.join(shown_more)}")
    return "PASSED: More screen shows " + ", ".join(wanted) + (" (registered mobile shown)." if mob else " (NOTE: mobile number not visible).")


def IOS_04(app, ctx):
    """PIN: Change PIN screen opens and blank submit is rejected."""
    _login(app, ctx)
    app.tab("More")
    _tap_on_more(app, r"change pin", "'Change PIN'", scroll_first="top")
    if app.find(P_regex("current pin|new pin"), 8) is None:
        raise StepFailed(f"Change PIN screen did not open. Visible: {', '.join(app.labels(20))}")
    fields = app.text_fields()
    before = set(app.labels(60))
    btn = app.find(P_regex("^submit$|^save$", "Button"), 5)
    if btn is None:
        raise StepFailed(f"'Submit' button not found on Change PIN screen. Visible: {', '.join(app.labels(20))}")
    enabled = app.s.attr(btn, "enabled")
    msg = ""
    if str(enabled).lower() == "false":
        msg = "Submit button disabled for blank PIN fields"
    else:
        app.s.click(btn)
        msg = app.message_after(before, 4)
        if not msg and app.find(P_regex("current pin|new pin"), 1) is not None:
            msg = "Blank submit rejected cleanly (remained on Change PIN screen)"
    app.capture_evidence()
    app.go_home()
    if len(fields) < 3:
        raise StepFailed(f"Expected 3 PIN fields (current / new / re-enter), found {len(fields)}.")
    if not msg:
        raise StepFailed("Blank Change PIN submit showed no validation message.")
    return f"PASSED: Change PIN screen has {len(fields)} PIN fields ({msg})."


def IOS_05(app, ctx):
    """Add new vehicle: form opens with Vehicle Number, Manufacturer and Model (not submitted)."""
    _login(app, ctx)
    app.tab("More")
    _tap_on_more(app, r"manage vehicle", "'Manage vehicles'", scroll_first="top")
    add = app.find(P_regex("add|\\+|plus", "Button"), 6)
    if add is None:
        raise StepFailed(f"Add vehicle button not found. Visible: {', '.join(app.labels(20))}")
    app.s.click(add)
    time.sleep(1.5)
    missing = [k for k in ("Vehicle Number", "manufacturer", "Submit") if not app.has(k, 3)]
    lmv = app.find(P_regex(r"^LMV", "Button"), 3)
    if lmv is not None:
        app.s.click(lmv)
        time.sleep(1.2)
    man = app.find_onscreen_rect(r"^Select Manufacturer$", kind="TextField", timeout=3.0)
    options = []
    if man is not None:
        app.s.tap_xy(man[0] + man[2] // 2, man[1] + man[3] // 2)
        time.sleep(2.5)
        options = [
            l for l in app.labels(60)
            if any(m in l.upper() for m in ("MAHINDRA", "TATA", "KIA", "HYUNDAI", "MG", "MORRIS", "VINFAST", "BYD", "MARUTI"))
        ]
    app.capture_evidence()
    cross = app.find(P_regex(r"CrossBlack", "Button"), 1)
    if cross is not None:
        app.s.click(cross)
        time.sleep(1.0)
    app.go_home()
    if missing:
        raise StepFailed("Add Vehicle form is missing: " + ", ".join(missing))
    if not options:
        raise StepFailed("Manufacturer list did not show any manufacturer.")
    return f"PASSED: Add Vehicle form opened (not submitted); manufacturers listed: {', '.join(options[:8])}."


def IOS_06(app, ctx):
    """Logout dialog opens and Cancel keeps the user logged in."""
    _login(app, ctx)
    app.tab("More")
    _tap_on_more(app, r"^logout$|log out", "'Logout'", scroll_first="none")
    if not app.s.alert_text() and app.find(P_regex("are you sure|log out"), 4) is None:
        raise StepFailed("Logout confirmation did not appear.")
    app.capture_evidence()
    app.tap_regex("^cancel$|^no$", "'Cancel'", timeout=5, kind="Button")
    time.sleep(1)
    if app.find(P_regex("mobile number|registered mobile"), 2) is not None and not app.has("More", 1, "Button"):
        raise StepFailed("Cancel logged the user out.")
    app.go_home()
    return "PASSED: Logout confirmation shown; Cancel kept the user logged in."


# --------------------------------------------------------------------------- tabs
def _tab_check(name, expect_rx, label):
    def handler(app, ctx):
        _login(app, ctx)
        app.tab(name)
        el = app.find(P_regex(expect_rx), 10)
        shown = app.labels(12)
        app.capture_evidence()
        app.go_home()
        if el is None:
            raise StepFailed(f"{label} did not show the expected content. Visible: {', '.join(shown)}")
        return f"PASSED: {label} opened ({', '.join(shown[:6])})."
    return handler


IOS_07 = _tab_check("History", "history|booking|completed|no .*found|session", "History tab")
IOS_08 = _tab_check("Scan QR", "scan|qr|gallery|camera|torch|flash", "Scan QR tab")
IOS_09 = _tab_check("Wallet", "wallet|balance|₹|add money|transaction", "Wallet tab")


# --------------------------------------------------------------------------- Home map
def IOS_10(app, ctx):
    """Home map: search bar, Available, Nearby Stations and the bottom tabs are shown."""
    _login(app, ctx)
    wanted = ["Search Location", "Available", "Nearby Stations", "Home", "History", "Scan QR", "Wallet", "More"]
    missing = [w for w in wanted if not app.has(w, 2)]
    if missing:
        raise StepFailed("Home screen is missing: " + ", ".join(missing))
    return "PASSED: Home map shows " + ", ".join(wanted) + "."


def _open_filter(app):
    hit = app.find_onscreen_rect(r"^mapplsFilter$", kind="Image", timeout=2.0)
    if hit is not None:
        x, y, w, h, _ = hit
        app.s.tap_xy(x + w // 2, y + h // 2)
    else:
        sf = app.find_onscreen_rect(r"^Search Location$", kind="SearchField")
        nf = app.find_onscreen_rect(r"^Notifications$", kind="Button")
        if sf and nf and nf[0] > sf[0] + sf[2]:
            fx = (sf[0] + sf[2] + nf[0]) // 2
            fy = sf[1] + sf[3] // 2
            app.s.tap_xy(fx, fy)
        else:
            btn = app.find(P_label("Filter", "Button"), 2) or app.button_right_of("Search Location", 0)
            app.s.click(btn)
    time.sleep(2)
    if app.find(P_regex("radius|connectors|apply"), 8) is None:
        raise StepFailed(f"Filter screen did not open. Visible: {', '.join(app.labels(20))}")


def IOS_11(app, ctx):
    """Filter screen shows Radius, Connectors, Availability, Clear and Apply."""
    _login(app, ctx)
    _open_filter(app)
    wanted = {"Radius": "radius", "Connectors": "connector", "Availability": "availability|show all stations",
              "Clear": "^clear$|reset", "Apply": "^apply$"}
    missing = [k for k, rx in wanted.items() if app.find(P_regex(rx), 3) is None]
    app.capture_evidence()
    app.back()
    app.go_home()
    if missing:
        raise StepFailed("Filter screen is missing: " + ", ".join(missing))
    return "PASSED: Filter screen shows Radius, Connectors, Availability, Clear and Apply."


def IOS_12(app, ctx):
    """Apply a filter on the Home page and clear it again."""
    _login(app, ctx)
    _open_filter(app)
    sw = app.s.find_all("type == 'XCUIElementTypeSwitch' AND visible == 1")
    toggled = None
    for s in sw:
        lab = app.s.attr(s, "label") or app.s.attr(s, "name") or ""
        if "24" in lab or len(sw) >= 2 and s == sw[1]:
            app.s.click(s)
            toggled = lab or "Show 24/7 open stations"
            break
    if toggled is None:
        raise StepFailed("No availability switch found to change on the Filter screen.")
    app.tap_regex("^apply$", "'Apply'", kind="Button")
    app.handle_alerts(1)
    if not app.on_home(10):
        raise StepFailed(f"Apply did not return to the Home map. Visible: {', '.join(app.labels(20))}")
    app.capture_evidence()
    _open_filter(app)
    app.tap_regex(r"^clear(\s+all)?$|^reset$", "'Clear'", timeout=6, kind="Button")
    app.handle_alerts(2)
    ap = app.find(P_regex("^apply$", "Button"), 2)
    if ap is not None:
        app.s.click(ap)
        app.handle_alerts(1)
    app.go_home()
    fc = app.find_onscreen_rect(r"filter clear", kind="Button")
    if fc is not None:
        app.s.tap_xy(fc[0] + fc[2] // 2, fc[1] + fc[3] // 2)
        time.sleep(1.0)
        app.handle_alerts(2)
    return f"PASSED: Changed '{toggled}', applied (back on Home map without error), then cleared the filters."


def IOS_13(app, ctx):
    """Available stations filter."""
    _login(app, ctx)
    fc = app.find_onscreen_rect(r"filter clear", kind="Button")
    if fc is not None:
        app.s.tap_xy(fc[0] + fc[2] // 2, fc[1] + fc[3] // 2)
        time.sleep(1.0)
        app.handle_alerts(2)
    app.tap_onscreen(r"^Available$", "'Available' chip", kind="StaticText")
    app.handle_alerts(1)
    time.sleep(1.5)
    # Tapping Available toggles the map chip (button becomes '1'); open ShowList to verify Available rows
    _open_station_list(app)
    shown = app.labels(40)
    statuses = [l for l in shown if "available" in l.lower()]
    app.capture_evidence()
    app.back()
    app.go_home()
    # Untoggle Available filter if still active ('Button:1')
    active_chip = app.find_onscreen_rect(r"^1$", kind="Button")
    if active_chip is not None:
        ax, ay, aw, ah, _ = active_chip
        app.s.tap_xy(ax + aw // 2, ay + ah // 2)
        time.sleep(1.0)
        app.handle_alerts(1)
    if not statuses:
        raise StepFailed(f"No 'Available' station shown after the Available filter. Visible: {', '.join(shown[:15])}")
    return f"PASSED: Available filter shows available stations ({len(statuses)} 'Available' labels on list)."


def IOS_14(app, ctx):
    """Nearby Stations shows stations near the user with distances."""
    _login(app, ctx)
    app.tap_onscreen(r"Nearby Stations", "'Nearby Stations' chip", kind="StaticText")
    time.sleep(1.5)
    shown = app.labels(40)
    dist = [l for l in shown if " km" in l.lower()]
    if not dist:
        _open_station_list(app)
        shown = app.labels(50)
        dist = [l for l in shown if " km" in l.lower()]
        app.capture_evidence()
        app.back()
    else:
        app.capture_evidence()
    app.go_home()
    if not dist:
        raise StepFailed(f"No station distances shown for Nearby Stations. Visible: {', '.join(shown[:15])}")
    return f"PASSED: Nearby Stations shows {len(dist)} distance labels (e.g. {dist[0]})."


def IOS_15(app, ctx):
    """Notifications icon opens the Notifications page."""
    _login(app, ctx)
    btn = app.find(P_label("Notification", "Button"), 2) or app.button_right_of("Search Location", 1)
    app.s.click(btn)
    if app.find(P_regex("notification"), 8) is None:
        raise StepFailed(f"Notifications page did not open. Visible: {', '.join(app.labels(15))}")
    app.capture_evidence()
    app.back()
    app.go_home()
    return "PASSED: Notifications page opened."


def _open_station_list(app):
    hit = app.find_onscreen_rect(r"^ShowList$", kind="Image", timeout=3.0)
    if hit is not None:
        x, y, w, h, _ = hit
        app.s.tap_xy(x + w // 2, y + h // 2)
    else:
        btn = app.find(P_regex("list|charging station", "Button"), 2)
        if btn is not None:
            app.s.click(btn)
        else:
            app.tap_onscreen(r"^Available$", "'Available' chip")
    time.sleep(2.0)
    if app.find(P_regex("charging stations"), 8) is None:
        raise StepFailed(f"'Charging Stations' list did not open. Visible: {', '.join(app.labels(20))}")


def IOS_16(app, ctx):
    """Charging Stations list opens and lists stations."""
    _login(app, ctx)
    _open_station_list(app)
    shown = app.labels(50)
    rows = [l for l in shown if " km" in l.lower()]
    app.capture_evidence()
    app.go_home()
    if not rows:
        raise StepFailed("Charging Stations list shows no stations.")
    return f"PASSED: Charging Stations list shows {len(rows)} station(s)."


def IOS_17(app, ctx):
    """Station details open from the list (Connectors / Details) and Back returns."""
    _login(app, ctx)
    _open_station_list(app)
    first = app.find(P_regex(" km$|km\\b"), 4)
    if first is None:
        raise StepFailed("No station row to open.")
    r = app.s.rect(first)
    app.s.tap_xy(r["x"] - 200 if r["x"] > 220 else r["x"] + 10, r["y"] - 30)
    time.sleep(3)
    ok = app.find(P_regex("^connectors$|^details$"), 8)
    app.capture_evidence()
    app.back()
    back_ok = app.find(P_regex("charging stations"), 5) is not None
    app.go_home()
    if ok is None:
        raise StepFailed(f"Station details (Connectors / Details) did not open. Visible: {', '.join(app.labels(15))}")
    return "PASSED: Station details opened (Connectors / Details tabs)" + ("; Back returned to the list." if back_ok else "; NOTE: Back did not return to the list.")


def IOS_18(app, ctx):
    """Type in the map search box and search a charging station on the Filter screen."""
    _login(app, ctx)
    field = app.find(P_label("Search Location"), 5)
    if field is None:
        raise StepFailed("'Search Location' box not found.")
    app.s.click(field)
    time.sleep(1)
    tf = app.text_fields()
    if not tf:
        raise StepFailed("Search Location did not open a text field.")
    before = app.labels(60)
    app.s.type(tf[0], ctx.get("map_query", "Noida"))
    time.sleep(3)
    sugg = [l for l in app.labels(60) if l not in before]
    app.s.hide_keyboard()
    app.back()
    if not app.on_home(2):
        app.relaunch()
    app.go_home()
    _open_filter(app)
    sf = app.find(P_label("Search by Station"), 5)
    if sf is None:
        raise StepFailed("'Search by Station' box not found on the Filter screen.")
    app.s.click(sf)
    time.sleep(1)
    tf2 = app.text_fields()
    before2 = app.labels(60)
    app.s.type(tf2[0], ctx.get("station_query", "MP"))
    time.sleep(3)
    sugg2 = [l for l in app.labels(60) if l not in before2]
    app.capture_evidence()
    app.s.hide_keyboard()
    app.back()
    app.go_home()
    if not sugg:
        raise StepFailed(f"Map search for '{ctx.get('map_query', 'Noida')}' showed no suggestions.")
    if not sugg2:
        raise StepFailed(f"Station search for '{ctx.get('station_query', 'MP')}' showed no suggestions.")
    return (f"PASSED: Map search showed {len(sugg)} suggestion(s) (e.g. {sugg[0]}); "
            f"station search showed {len(sugg2)} (e.g. {sugg2[0]}).")


HANDLERS = {f"IOS-{n:02d}": globals()[f"IOS_{n:02d}"] for n in range(1, 19)}
