"""Robot keyword library: the Charge_IN Android app's Complaint / Support Ticket screens, driven over adb.

Reuses the device helpers of the Android device checks (Appium/utils/chargein_phase3_runner.py and
chargein_support_checks.py: uiautomator dumps + input taps, no Appium server), so one Robot suite can act in
the CMS (SeleniumLibrary) and verify / act in the app on the connected phone.

Screens (Charge_IN 1.0.10):
  More > Complaint or Grievance  ComplainHomeActivity, tabs Open / Closed, cards: assigne_to_txt_val = ticket id,
                                 issue_commnet_txt_val, reported_date_txt_val, forward_img (opens the detail)
  Complaint Detail               history_issue_id_val, issue_status_txt_val, station_name_txt_val, ...
  Raise A Complaint              CreateComplainActivity (ticket_type_spinner, category_spinner, sub_category_spinner,
                                 autoCompleteFilterByName, remark_edit_txt, authorised_call, here_by_decleration, submit_btn)
Device: env ANDROID_UDID / ANDROID_SERIAL, else the first adb device.
"""
import os
import re
import subprocess
import sys
import time
from pathlib import Path

def _appium_dir():
    """Appium/ next to the Robot tree (resources/ may be a link, so try the plain and the resolved path)."""
    if os.getenv("APPIUM_DIR"):
        return Path(os.environ["APPIUM_DIR"])
    for start in (Path(os.path.abspath(__file__)), Path(__file__).resolve()):
        for base in start.parents:
            if (base / "Appium" / "utils" / "chargein_phase3_runner.py").exists():
                return base / "Appium"
    raise ImportError("Appium/utils/chargein_phase3_runner.py not found above " + __file__ + " (set APPIUM_DIR).")


_APPIUM = _appium_dir()
if str(_APPIUM) not in sys.path:
    sys.path.insert(0, str(_APPIUM))

from utils import chargein_phase3_runner as p3          # noqa: E402
from utils import chargein_support_checks as sc          # noqa: E402
from robot.api import logger                             # noqa: E402
from robot.libraries.BuiltIn import BuiltIn              # noqa: E402

_find, _nodes = p3._find, p3._nodes


