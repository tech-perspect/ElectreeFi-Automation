"""
Reproduce: Charge_IN Android - Edit Profile -> Edit -> Submit WITHOUT changing anything sends an SMS to the customer.

    venv\\Scripts\\python.exe scripts\\repro_edit_profile_sms.py explore   # login, open Edit Profile, dump screen
    venv\\Scripts\\python.exe scripts\\repro_edit_profile_sms.py repro     # full reproduction with evidence

Evidence goes to reports\\bug_repro\\edit_profile_sms\\<timestamp>\\ (screenshots, page sources, logcat,
parsed API calls, notification dump showing the SMS).
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(ROOT / ".env")

from appium import webdriver  # noqa: E402

from config import config  # noqa: E402
from config.caps import get_android_options  # noqa: E402
from utils.api_logger import ApiTelemetryCollector  # noqa: E402
from utils.ef_android import EFAndroid, StepFailed  # noqa: E402

PKG = os.getenv("CHARGEIN_ANDROID_PACKAGE", "com.mahendra.chargin")
ACTIVITY = os.getenv("CHARGEIN_ANDROID_ACTIVITY", "com.mahendra.chargin.ui.splash.SplashScreenActivity")
MOBILE = os.getenv("CIA_USER_MOBILE", "")
PIN = os.getenv("CIA_USER_PIN", "")
DEV = config.ANDROID_UDID or "a84e385b"

OUT = ROOT / "reports" / "bug_repro" / "edit_profile_sms" / time.strftime("%Y%m%d_%H%M%S")
OUT.mkdir(parents=True, exist_ok=True)
step_no = 0


def emit(msg):
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(OUT / "run.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def snap(app, name):
    global step_no
    step_no += 1
    base = OUT / f"{step_no:02d}_{name}"
    app.screenshot(base.with_suffix(".png"))
    app.dump(base.with_suffix(".xml"))
    emit(f"   📸 {base.name}.png")


def adb(*args):
    return subprocess.run(["adb", "-s", DEV, *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout


def sms_notifications():
    """SMS/messaging notifications currently posted on the phone (title + text)."""
    raw = adb("shell", "dumpsys", "notification", "--noredact")
    found = []
    for block in re.split(r"\n\s*NotificationRecord\(", raw):
        if not re.search(r"pkg=\S*(messag|mms|sms)", block, re.I):
            continue
        title = re.search(r"android\.title=String \((.*?)\)\n", block)
        text = re.search(r"android\.text=String \((.*?)\)\n", block)
        big = re.search(r"android\.bigText=String \((.*?)\)\n", block)
        when = re.search(r"\bwhen=(\d+)", block)
        found.append({"title": title and title.group(1), "text": (big or text) and (big or text).group(1),
                      "when": when and int(when.group(1))})
    return found


def chargein_sms_since(epoch_ms):
    """Charge_IN-related SMS in this phone's inbox received after epoch_ms (other messages are ignored)."""
    raw = adb("shell", "content query --uri content://sms/inbox --projection address:date:body --sort 'date DESC'")
    out = []
    for row in re.split(r"(?m)^Row: \d+ ", raw):
        m = re.match(r"address=([^,]*), date=(\d+), body=(.*)", row, re.S)
        if not m or int(m.group(2)) < epoch_ms:
            continue
        addr, body = m.group(1), m.group(3).strip()
        if re.search(r"charge.?in|mahindra|electreefi|techperspect|otp", body, re.I):
            out.append({"from": addr, "epoch_ms": int(m.group(2)), "body": body})
    return out


def open_edit_profile(app):
    # Charge_IN 1.1.13 logs in with an OTP, so never log out here: reach Home or stop.
    app.handle_startup()
    if not app.is_logged_in():
        app.restart()
    if not app.is_logged_in():
        raise StepFailed("User is not logged in - log in on the phone (OTP) and run again.")
    app.go_home()
    app.open_more()
    snap(app, "more_screen")
    app.tap_id("user_edit_txt", "Edit profile icon")
    time.sleep(2)


