"""
Charge_IN / ElectreeFi iOS app helper on top of WebDriverAgent (utils.wda_client.WDASession).

Screens are located by their visible labels (taken from the Charge_iN iOS screenshots: Home map with
'Search Location', 'Available', 'Nearby Stations', tab bar Home / History / Scan QR / Wallet / More;
'Charging Stations' list; station page with 'Connectors' / 'Details'; 'Charging Options' with 'BOOK AND PAY').
iOS accessibility identifiers are not known yet, so the first run on a device is a calibration run:
every failure saves the screenshot + page source and lists the visible labels.
"""
import re
import time
import xml.etree.ElementTree as ET

from utils import ios_device
from utils.wda_client import WDASession


class StepFailed(Exception):
    pass


class Blocked(Exception):
    pass


def _q(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")


def P_label(text, kind=None):
    """Predicate: element whose label/name/value contains `text` (case-insensitive)."""
    t = _q(text)
    base = f"(label CONTAINS[c] '{t}' OR name CONTAINS[c] '{t}' OR value CONTAINS[c] '{t}')"
    return f"type == 'XCUIElementType{kind}' AND {base}" if kind else base


def P_regex(rx, kind=None):
    r = _q(f".*({rx}).*")
    base = f"(label MATCHES[c] '{r}' OR name MATCHES[c] '{r}' OR value MATCHES[c] '{r}')"
    return f"type == 'XCUIElementType{kind}' AND {base}" if kind else base


class IOSApp:
    def __init__(self, session: WDASession, bundle_id, emit, artifact=None):
        self.s, self.bundle, self.emit = session, bundle_id, emit
        self._evidence_path = None
        self._evidence_captured = False

    def capture_evidence(self):
        """Capture the active feature screen before cleanup navigates back to Home."""
        if not self._evidence_path:
            return
        try:
            self.s.screenshot(self._evidence_path)
            self._evidence_captured = True
        except Exception:
            pass
        self.artifact = artifact or (lambda name: None)

    # ------------------------------------------------------------ finding
    def find(self, predicate, timeout=8):
        return self.s.find(predicate, timeout)

    def _onscreen_elements(self):
        """Parse current WDA XML and return visible OR on-screen elements within window bounds."""
        src = self.s.source()
        if not src:
            return []
        try:
            root = ET.fromstring(src)
        except Exception:
            return []
        win_w, win_h = self.s.window_size()
        out = []
        for n in root.iter():
            tag = n.tag.replace("XCUIElementType", "")
            x = int(n.get("x", 0) or 0)
            y = int(n.get("y", 0) or 0)
            w = int(n.get("width", 0) or 0)
            h = int(n.get("height", 0) or 0)
            if w <= 0 or h <= 0 or x < 0 or y < 0 or x >= win_w or y >= win_h:
                continue
            txt = n.get("label") or n.get("name") or n.get("value") or ""
            if txt:
                out.append((tag, txt, x, y, w, h, n.get("visible") == "true"))
        return out

    def find_onscreen_rect(self, pattern, kind=None, timeout=0.0):
        rx = re.compile(pattern, re.IGNORECASE)
        deadline = time.time() + timeout
        while True:
            for tag, txt, x, y, w, h, _ in self._onscreen_elements():
                if kind and tag != kind:
                    continue
                if rx.search(txt):
                    return x, y, w, h, txt
            if time.time() >= deadline:
                return None
            time.sleep(0.5)

    def tap_onscreen(self, pattern, what=None, kind=None, timeout=6.0):
        hit = self.find_onscreen_rect(pattern, kind=kind, timeout=timeout)
        if hit is None:
            raise StepFailed(f"{what or pattern} not found on screen. Visible: {', '.join(self.labels(25))}")
        x, y, w, h, _ = hit
        self.s.tap_xy(x + w // 2, y + h // 2)
        time.sleep(1.2)
        return hit

    def has(self, text, timeout=0.0, kind=None):
        if self.find(P_label(text, kind), timeout) is not None:
            return True
        if kind is None:
            return self.find_onscreen_rect(re.escape(text)) is not None
        return False

    def need(self, text, what=None, timeout=10, kind=None):
        el = self.find(P_label(text, kind), timeout)
        if el is None:
            raise StepFailed(f"{what or text} not found. Visible: {', '.join(self.s.visible_labels(25))}")
        return el

    def tap(self, text, what=None, timeout=10, kind=None):
        el = self.need(text, what, timeout, kind)
        self.s.click(el)
        time.sleep(1.2)
        return el

    def tap_regex(self, rx, what, timeout=10, kind=None):
        el = self.find(P_regex(rx, kind), timeout)
        if el is None:
            raise StepFailed(f"{what} not found. Visible: {', '.join(self.s.visible_labels(25))}")
        self.s.click(el)
        time.sleep(1.2)
        return el

    def labels(self, n=40):
        return self.s.visible_labels(n)

    def text_fields(self):
        out = []
        for kind in ("TextField", "SecureTextField", "SearchField"):
            out += [e for e in self.s.find_all(f"type == 'XCUIElementType{kind}'") if self.s.is_visible(e)]
        return out

    # ------------------------------------------------------------ system prompts
    def handle_alerts(self, rounds=4):
        for _ in range(rounds):
            if not self.s.alert_text():
                return
            buttons = self.s.alert_buttons()
            pick = next((b for b in buttons if "While Using" in b), None) \
                or next((b for b in buttons if b.lower() in ("allow", "ok", "allow full access")), None)
            if not pick:
                return
            self.emit(f"   🔔 [ALERT] '{(self.s.alert_text() or '')[:60]}' -> {pick}")
            self.s.alert_click(pick)
            time.sleep(1)

    def scroll_up(self):
        w, h = self.s.window_size()
        self.s.swipe(w // 2, int(h * 0.30), w // 2, int(h * 0.78), 0.35)
        time.sleep(1.0)

    def scroll_down(self):
        w, h = self.s.window_size()
        self.s.swipe(w // 2, int(h * 0.72), w // 2, int(h * 0.28), 0.35)
        time.sleep(1.0)

    def find_scroll(self, predicate, scrolls=2, timeout=2.0):
        el = self.find(predicate, timeout)
        for _ in range(scrolls):
            if el is not None:
                return el
            self.scroll_down()
            el = self.find(predicate, timeout)
        return el

    def dismiss_popups(self):
        """In-app popups seen on Charge_IN (wallet top-up suggestion, 'Not Now')."""
        for rx in ("may be later|maybe later", "^not now$", "^skip$"):
            el = self.find(P_regex(rx, "Button"), 0.5)
            if el is not None:
                self.emit(f"   💡 [POPUP] {self.s.attr(el, 'label')}")
                self.s.click(el)
                time.sleep(1)

    # ------------------------------------------------------------ navigation
    def tab(self, name):
        el = self.find(f"type == 'XCUIElementTypeButton' AND (label ==[c] '{_q(name)}' OR name ==[c] '{_q(name)}')", 6)
        if el is None:
            el = self.find(P_label(name, "Button"), 2)
        if el is None:
            raise StepFailed(f"Tab '{name}' not found. Visible: {', '.join(self.labels(25))}")
        self.s.click(el)
        time.sleep(1.5)
        self.handle_alerts()
        self.dismiss_popups()

    def on_home(self, timeout=2):
        if self.find(P_label("Search Location"), timeout) is None:
            return False
        if self.find(P_label("Clear text", "Button"), 0) is not None:
            return False
        if self.find("type == 'XCUIElementTypeKeyboard'", 0) is not None:
            return False
        return self.find(P_regex("drop_down|Charging Stations|Quick Charge"), 0) is None

    def relaunch(self):
        """Kill and relaunch the app when an overlay or phone call blocks navigation."""
        ios_device.kill(self.bundle)
        time.sleep(1.0)
        ios_device.launch(self.bundle)
        for _ in range(15):
            time.sleep(1.0)
            self.handle_alerts(1)
            self.dismiss_popups()
            if self.on_home(0.5) or self.on_login_screen():
                return

    def back(self):
        for pred in ("type == 'XCUIElementTypeButton' AND (label ==[c] 'Back' OR name ==[c] 'Back' OR name CONTAINS[c] 'back')",
                     "type == 'XCUIElementTypeNavigationBar'"):
            el = self.find(pred, 1.5)
            if el is not None:
                if "NavigationBar" in pred:
                    btns = self.s.find_all("type == 'XCUIElementTypeNavigationBar' AND visible == 1")
                    if not btns:
                        continue
                    r = self.s.rect(btns[0])
                    self.s.tap_xy(r["x"] + 30, r["y"] + r["height"] // 2)
                else:
                    self.s.click(el)
                time.sleep(1.2)
                return
        w, h = self.s.window_size()
        self.s.swipe(2, h // 2, w * 0.8, h // 2, 0.3)       # edge swipe = iOS back gesture
        time.sleep(1.2)

    def go_home(self):
        for _ in range(6):
            self.handle_alerts(1)
            self.dismiss_popups()
            if self.on_home(1):
                return
            if self.has("Home", 0.5, "Button"):
                self.tab("Home")
                if self.on_home(2):
                    return
            self.back()
        if not self.on_home(1):
            self.relaunch()
        if not self.on_home(2):
            raise StepFailed(f"Could not get back to the Home map. Visible: {', '.join(self.labels(20))}")

    def button_right_of(self, anchor_text, index=0):
        """Unlabelled icon buttons (Filter, Notifications) sit to the right of the 'Search Location' field."""
        anchor = self.find(P_label(anchor_text), 5)
        if anchor is None:
            raise StepFailed(f"'{anchor_text}' not found to locate the icon next to it.")
        a = self.s.rect(anchor)
        cy = a["y"] + a["height"] // 2
        cands = []
        for b in self.s.find_all("type == 'XCUIElementTypeButton' AND visible == 1"):
            r = self.s.rect(b)
            if r["x"] > a["x"] + a["width"] - 10 and abs((r["y"] + r["height"] // 2) - cy) < max(30, a["height"]):
                cands.append((r["x"], b))
        cands.sort()
        if len(cands) <= index:
            raise StepFailed(f"Icon #{index + 1} to the right of '{anchor_text}' not found.")
        return cands[index][1]

    # ------------------------------------------------------------ login
    def is_logged_in(self):
        return self.on_home(1.5) or self.has("History", 0.5, "Button")

    def on_login_screen(self):
        return self.find(P_regex("^login$|^continue$", "Button"), 0.5) is not None and bool(self.text_fields())

    def login(self, mobile, pin):
        self.handle_alerts()
        self.dismiss_popups()
        if self.is_logged_in():
            self.emit("   ✅ [LOGIN] Already logged in")
            return
        # If the previous test stopped inside a sub-screen or overlay, recover cleanly first
        if not self.on_login_screen():
            for _ in range(5):
                self.back()
                self.handle_alerts(1)
                self.dismiss_popups()
                if self.is_logged_in():
                    self.emit("   ✅ [LOGIN] Returned from sub-screen, already logged in")
                    return
                if self.on_login_screen():
                    break
        if not self.is_logged_in() and not self.on_login_screen():
            self.relaunch()
            if self.is_logged_in():
                self.emit("   ✅ [LOGIN] Relaunched into logged-in session")
                return
        fields = self.text_fields()
        if not fields:
            raise StepFailed(f"Mobile number field not found on the login screen. Visible: {', '.join(self.labels(20))}")
        self.emit(f"   ⌨️ [MOBILE] {mobile} -> Login")
        self.s.type(fields[0], mobile)
        self.s.hide_keyboard()
        self.tap_regex("^login$|^continue$|^next$", "'Login' button", kind="Button")
        if self.find(P_regex("pin"), 12) is None:
            raise StepFailed(f"PIN screen did not open after Login. Visible: {', '.join(self.labels(20))}")
        self.emit("   🔐 [PIN] Entering PIN -> Verify")
        boxes = self.text_fields()
        if not boxes:
            raise StepFailed("PIN field not found.")
        if len(boxes) >= 4 and len(pin) == 4:
            for b, d in zip(boxes, pin):
                self.s.type(b, d)
        else:
            self.s.type(boxes[0], pin)
        self.s.hide_keyboard()
        btn = self.find(P_regex("^verify$|^submit$|^continue$", "Button"), 3)
        if btn is not None:
            self.s.click(btn)
        for _ in range(15):
            time.sleep(1)
            self.handle_alerts()
            if self.is_logged_in():
                self.dismiss_popups()
                self.emit("   ✅ [LOGIN] Home screen reached")
                return
        raise StepFailed(f"Home screen not reached after PIN. Visible: {', '.join(self.labels(20))}")

    # ------------------------------------------------------------ messages
    def message_after(self, before_labels, timeout=5):
        """Return any new short text that appeared (toasts / alerts / inline errors)."""
        deadline = time.time() + timeout
        while time.time() < deadline:
            alert = self.s.alert_text()
            if alert:
                return alert
            new = [l for l in self.labels(60) if l not in before_labels and len(l) > 8]
            if new:
                return new[0]
            time.sleep(0.5)
        return ""
