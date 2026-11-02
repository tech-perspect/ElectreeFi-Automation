"""
Executes Charge_IN (iOS) test cases on a real iPhone through go-ios + WebDriverAgent.

Every step asserts on what is actually on screen. When an expected element is missing the step
fails and the visible labels + page source are saved, so locators can be corrected.
"""
import json
import re
import time
from pathlib import Path

from config.clients import CLIENTS
from utils import ios_device
from utils.api_capture import ApiCapture, pc_lan_ip, PORT as PROXY_PORT
from utils.wda_client import WDASession

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SHOTS_DIR = REPORTS_DIR / "screenshots"
ARTIFACTS_DIR = REPORTS_DIR / "chargein_runs"
CAPTURE_DIR = REPORTS_DIR / "api_capture"

CLIENT = CLIENTS["chargein"]  # default; execute_chargein_tests() switches to the selected iOS app
OTP_TIMEOUT_S = 300

BUTTON = "type == 'XCUIElementTypeButton'"
SUBMIT_WORDS = "continue|next|login|log in|sign in|sign up|get otp|send otp|proceed|submit|register|verify|confirm|set pin|save|done"
P_SUBMIT = f"{BUTTON} AND label MATCHES[c] '.*({SUBMIT_WORDS}).*' AND enabled == 1"
P_TEXT = "type == 'XCUIElementTypeTextField'"
P_SECURE = "type == 'XCUIElementTypeSecureTextField'"
P_NOT_NOW = f"{BUTTON} AND label ==[c] 'Not Now'"
P_OTP_HINT = "label CONTAINS[c] 'otp' OR value CONTAINS[c] 'otp' OR label CONTAINS[c] 'verification code'"
P_SKIP = f"{BUTTON} AND label MATCHES[c] '.*(skip|get started|let.s start).*'"


class StepFailed(Exception):
    pass