def main(mode):
    emit(f"Mode={mode} pkg={PKG} device={DEV} out={OUT}")
    driver = webdriver.Remote(config.APPIUM_SERVER_URL,
                              options=get_android_options(app_package=PKG, app_activity=ACTIVITY))
    app = EFAndroid(driver, DEV, emit, pkg=PKG)
    try:
        app.launch()
        if mode == "explore":
            open_edit_profile(app)
            snap(app, "edit_profile_opened")
            emit("Visible: " + " | ".join(app.screen_texts(60)))
            return

        # ---------------- full reproduction (tester's steps 1-7) ----------------
        tele = ApiTelemetryCollector("BUG_EditProfile_SMS", OUT, adb_device=DEV)
        tele.telemetry_dir = OUT
        tele.logcat_file = OUT / "android_logcat.txt"
        tele.api_summary_file = OUT / "api_calls.json"
        tele.start_capture()  # API capture covers the whole flow, login included

        # Step 1: open the app and log in with the mobile number
        app.handle_startup()
        for _ in range(5):  # leave whatever screen the app was left on (e.g. Edit Profile in edit mode)
            if app.has_id("nav_view", 1) or app.on_login_screen():
                break
            app.back()
        if not (app.has_id("nav_view", 1) or app.on_login_screen()):
            app.restart()
        if app.is_logged_in():
            app.logout()
        if not app.on_login_screen():
            raise StepFailed("Login screen not reached.")
        app.type_into(app.need_id("loginID_edtxt", "Mobile number field"), MOBILE)
        app.hide_keyboard()
        snap(app, "step1_login_mobile_entered")
        emit(f"STEP 1: mobile {MOBILE} -> Login")
        app.tap_id("login_btn", "Login button")

        # Step 2: enter the PIN (if the app asks for an OTP instead, the tester types it on the phone)
        for _ in range(20):
            if app.has_id("verify", 0.5) or app.has_id("continueOTPValidation", 0.5):
                break
        if app.has_id("continueOTPValidation"):
            snap(app, "step2_otp_screen")
            emit("STEP 2: app asked for an OTP instead of the PIN - enter it on the phone (waiting up to 3 min)")
            if not app.has_id("nav_view", 180):
                raise StepFailed("OTP was not entered within 3 minutes.")
        else:
            app.enter_pin(PIN, verify=False)
            snap(app, "step2_pin_entered")
            emit("STEP 2: PIN entered -> Verify")
            app.tap_id("verify", "Verify button")
            if not app.has_id("nav_view", 20):
                raise StepFailed(f"Home screen not reached after PIN (app said: {app.wait_message(2) or 'nothing'}).")
        app.handle_startup()
        snap(app, "step2_home_after_login")

        # Step 3: More tab
        emit("STEP 3: More")
        app.open_more()
        snap(app, "step3_more_screen")

        # Step 4: edit pencil icon -> Step 5: Edit Profile page opens
        emit("STEP 4: edit (pencil) icon")
        app.tap_id("user_edit_txt", "Edit profile pencil icon")
        app.need_id("update_profile", "Edit Profile page", 10)
        time.sleep(1)
        snap(app, "step5_edit_profile_page")

        # Step 5: tap the 'Edit Profile' button (bottom right)
        edit = app.need_id("update_profile", "Edit Profile button")
        emit(f"STEP 5: tap '{edit.text}' button")
        edit.click()
        time.sleep(1)
        app.hide_keyboard()

        # Step 6: wait 3 seconds without touching anything
        emit("STEP 6: wait 3 s, no changes")
        time.sleep(3)
        snap(app, "step6_edit_mode_no_changes")
        emit("   Visible: " + " | ".join(app.screen_texts(60)))

        # Step 7: tap Submit
        btn = app.wait_text(r"^\s*submit\s*$", 3) or app.need_id("update_profile", "Submit button")
        emit(f"STEP 7: tap '{btn.text}' without changing any value")
        t_submit = int(time.time() * 1000)
        btn.click()
        msg = app.wait_message(6)
        emit(f"   💬 App message: {msg or '(none)'}")
        snap(app, "step7_after_submit")
        time.sleep(4)
        snap(app, "step7_after_submit_4s")

        tele.stop_capture("FAILED", "SMS sent on unchanged profile submit")
        (OUT / "submit_time.txt").write_text(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t_submit / 1000)), "utf-8")
        after = sms_notifications()
        new_sms = [n for n in after if n["when"] and n["when"] >= t_submit - 2000]
        time.sleep(10)
        inbox = chargein_sms_since(t_submit - 2000)
        (OUT / "sms_inbox_after_submit.json").write_text(json.dumps(inbox, indent=2, ensure_ascii=False), "utf-8")
        emit(f"   📥 Charge_IN SMS in this phone's inbox since submit: {len(inbox)}")
        for s in inbox:
            emit(f"      {s['from']}: {s['body']}")
        (OUT / "sms_notifications_after.json").write_text(json.dumps(after, indent=2, ensure_ascii=False), "utf-8")
        api = json.loads((OUT / "api_calls.json").read_text("utf-8"))
        emit(f"   🌐 API calls captured (login -> submit): {api['total_api_calls_captured']}")
        for tx in api["api_transactions"]:
            emit(f"      {tx['method']} {tx['url']} -> {tx['status_code']} ({tx['duration_ms']} ms)")
        emit(f"   ✉️ New SMS notifications since submit: {len(new_sms)}")
        for n in new_sms:
            emit(f"      {n['title']}: {n['text']}")
        app.go_home()
        result = {"submit_epoch_ms": t_submit, "app_message": msg, "new_sms": new_sms, "inbox_sms": inbox,
                  "api_calls": [f"{t['method']} {t['url']} -> {t['status_code']}" for t in api["api_transactions"]]}
        (OUT / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
    except StepFailed as e:
        emit(f"STEP FAILED: {e}")
        snap(app, "FAILED")
        raise
    finally:
        driver.quit()
        emit(f"Evidence folder: {OUT}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "explore")
