"""
Reproduce on iOS: Charge_IN - Edit Profile -> Edit Profile button -> Submit WITHOUT changes sends an SMS.

    venv\\Scripts\\python.exe scripts\\repro_edit_profile_sms_ios.py explore   # open More / Edit Profile, dump labels
    venv\\Scripts\\python.exe scripts\\repro_edit_profile_sms_ios.py repro     # full tester steps 1-7 with evidence

Needs WebDriverAgent running (utils.ios_device.ensure_wda). API calls are captured with mitmproxy when the
iPhone's Wi-Fi proxy points at this PC (port CAPTURE_PROXY_PORT); without it the run still records screens.
Evidence: reports\\bug_repro\\edit_profile_sms_ios\\<timestamp>\\
"""
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from utils import ios_device  # noqa: E402
from utils.api_capture import ApiCapture, pc_lan_ip  # noqa: E402
from utils.ef_ios import IOSApp, P_label, P_regex, StepFailed  # noqa: E402
from utils.wda_client import WDASession  # noqa: E402

BUNDLE = os.getenv("CHARGEIN_IOS_BUNDLE", "com.chargein.techperspect")
MOBILE = os.getenv("CHARGEIN_IOS_USER_MOBILE") or os.getenv("CIA_USER_MOBILE", "")
PIN = os.getenv("CHARGEIN_IOS_USER_PIN") or os.getenv("CIA_USER_PIN", "")

OUT = ROOT / "reports" / "bug_repro" / "edit_profile_sms_ios" / time.strftime("%Y%m%d_%H%M%S")
OUT.mkdir(parents=True, exist_ok=True)
n = {"i": 0}