class ChargeInRunner:
    def __init__(self, emit, is_running, otp_state):
        self.emit = emit
        self.is_running = is_running
        self.otp_state = otp_state  # {"waiting": bool, "otp": str|None}
        self.s = None
        self.step_no = 0
        self.art_dir = None

    # ------------------------------------------------------------------ helpers
    def _artifact(self, name):
        """Save screenshot + page source for this step."""
        self.step_no += 1
        stem = f"{self.step_no:02d}_{name}"
        try:
            self.s.screenshot(self.art_dir / f"{stem}.png")
            (self.art_dir / f"{stem}.xml").write_text(self.s.source(), encoding="utf-8")
        except Exception as e:
            self.emit(f"   ⚠️ [ARTIFACT] Could not save {stem}: {e}")

    def _fail(self, msg):
        labels = self.s.visible_labels() if self.s else []
        if labels:
            self.emit(f"   🔎 [ON SCREEN] {', '.join(labels[:20])}")
        if self.s:
            self._artifact("FAILED")
        raise StepFailed(msg)

    def _handle_system_alerts(self, rounds=4):
        """Accept location / notification permission prompts when present."""
        for _ in range(rounds):
            text = self.s.alert_text()
            if not text:
                return
            buttons = self.s.alert_buttons()
            pick = next((b for b in buttons if "While Using" in b), None) \
                or next((b for b in buttons if b.lower() in ("allow", "ok")), None)
            if not pick:
                return  # not a permission alert - leave it for the flow (e.g. 'Not Now')
            self.emit(f"   🔔 [ALERT] '{text[:70]}' -> tapping '{pick}'")
            self.s.alert_click(pick)
            time.sleep(1.2)

    def _tap_submit(self, what):
        btn = self.s.find(P_SUBMIT, timeout=8)
        if not btn:
            self._fail(f"No enabled submit button found after {what}.")
        label = self.s.attr(btn, "label")
        self.emit(f"   👆 [TAP] '{label}'")
        self.s.click(btn)
        time.sleep(2.0)
        alert = self.s.alert_text()
        if alert and not self.s.find(P_NOT_NOW, timeout=0.5):
            self.emit(f"   💬 [APP ALERT] {alert}")
        return label

    def _fill_code(self, code, kind):
        """Fill a PIN/OTP either into one field or into one-digit boxes."""
        fields = [f for f in self.s.find_all(P_SECURE) if self.s.is_visible(f)]
        if not fields:
            fields = [f for f in self.s.find_all(P_TEXT) if self.s.is_visible(f)]
        if not fields:
            self._fail(f"No input field found for {kind}.")
        if len(fields) >= len(code):
            for i, digit in enumerate(code):
                self.s.type(fields[i], digit)
            used = len(code)
        else:
            self.s.type(fields[0], code)
            used = 1
        self.emit(f"   ⌨️ [{kind}] entered into {used} field(s)")
        return fields, used

    # ------------------------------------------------------------------ test
    def run_ci01(self, test):
        mobile, pin = CLIENT["signup_mobile"], CLIENT["signup_pin"]
        if not (mobile and pin):
            raise StepFailed(f"Sign-up mobile/PIN not set for {CLIENT['name']} iOS - fill them on the Config page.")
        if not (CLIENT["app_id"] and CLIENT["app_path"]):
            raise StepFailed(f"Bundle id / IPA path not set for {CLIENT['name']} iOS - fill them on the Config page.")
        tid = test["id"]
        self.art_dir = ARTIFACTS_DIR / tid / time.strftime("%Y%m%d_%H%M%S")
        self.art_dir.mkdir(parents=True, exist_ok=True)
        notes = []

        # --- pre-requisites (real checks) ---
        self.emit("   🔌 [PRE-REQ] Checking iPhone connection (go-ios)...")
        if not ios_device.device_connected():
            raise StepFailed("iPhone not detected over USB (go-ios list is empty). Re-plug the cable, unlock and trust the PC.")
        if not ios_device.wda_installed():
            raise StepFailed(f"WebDriverAgent ({ios_device.WDA_BUNDLE_ID}) is not installed on the iPhone. "
                             "Install the signed WebDriverAgentRunner build from the iOS team (WebDriverAgent bundle ID is on the Config page).")
        self.emit("   🚇 [PRE-REQ] Starting iOS tunnel + WebDriverAgent...")
        if not ios_device.ensure_wda():
            raise StepFailed("WebDriverAgent did not start. See reports\\ios_logs\\wda.log "
                             "(common causes: developer image not mounted, untrusted developer profile on the phone).")

        capture = ApiCapture(self.art_dir / "api_capture.jsonl")
        if capture.start():
            self.emit(f"   📡 [API CAPTURE] mitmproxy listening on {pc_lan_ip()}:{PROXY_PORT} "
                      "(iPhone Wi-Fi proxy must point here)")
        else:
            notes.append("API capture proxy failed to start.")
            self.emit("   ⚠️ [API CAPTURE] mitmproxy failed to start - continuing without API capture")

        try:
            # --- fresh install ---
            self.emit("   🧹 [FRESH INSTALL] Uninstalling and reinstalling Charge_IN...")
            ios_device.uninstall(CLIENT["app_id"])
            if not ios_device.install(CLIENT["app_path"]):
                raise StepFailed(f"Could not install {CLIENT['app_path']} on the iPhone.")

            self.emit(f"   🚀 [LAUNCH] Opening {CLIENT['app_id']} via WebDriverAgent...")
            self.s = WDASession(CLIENT["app_id"])
            time.sleep(3)
            self._handle_system_alerts()

            for _ in range(5):  # onboarding / intro screens
                if self.s.find(P_TEXT, timeout=1.5):
                    break
                skip = self.s.find(P_SKIP, timeout=1.5) or self.s.find(P_SUBMIT, timeout=1)
                if not skip:
                    break
                self.emit(f"   ⏭️ [ONBOARDING] tapping '{self.s.attr(skip, 'label')}'")
                self.s.click(skip)
                time.sleep(1.5)
                self._handle_system_alerts()

            # --- step 1: mobile number ---
            field = self.s.find(P_TEXT, timeout=15)
            if not field:
                self._fail("Mobile number field not found on the first screen.")
            self.emit(f"   ⌨️ [MOBILE] Entering {mobile}")
            self.s.type(field, mobile)
            self.s.hide_keyboard()
            self.s.screenshot(SHOTS_DIR / f"{tid}_before.png")
            self._artifact("mobile_entered")
            self._tap_submit("entering mobile number")
            self._handle_system_alerts()
            self._artifact("after_mobile_submit")

            if self.s.find("label CONTAINS[c] 'enter pin' OR label CONTAINS[c] 'enter your pin'", timeout=2) \
                    and not self.s.find("label CONTAINS[c] 'set' OR label CONTAINS[c] 'confirm' OR label CONTAINS[c] 'create'", timeout=1):
                self._fail(f"App asked to ENTER an existing PIN - {mobile} looks already registered, so this is not a fresh sign-up.")

            # --- step 2: set PIN ---
            if not (self.s.find(P_SECURE, timeout=12) or self.s.find(P_TEXT, timeout=2)):
                self._fail("PIN setup screen did not appear after submitting the mobile number.")
            self.emit("   🔐 [SET PIN] Entering and confirming PIN")
            fields, used = self._fill_code(pin, "PIN")
            if len(fields) >= used + len(pin):           # separate confirm boxes
                for i, digit in enumerate(pin):
                    self.s.type(fields[used + i], digit)
            elif used == 1 and len(fields) >= 2:          # PIN + confirm PIN fields
                self.s.type(fields[1], pin)
            self.s.hide_keyboard()
            self._artifact("pin_entered")
            self._tap_submit("setting the PIN")
            if self.s.find(P_SECURE, timeout=2) and not self.s.find(P_NOT_NOW, timeout=1):
                self.emit("   🔐 [CONFIRM PIN] Confirmation screen detected - re-entering PIN")
                self._fill_code(pin, "CONFIRM PIN")
                self.s.hide_keyboard()
                self._tap_submit("confirming the PIN")

            # --- step 3: 'Not Now' popup ---
            not_now = None
            deadline = time.time() + 15
            while time.time() < deadline and not not_now:
                if "Not Now" in (self.s.alert_buttons() or []):
                    self.emit(f"   💬 [POPUP] '{(self.s.alert_text() or '')[:80]}' -> 'Not Now'")
                    self.s.alert_click("Not Now")
                    not_now = "alert"
                    break
                btn = self.s.find(P_NOT_NOW, timeout=1)
                if btn:
                    self.emit("   💬 [POPUP] tapping in-app 'Not Now'")
                    self.s.click(btn)
                    not_now = "in-app"
            if not not_now:
                self._fail("Expected popup with 'Not Now' did not appear after setting the PIN.")
            time.sleep(1.5)
            self._artifact("after_not_now")

            # --- step 4: OTP (manual) ---
            if not (self.s.find(P_OTP_HINT, timeout=15) or self.s.find(P_TEXT, timeout=2)):
                self._fail("OTP verification screen did not appear.")
            self._artifact("otp_screen")
            self.otp_state.update(waiting=True, otp=None)
            self.emit(f"   ⏳ [OTP] WAITING FOR TESTER: enter the OTP on the iPhone, or type it in the runner OTP box "
                      f"(timeout {OTP_TIMEOUT_S // 60} min)")
            deadline = time.time() + OTP_TIMEOUT_S
            typed = False
            while time.time() < deadline:
                if not self.is_running():
                    raise StepFailed("Run aborted while waiting for OTP.")
                otp = self.otp_state.get("otp")
                if otp and not typed:
                    self.emit(f"   ⌨️ [OTP] Typing OTP from runner ({len(otp)} digits)")
                    self._fill_code(otp, "OTP")
                    self.s.hide_keyboard()
                    btn = self.s.find(P_SUBMIT, timeout=3)
                    if btn:
                        self.s.click(btn)
                    typed = True
                time.sleep(3)
                if not self.s.find(P_OTP_HINT, timeout=0.5):
                    break
            else:
                self._fail("OTP screen still shown after timeout - OTP not entered or not accepted.")
            self.otp_state.update(waiting=False)
            time.sleep(3)
            self._handle_system_alerts()
            alert = self.s.alert_text()
            self.s.screenshot(SHOTS_DIR / f"{tid}_after.png")
            self._artifact("after_otp")
            if alert and re.search(r"invalid|incorrect|wrong|fail|error", alert, re.I):
                self._fail(f"App showed an error after OTP: {alert}")
            landed = ", ".join(self.s.visible_labels(12))
            self.emit(f"   ✅ [OTP] Left the OTP screen. Now showing: {landed}")
        finally:
            self.otp_state.update(waiting=False)
            capture.stop()
            calls = self._save_capture(capture, tid)
            if self.s:
                self.s.close()

        bad = [c for c in calls if c["status_code"] >= 400]
        if not calls:
            notes.append("0 API calls captured - check the iPhone Wi-Fi proxy and mitmproxy certificate trust.")
        if bad:
            lines = "; ".join(f"{c['method']} {c['url']} -> {c['status_code']}" for c in bad[:5])
            raise StepFailed(f"Sign-up UI flow completed but {len(bad)} API call(s) failed: {lines}")
        return (f"PASSED: Fresh install, mobile {mobile} accepted, PIN set, 'Not Now' popup dismissed ({not_now}), "
                f"OTP accepted. {len(calls)} API call(s) captured, none with HTTP 4xx/5xx. "
                + " ".join(notes)).strip()

    def _save_capture(self, capture, tid):
        """Convert mitmproxy records to the report's telemetry format."""
        calls = []
        for r in capture.records():
            def _body(s):
                try:
                    return json.loads(s) if s else None
                except ValueError:
                    return s
            calls.append({
                "method": r["method"], "url": r["url"], "status_code": r["status"],
                "duration_ms": r["duration_ms"], "summary": r["path"].split("?")[0].rsplit("/", 1)[-1],
                "request_headers": r["request_headers"], "request_payload": _body(r["request_body"]),
                "response_headers": r["response_headers"], "response_payload": _body(r["response_body"]),
                "failure_reason": f"HTTP {r['status']}" if r["status"] >= 400 else "",
            })
        CAPTURE_DIR.mkdir(parents=True, exist_ok=True)
        (CAPTURE_DIR / f"{tid}.json").write_text(json.dumps(calls, indent=2, ensure_ascii=False), encoding="utf-8")
        self.emit(f"   📡 [API CAPTURE] {len(calls)} call(s) saved -> reports\\api_capture\\{tid}.json")
        for c in calls:
            self.emit(f"      {c['method']:6} {c['status_code']}  {c['url'][:110]}  ({c['duration_ms']}ms)")
        return calls