class ChargeInAppSupport:
    ROBOT_LIBRARY_SCOPE = "SUITE"

    def __init__(self):
        self.dev = None

    # ------------------------------------------------------------------ device
    def app_connect_device(self):
        """Connects to the phone, wakes / unlocks it and brings the Charge_IN app up on the More screen.
        Returns the mobile number of the account logged in on the app."""
        serial = os.getenv("ANDROID_UDID") or os.getenv("ANDROID_SERIAL") or p3.pick_device(lambda *a, **k: None)
        if not serial:
            raise AssertionError("No Android device connected (adb devices is empty).")
        self.dev = p3.Device(serial, lambda *a, **k: None)
        p3.wake_unlock(self.dev)
        if any(a in self.dev.focus() for a in p3.LOGGED_OUT_ACTIVITIES):
            raise AssertionError("The Charge_IN app is logged out on the phone: log in with the test account first.")
        mobile = self.app_get_logged_in_mobile()
        model = self.dev.sh("getprop", "ro.product.model").strip()
        ver = re.search(r"versionName=(\S+)", self.dev.sh("dumpsys", "package", p3.PKG))
        logger.console(f"\n[APP] Phone {model} ({serial}), Charge_IN {ver.group(1) if ver else '?'}, logged in as {mobile}")
        return mobile

    def app_get_logged_in_mobile(self):
        """Mobile number shown on the app's More screen (the account the app is logged in with)."""
        if not sc._to_more(self.dev):
            raise AssertionError(f"Could not open the app's More screen (screen: {self.dev.focus()}).")
        for _ in range(5):
            m = _find(self.dev.dump(), rid="user_mobile_txt")
            if m and m["text"].strip():
                return m["text"].strip()
            time.sleep(1)
        raise AssertionError("The More screen shows no mobile number.")

    def app_screenshot(self, name):
        """Phone screenshot saved next to the Robot log and embedded in it."""
        out = Path(BuiltIn().get_variable_value("${OUTPUT DIR}"))
        safe = re.sub(r"[^A-Za-z0-9_-]+", "_", name)[:60]
        path = out / f"app_{safe}_{time.strftime('%H%M%S')}.png"
        if self.dev.screenshot(path):
            logger.info(f'<img src="{path.name}" width="300">', html=True)
        return str(path)

    # ------------------------------------------------------------------ complaint list / detail
    def _open_list(self, tab):
        for attempt in range(3):
            if "ComplainHomeActivity" in self.dev.focus():
                self.dev.back(); time.sleep(1.5)          # re-open so the list is fetched again
            sc._open_complaint(self.dev)
            if "ComplainHomeActivity" in self.dev.focus():
                return sc._tab(self.dev, tab)
            logger.console(f"\n[APP] Complaint screen did not open (attempt {attempt + 1}/3, screen "
                           f"{self.dev.focus().split('/')[-1]}); retrying...")
            self.dev.back(); time.sleep(2)
        self.app_screenshot("complaint_not_opened")
        raise AssertionError("Could not open More > Complaint or Grievance in the app.")

    def _find_card(self, ticket_id, tab, scrolls=6):
        x = self._open_list(tab)
        w, h = sc._size(self.dev)
        seen = []
        for _ in range(scrolls + 1):
            for t in sc._tickets(x):
                if t["id"] not in seen:
                    seen.append(t["id"])
                if t["id"] == str(ticket_id):
                    return t, seen
            self.dev.sh("input", "swipe", str(w // 2), str(int(h * 0.75)), str(w // 2), str(int(h * 0.35)), "400")
            time.sleep(1.2)
            x = self.dev.dump()
        return None, seen

    def app_ticket_should_be_listed(self, ticket_id, tab="Open", wait_seconds=60):
        """Waits (re-opening the Complaint screen) until ticket_id is listed under the Open / Closed tab.
        Returns the card text (remark, date)."""
        end = time.time() + int(wait_seconds)
        seen = []
        while True:
            card, seen = self._find_card(ticket_id, tab)
            if card:
                self.app_screenshot(f"ticket_{ticket_id}_{tab}")
                logger.console(f"\n[APP] Ticket {ticket_id} is listed under {tab}: '{card['remark'][:60]}' {card['date']}")
                return {"id": card["id"], "remark": card["remark"], "date": card["date"]}
            if time.time() > end:
                break
            self.dev.back(); time.sleep(5)
        self.app_screenshot(f"ticket_{ticket_id}_missing_{tab}")
        raise AssertionError(f"Ticket {ticket_id} is not listed under '{tab}' in the app after {wait_seconds}s "
                             f"(tickets shown: {', '.join(seen) or 'none'}).")

    def app_ticket_should_not_be_listed(self, ticket_id, tab="Open"):
        card, seen = self._find_card(ticket_id, tab)
        if card:
            self.app_screenshot(f"ticket_{ticket_id}_still_{tab}")
            raise AssertionError(f"Ticket {ticket_id} is still listed under '{tab}' in the app.")

    def app_get_ticket_detail(self, ticket_id, tab="Open"):
        """Opens the ticket's Complaint Detail and returns every labelled value shown (status, station, ...)."""
        card, seen = self._find_card(ticket_id, tab)
        if not card:
            raise AssertionError(f"Ticket {ticket_id} is not listed under '{tab}' (shown: {', '.join(seen) or 'none'}).")
        tgt = card["open"]
        if not tgt:
            x = self.dev.dump()
            tgt = _find(x, text=str(ticket_id))
        self.dev.tap(tgt["cx"], tgt["cy"])
        sc._wait_text(self.dev, "Complaint Detail", 10)
        time.sleep(1.5)
        x = self.dev.dump()
        vals = {n["id"]: n["text"].strip() for n in _nodes(x) if n["id"] and n["text"].strip()}
        self.app_screenshot(f"ticket_{ticket_id}_detail")
        status = vals.get("issue_status_txt_val", "")
        iid = vals.get("history_issue_id_val", "")
        logger.info(f"App Complaint Detail values: {vals}")
        logger.console(f"\n[APP] Ticket {iid or ticket_id} detail: status '{status}'")
        self.dev.back(); time.sleep(1.5)
        if iid and iid != str(ticket_id):
            raise AssertionError(f"App detail shows Issue ID '{iid}', expected {ticket_id}.")
        return {"status": status, "values": vals}

    def app_ticket_status_should_be(self, ticket_id, expected, tab="Open", wait_seconds=90):
        """Re-opens the ticket detail until its status equals expected (case and spacing ignored)."""
        norm = lambda s: re.sub(r"\s+", "", (s or "")).lower()          # app 'InProgress' == CMS 'In Progress'
        end = time.time() + int(wait_seconds)
        last = ""
        while True:
            last = self.app_get_ticket_detail(ticket_id, tab)["status"]
            if norm(last) == norm(expected):
                return last
            if time.time() > end:
                break
            time.sleep(10)
        raise AssertionError(f"App shows ticket {ticket_id} status '{last}', expected '{expected}' "
                             f"(waited {wait_seconds}s for the CMS change to reach the app).")

    # ------------------------------------------------------------------ raise a complaint
    def app_raise_complaint(self, category_type, category, sub_category, station_query, remarks):
        """Fills Raise A Complaint and taps Submit. Returns the new ticket id (the id that appears at the top
        of the Open list and was not there before)."""
        before = [t["id"] for t in sc._tickets(self._open_list("Open"))]
        p3._tap_rid(self.dev, "create_ticket_txt")
        if not p3._wait_focus(self.dev, ["CreateComplainActivity"], 8):
            raise AssertionError("'Create a ticket' did not open the Raise A Complaint form.")
        time.sleep(1.5)
        for rid, text in (("ticket_type_spinner", category_type), ("category_spinner", category),
                          ("sub_category_spinner", sub_category)):
            r = sc._choose(self.dev, rid, text)
            if r is None:
                shown = sc._option_texts(self.dev, rid)
                self.app_screenshot("raise_missing_option")
                raise AssertionError(f"'{text}' is not offered in the app's {rid} (options: {shown}).")
        # station: type, then tap the first suggestion just below the field (the popup is outside the dump)
        fld = _find(self.dev.dump(), rid="autoCompleteFilterByName")
        if fld and station_query:
            p3._type_into(self.dev, fld, station_query)
            time.sleep(2.5)
            fld = _find(self.dev.dump(), rid="autoCompleteFilterByName")
            b = p3._bounds(fld)
            self.dev.tap(fld["cx"], b[3] + 110); time.sleep(1.5)
            station = (_find(self.dev.dump(), rid="autoCompleteFilterByName") or {}).get("text", "")
            logger.console(f"\n[APP] Station picked: '{station}'")
        rm = _find(self.dev.dump(), rid="remark_edit_txt")
        p3._type_into(self.dev, rm, remarks)
        # Authorised to call -> consent dialog -> YES ; declaration checkbox
        cb = _find(self.dev.dump(), rid="authorised_call")
        if cb and cb.get("checked") != "true":
            self.dev.tap(cb["cx"], cb["cy"]); time.sleep(1.2)
            p3._tap_rid(self.dev, "okay"); time.sleep(1)
        w, h = sc._size(self.dev)
        self.dev.sh("input", "swipe", str(w // 2), str(int(h * 0.7)), str(w // 2), str(int(h * 0.4)), "300"); time.sleep(1)
        dc = _find(self.dev.dump(), rid="here_by_decleration")
        if dc and dc.get("checked") != "true":
            self.dev.tap(dc["cx"], dc["cy"]); time.sleep(1)
        self.app_screenshot("raise_complaint_filled")
        toasts = sc._submit_toasts(self.dev)
        logger.console(f"\n[APP] Submit messages: {toasts}")
        time.sleep(2)
        x = self.dev.dump()
        alert = _find(x, rid="alertMessage")
        if alert:
            logger.console(f"\n[APP] Submit dialog: '{alert['text']}'")
            self.app_screenshot("raise_complaint_dialog")
            p3._tap_rid(self.dev, "okay", x); time.sleep(2)
        if "CreateComplainActivity" in self.dev.focus():
            self.app_screenshot("raise_complaint_not_submitted")
            raise AssertionError(f"Submit did not leave the Raise A Complaint form (messages: {toasts}, "
                                 f"dialog: {alert['text'] if alert else 'none'}).")
        new = None
        for _ in range(6):
            now = [t["id"] for t in sc._tickets(self._open_list("Open"))]
            fresh = [i for i in now if i not in before]
            if fresh:
                new = fresh[0]
                break
            self.dev.back(); time.sleep(5)
        if not new:
            self.app_screenshot("raise_complaint_no_new_ticket")
            raise AssertionError(f"After Submit no new ticket appeared in the app's Open list (before: {before[:5]}).")
        self.app_screenshot(f"raised_ticket_{new}")
        logger.console(f"\n[APP] Raised ticket {new}")
        return new