def emit(msg):
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(OUT / "run.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def find_banner_frames(frames, band=0.16, threshold=18.0):
    """Frames whose top band (where iOS shows notification banners) differs clearly from the first frame."""
    from PIL import Image, ImageChops, ImageStat
    if len(frames) < 2:
        return []

    def top(p):
        im = Image.open(p).convert("L")
        w, h = im.size
        return im.crop((0, int(h * 0.03), w, int(h * band))).resize((200, 40))

    base = top(frames[0])
    hits = []
    for f in frames[1:]:
        diff = ImageStat.Stat(ImageChops.difference(base, top(f))).mean[0]
        if diff > threshold:
            hits.append(f)
    return hits


def main(mode):
    emit(f"Mode={mode} bundle={BUNDLE} out={OUT}")
    if not ios_device.ensure_wda():
        raise SystemExit("WebDriverAgent is not running - see reports\\ios_logs\\wda.log")
    cap = ApiCapture(OUT / "api_capture.jsonl")
    if mode == "repro":
        emit(f"API capture: mitmproxy on {pc_lan_ip()}:{os.getenv('CAPTURE_PROXY_PORT', '8080')} "
             f"-> {'started' if cap.start() else 'FAILED to start'}")
    s = WDASession(BUNDLE)

    def snap(name):
        n["i"] += 1
        base = OUT / f"{n['i']:02d}_{name}"
        s.screenshot(base.with_suffix(".png"))
        base.with_suffix(".xml").write_text(s.source(), encoding="utf-8")
        emit(f"   📸 {base.name}.png")

    app = IOSApp(s, BUNDLE, emit, snap)
    try:
        app.handle_alerts()
        app.dismiss_popups()
        if mode == "explore":
            if not app.is_logged_in():
                snap("login_screen")
                emit("Visible: " + " | ".join(app.labels(40)))
                return
            app.go_home()
            app.tab("More")
            snap("more")
            emit("More: " + " | ".join(app.labels(50)))
            return

        # ---------------- tester steps 1-7 ----------------
        if app.is_logged_in():  # start from a fresh login, as the tester does
            app.tab("More")
            # 'Logout' is an unlabelled button; its text is reported visible=false, so tap the text's position
            txt = s.find_all("type == 'XCUIElementTypeStaticText' AND label ==[c] 'Logout'")
            if not txt:
                raise StepFailed("'Logout' not found on More.")
            r = s.rect(txt[0])
            s.tap_xy(r["x"] + r["width"] // 2, r["y"] + r["height"] // 2)
            time.sleep(1.5)
            snap("logout_confirm")
            yes = app.find(P_regex("^(yes|ok|okay|logout|log out)$", "Button"), 5)
            if yes is not None:
                s.click(yes)
            if app.find(P_regex("mobile|login"), 12) is None:
                raise StepFailed("Logout did not return to the Login screen.")
            emit("   🚪 logged out")
        emit(f"STEP 1-2: login {MOBILE} + PIN")
        app.login(MOBILE, PIN)
        snap("step2_home_after_login")

        emit("STEP 3: More")
        app.tab("More")
        snap("step3_more")

        emit("STEP 4: edit (pencil) icon")
        # the pencil icon on the profile card is exposed as Button 'ResetPassword' in Charge_IN iOS 1.0.7
        edit_icon = app.find("type == 'XCUIElementTypeButton' AND name == 'ResetPassword'", 4) \
            or app.find(P_regex("edit", "Button"), 2)
        if edit_icon is None:
            raise StepFailed("Edit (pencil) icon not found on More. Visible: " + ", ".join(app.labels(40)))
        s.click(edit_icon)
        time.sleep(2)
        if app.find(P_label("Edit Profile"), 8) is None:
            raise StepFailed("Edit Profile page did not open. Visible: " + ", ".join(app.labels(40)))
        snap("step4_edit_profile_page")
        emit("   Visible: " + " | ".join(app.labels(50)))

        emit("STEP 5: tap 'Edit Profile' button")
        btns = [b for b in s.find_all("type == 'XCUIElementTypeButton' AND label ==[c] 'Edit Profile'") if s.is_visible(b)]
        if not btns:
            raise StepFailed("'Edit Profile' button not found. Visible: " + ", ".join(app.labels(40)))
        s.click(btns[-1])
        time.sleep(1)
        s.hide_keyboard()

        emit("STEP 6: wait 3 s, no changes")
        time.sleep(3)
        snap("step6_edit_mode_no_changes")
        emit("   Visible: " + " | ".join(app.labels(50)))

        emit("STEP 7: tap Submit")
        sub = app.find(P_regex("^submit$", "Button"), 5)
        if sub is None:
            raise StepFailed("'Submit' button not found. Visible: " + ", ".join(app.labels(40)))
        before = app.labels(60)
        t_submit = time.strftime("%Y-%m-%d %H:%M:%S")
        s.click(sub)
        (OUT / "submit_time.txt").write_text(t_submit, encoding="utf-8")
        # The SIM of 8824444866 is in this iPhone: the SMS shows as a banner at the top. Burst screenshots
        # for ~45 s and keep the frames whose top band differs from the first one (banner visible).
        burst = OUT / "burst_after_submit"
        burst.mkdir(exist_ok=True)
        emit("   📸 burst screenshots for 45 s to catch the SMS banner...")
        start = time.time()
        frames = []
        while time.time() - start < 45:
            f = burst / f"t+{time.time() - start:05.1f}s.png"
            if s.screenshot(f):
                frames.append(f)
        banner = find_banner_frames(frames)
        emit(f"   🔔 frames with a banner at the top: {len(banner)}" + (f" (first {banner[0].name})" if banner else ""))
        if banner:
            import shutil
            shutil.copy2(banner[0], OUT / "step7_sms_banner.png")
            shutil.copy2(banner[min(len(banner) - 1, 2)], OUT / "step7_sms_banner_2.png")
        snap("step7_after_submit")
    except StepFailed as e:
        emit(f"STEP FAILED: {e}")
        snap("FAILED")
        raise
    finally:
        s.close()
        if mode == "repro":
            time.sleep(2)
            cap.stop()
            recs = cap.records()
            emit(f"   🌐 API calls captured via proxy: {len(recs)}")
            for r in recs:
                emit(f"      {r['ts']} {r['method']} {r['url']} -> {r['status']} ({r['duration_ms']} ms)")
        emit(f"Evidence folder: {OUT}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "explore")