def execute_chargein_tests(target_tests, emit, active_run, otp_state, client="chargein"):
    global CLIENT
    CLIENT = CLIENTS[client]
    """Runner entry point; mirrors the bookkeeping of the ElectreeFi thread."""
    runner = ChargeInRunner(emit, lambda: active_run["is_running"], otp_state)
    handlers = {"CI-01": runner.run_ci01}
    emit(f"⚡ [RUNNER INIT] {CLIENT['name']} (iOS) on iPhone 15 Pro "
         f"({ios_device.UDID}) | bundle {CLIENT['app_id']} v{CLIENT.get('app_version', '')}")
    emit(f"📋 Queued Tests: {len(target_tests)}\n" + "-" * 70)

    blocked_reason = _ios_prereqs(emit) if target_tests else None   # every iOS test needs WebDriverAgent

    for idx, test in enumerate(target_tests):
        if not active_run["is_running"]:
            emit("⏹ [ABORTED] Execution halted by user.")
            break
        tid = test["id"]
        test["status"] = "RUNNING"
        active_run["current_test"] = f"{tid}: {test['name']}"
        for old in (SHOTS_DIR / f"{tid}_before.png", SHOTS_DIR / f"{tid}_after.png"):
            old.unlink(missing_ok=True)
        start = time.time()
        emit(f"\n▶ [{idx + 1}/{len(target_tests)}] EXECUTING {tid} - {test['name']}")
        if blocked_reason:
            test.update(status="BLOCKED", actual_result=f"BLOCKED: {blocked_reason}", duration="0s")
            emit(f"   ⛔ {tid} BLOCKED: {blocked_reason}")
            active_run["completed"] += 1
            continue
        if tid.startswith("IOS-"):
            status, result = _run_ios_sanity(test, emit)
            test.update(status=status, actual_result=result, duration=f"{round(time.time() - start, 1)}s")
            emit(f"   {'🟢' if status == 'PASSED' else '⛔' if status == 'BLOCKED' else '🔴'} {tid} {status}: {result[:200]}")
            active_run["completed"] += 1
            continue
        try:
            test["actual_result"] = handlers[tid](test)
            test["status"] = "PASSED"
            emit(f"   🟢 {tid} PASSED")
        except StepFailed as e:
            test["status"] = "FAILED"
            test["actual_result"] = f"FAILED: {e}"
            emit(f"   ❌ [ASSERTION FAILED] {e}")
            emit(f"   🔴 {tid} FAILED")
        except Exception as e:
            test["status"] = "FAILED"
            test["actual_result"] = f"FAILED (runner error): {type(e).__name__}: {e}"
            emit(f"   🔴 {tid} FAILED (runner error: {e})")
        test["duration"] = f"{round(time.time() - start, 1)}s"
        active_run["completed"] += 1


