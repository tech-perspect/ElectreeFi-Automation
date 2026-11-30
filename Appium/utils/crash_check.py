"""Detect app crashes / ANRs for the app under test from logcat and on-screen system dialogs."""
import re

from appium.webdriver.common.appiumby import AppiumBy


def scan_logcat(text, pkg):
    """Return a list of {'kind', 'summary', 'detail'} for crashes of `pkg` found in a logcat dump."""
    found = []
    lines = (text or "").splitlines()
    for i, line in enumerate(lines):
        if "FATAL EXCEPTION" in line:
            block = lines[i:i + 40]
            if any(f"Process: {pkg}" in b for b in block[:4]):
                exc = next((re.sub(r"^.*?AndroidRuntime:\s*", "", b) for b in block[2:8]
                            if re.search(r"(Exception|Error)\b", b)), "unknown exception")
                found.append({"kind": "CRASH", "summary": exc.strip()[:220],
                              "detail": "\n".join(re.sub(r"^.*?AndroidRuntime:\s*", "", b) for b in block)})
        elif re.search(rf"ANR in {re.escape(pkg)}\b", line):
            block = lines[i:i + 12]
            reason = next((b.split("Reason:", 1)[1].strip() for b in block if "Reason:" in b), "no reason logged")
            found.append({"kind": "ANR", "summary": f"App not responding: {reason[:200]}", "detail": "\n".join(block)})
        elif ">>> " + pkg + " <<<" in line:
            found.append({"kind": "NATIVE CRASH", "summary": "Native crash (tombstone)", "detail": "\n".join(lines[max(0, i - 3):i + 25])})
    return found


def dismiss_crash_dialog(driver):
    """If Android shows 'X keeps stopping' / 'isn't responding', record the text and close it."""
    try:
        els = driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR,
                                   'new UiSelector().textMatches("(?is).*(keeps stopping|has stopped|isn.t responding|not responding).*")')
        if not els:
            return ""
        msg = els[0].text
        for label in ("Close app", "Close", "OK", "Wait"):
            btn = driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{label}")')
            if btn:
                btn[0].click()
                break
        return msg
    except Exception:
        return ""