def _ios_prereqs(emit):
    """Checked once per run. Returns a BLOCKED reason or None."""
    emit("   🔌 [PRE-REQ] iPhone, app and WebDriverAgent...")
    if not ios_device.device_connected():
        return "iPhone not detected over USB - connect it, unlock it and trust this PC."
    apps = ios_device._run("apps", "--list", timeout=40)[1]
    if CLIENT["app_id"] not in apps:
        return f"{CLIENT['name']} iOS app ({CLIENT['app_id']}) is not installed on the iPhone."
    if not ios_device.wda_installed():
        return (f"WebDriverAgent ({ios_device.WDA_BUNDLE_ID}) is not installed on the iPhone - waiting for the signed "
                "WebDriverAgentRunner build from the iOS team.")
    if not ios_device.ensure_wda():
        return "WebDriverAgent is installed but did not start - see reports\\ios_logs\\wda.log."
    emit("   ✅ [PRE-REQ] WebDriverAgent running")
    return None


def _run_ios_sanity(test, emit):
    from utils.ef_ios import IOSApp, StepFailed as IStepFailed, Blocked as IBlocked
    from utils.ios_sanity_tests import HANDLERS as IOS_HANDLERS
    tid = test["id"]
    run_dir = ARTIFACTS_DIR / tid / time.strftime("%Y%m%d_%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    session = None
    crashes_before = set(ios_device.crash_files())
    status, result = "FAILED", ""
    try:
        session = WDASession(CLIENT["app_id"])
        n = {"i": 0}

        def artifact(name):
            n["i"] += 1
            try:
                session.screenshot(run_dir / f"{n['i']:02d}_{name}.png")
                (run_dir / f"{n['i']:02d}_{name}.xml").write_text(session.source(), encoding="utf-8")
            except Exception:
                pass

        app = IOSApp(session, CLIENT["app_id"], emit, artifact)
        app.handle_alerts()
        session.screenshot(SHOTS_DIR / f"{tid}_before.png")
        ctx = {"mobile": CLIENT.get("user_mobile") or CLIENT.get("signup_mobile"),
               "pin": CLIENT.get("user_pin") or CLIENT.get("signup_pin"),
               "map_query": "Noida", "station_query": "MP"}
        result, status = IOS_HANDLERS[tid](app, ctx), "PASSED"
    except IBlocked as e:
        status, result = "BLOCKED", f"BLOCKED: {e}"
    except IStepFailed as e:
        status, result = "FAILED", f"FAILED: {e}"
        try:
            session.screenshot(run_dir / "FAILED.png")
            (run_dir / "FAILED.xml").write_text(session.source(), encoding="utf-8")
        except Exception:
            pass
    except Exception as e:
        status, result = "FAILED", f"FAILED (runner error): {type(e).__name__}: {str(e).splitlines()[0][:200]}"
    finally:
        try:
            if session is not None and status != "BLOCKED":
                session.screenshot(SHOTS_DIR / f"{tid}_after.png")
        except Exception:
            pass
    # crash check for every test: new crash report of the app under test
    new = [f for f in ios_device.crash_files() if f not in crashes_before and ios_device.crash_is_app(f, CLIENT["app_id"], run_dir)]
    if new:
        emit(f"   💥 [APP CRASH] {', '.join(new)} (copied to {run_dir.name})")
        status = "FAILED"
        result = f"APP CRASH: crash report {Path(new[0]).name}. " + result.replace("PASSED: ", "Flow before crash: ")
        ios_device.launch(CLIENT["app_id"])
    if session is not None:
        session.close()
    return status, result
