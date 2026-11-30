"""
ElectreeFi Android app helper built on Appium UiAutomator2.

Locators come from real UI dumps of com.electreefi.techperspect v8.9.4 (login_ui.xml, pin_ui.xml,
more_dump.xml, pin_screen_dump.xml, window_dump.xml). Screens not yet dumped use text-based lookups;
when one of those fails the runner saves the page source so the locator can be pinned down.
"""
import html
import re
import subprocess
import time
from pathlib import Path

from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, WebDriverException

from config import config

PKG = config.ANDROID_APP_PACKAGE or "com.electreefi.techperspect"


class StepFailed(Exception):
    pass


class Blocked(Exception):
    """Test cannot run: missing test data or environment, not a product defect."""


def _uia_regex(pattern):
    """UiSelector *Matches() needs a full-string match and takes backslashes as-is (verified on device),
    so wrap the pattern for 'search' semantics and only escape double quotes."""
    return "(?is).*(?:" + pattern.replace('"', '\\"') + ").*"


def _uia_text(pattern):
    """UiSelector for a case-insensitive regex search on the element text."""
    return f'new UiSelector().textMatches("{_uia_regex(pattern)}")'


class EFAndroid:
    def __init__(self, driver, device_id, emit, pkg=None):
        self.d = driver
        self.pkg = pkg or PKG
        self.dev = device_id
        self.emit = emit
        self.d.implicitly_wait(0)

    # ------------------------------------------------------------ primitives
    def adb(self, *args, timeout=20):
        return subprocess.run(["adb", "-s", self.dev, *args], capture_output=True, text=True,
                              timeout=timeout, check=False).stdout or ""

    def rid(self, name):
        return name if ":" in name else f"{self.pkg}:id/{name}"

    def _first(self, by, value):
        try:
            els = self.d.find_elements(by, value)
        except WebDriverException:
            return None
        for e in els:
            try:
                if e.is_displayed():
                    return e
            except StaleElementReferenceException:
                continue
        return None

    def wait_id(self, name, timeout=10):
        return self._wait(AppiumBy.ID, self.rid(name), timeout)

    def wait_text(self, pattern, timeout=10):
        return self._wait(AppiumBy.ANDROID_UIAUTOMATOR, _uia_text(pattern), timeout)

    def wait_desc(self, pattern, timeout=10):
        return self._wait(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().descriptionMatches("{_uia_regex(pattern)}")', timeout)

    def _wait(self, by, value, timeout):
        deadline = time.time() + timeout
        while True:
            el = self._first(by, value)
            if el is not None or time.time() >= deadline:
                return el
            time.sleep(0.4)

    def has_id(self, name, timeout=0.0):
        return self.wait_id(name, timeout) is not None

    def has_text(self, pattern, timeout=0.0):
        return self.wait_text(pattern, timeout) is not None

    def need_id(self, name, what, timeout=10):
        el = self.wait_id(name, timeout)
        if el is None:
            raise StepFailed(f"{what} not found (id '{name}').")
        return el

    def need_text(self, pattern, what, timeout=10):
        el = self.wait_text(pattern, timeout)
        if el is None:
            raise StepFailed(f"{what} not found (text /{pattern}/).")
        return el

    def tap_id(self, name, what=None, timeout=10):
        self.need_id(name, what or name, timeout).click()
        time.sleep(0.6)

    def tap_text(self, pattern, what=None, timeout=10):
        self.need_text(pattern, what or pattern, timeout).click()
        time.sleep(0.6)

    def type_into(self, el, text):
        el.click()
        el.clear()
        if text:
            el.send_keys(text)
        time.sleep(0.3)

    def hide_keyboard(self):
        try:
            if self.d.is_keyboard_shown():
                self.d.hide_keyboard()
        except WebDriverException:
            pass

    def back(self):
        self.d.back()
        time.sleep(0.8)

    def activity(self):
        try:
            return self.d.current_activity or ""
        except WebDriverException:
            return ""

    def edit_texts(self):
        return [e for e in self.d.find_elements(AppiumBy.CLASS_NAME, "android.widget.EditText") if e.is_displayed()]

    def screen_texts(self, limit=25):
        out = []
        for e in self.d.find_elements(AppiumBy.XPATH, "//*[@text!='' or @content-desc!='']")[:200]:
            try:
                t = (e.text or e.get_attribute("content-desc") or "").strip()
            except WebDriverException:
                continue
            if t and t not in out:
                out.append(t[:40])
        return out[:limit]

    # ------------------------------------------------------------ messages
    def wait_toast(self, timeout=6):
        """Returns the text of the next Android toast, or '' if none appears."""
        # Toasts vanish quickly: element handles go stale before .text can be read (seen on device),
        # so read the toast text from one page-source snapshot instead.
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                m = re.search(r'<android\.widget\.Toast\b[^>]*?\btext="([^"]+)"', self.d.page_source)
                if m:
                    return html.unescape(m.group(1)).strip()
            except WebDriverException:
                pass
            time.sleep(0.2)
        return ""

    def wait_message(self, timeout=6):
        """Toast, or in-app error/dialog text (EditText error, Snackbar, alert dialog)."""
        deadline = time.time() + timeout
        while time.time() < deadline:
            toast = self.wait_toast(0.6)
            if toast:
                return toast
            for loc in ("snackbar_text", "android:id/message", "alertMessage", "textinput_error"):
                el = self._first(AppiumBy.ID, self.rid(loc))
                if el is not None and el.text:
                    return el.text.strip()
        return ""

    def expect_message(self, expected, timeout=6, action=None):
        """Assert a toast/message containing `expected` (case-insensitive) appears."""
        msg = self.wait_message(timeout)
        if not msg:
            raise StepFailed(f"Expected message '{expected}' but no toast/message appeared"
                             + (f" after {action}" if action else "") + ".")
        if expected.lower().rstrip(".") not in msg.lower():
            raise StepFailed(f"Expected message '{expected}' but app showed '{msg}'.")
        self.emit(f"   💬 [MESSAGE] '{msg}' ✓")
        return msg

    # ------------------------------------------------------------ app state
    def launch(self):
        self.d.activate_app(self.pkg)
        time.sleep(2)
        self.handle_startup()

    def restart(self):
        try:
            self.d.terminate_app(self.pkg)
        except WebDriverException:
            pass
        time.sleep(0.8)
        self.launch()

    def clear_data(self):
        self.emit("   🧹 [RESET] Clearing app data (pm clear)")
        self.adb("shell", "pm", "clear", self.pkg)
        time.sleep(1)

    def handle_permission_dialogs(self, allow=True, rounds=4):
        ids = (["com.android.permissioncontroller:id/permission_allow_foreground_only_button",
                "com.android.permissioncontroller:id/permission_allow_button",
                "com.android.permissioncontroller:id/permission_allow_one_time_button"] if allow else
               ["com.android.permissioncontroller:id/permission_deny_button",
                "com.android.permissioncontroller:id/permission_deny_and_dont_ask_again_button"])
        handled = 0
        for _ in range(rounds):
            btn = next((b for b in (self._first(AppiumBy.ID, i) for i in ids) if b is not None), None)
            if btn is None:
                time.sleep(0.8)
                btn = next((b for b in (self._first(AppiumBy.ID, i) for i in ids) if b is not None), None)
                if btn is None:
                    break
            self.emit(f"   🔔 [PERMISSION] {'Allow' if allow else 'Deny'}: {btn.text}")
            btn.click()
            handled += 1
            time.sleep(1)
        return handled

    def handle_startup(self, allow_permissions=True):
        """Language screen, onboarding slides, permission prompts, phone-number hint, wallet popup."""
        for _ in range(6):
            if allow_permissions:
                self.handle_permission_dialogs(True, rounds=2)
            if self.has_id("skip"):
                self.emit("   ⏭️ [ONBOARDING] Skip")
                self.tap_id("skip")
                continue
            if self.has_text("select (application |app )?language|choose language", 0.5) and self.has_text("^submit$"):
                self.emit("   🌐 [LANGUAGE] Submit (English)")
                self.wait_text("^english$", 1) and self.wait_text("^english$", 1).click()
                self.tap_text("^submit$")
                continue
            if "PhoneNumberHint" in self.activity() or self.has_text("none of the above", 0.3):
                self.emit("   ✖️ [PHONE HINT] Dismissing Google phone-number picker")
                el = self.wait_text("none of the above", 0.5)
                el.click() if el else self.back()
                continue
            if self.has_id("may_be_later_btn"):
                self.emit("   💡 [POPUP] Wallet 'May be later'")
                self.tap_id("may_be_later_btn")
                continue
            break

    def is_logged_in(self):
        return self.has_id("nav_view", 2)

    def on_login_screen(self):
        return self.has_id("loginID_edtxt", 2)

    # ------------------------------------------------------------ flows
    def ensure_logged_out(self):
        self.handle_startup()
        if self.on_login_screen():
            return
        if self.is_logged_in():
            self.logout()
            return
        # unknown screen (e.g. deep inside a flow) - restart the app once
        self.restart()
        if self.is_logged_in():
            self.logout()
        if not self.on_login_screen():
            raise StepFailed(f"Could not reach the Login screen (activity {self.activity()}).")

    def logout(self):
        self.emit("   🚪 [LOGOUT] More -> Logout -> Ok")
        self.open_more()
        self.tap_id("logout_ly", "Logout button")
        self.tap_id("okay", "Logout confirmation 'Ok'")
        if not self.on_login_screen():
            self.handle_startup()
            if not self.on_login_screen():
                raise StepFailed("Logout did not return to the Login screen.")

    def enter_mobile_and_login(self, mobile):
        field = self.need_id("loginID_edtxt", "Mobile number field")
        self.type_into(field, mobile)
        self.hide_keyboard()
        self.emit(f"   ⌨️ [MOBILE] {mobile or '<blank>'} -> Login")
        self.tap_id("login_btn", "Login button")

    def on_pin_screen(self, timeout=8):
        return self.has_id("edt_1Txt", timeout)

    def enter_pin(self, pin, verify=True):
        """ElectreeFi: four one-digit boxes edt_1Txt..edt_4Txt. Charge_IN: one masked field edt_1Txt."""
        if not self.has_id("edt_2Txt", 1):
            box = self.need_id("edt_1Txt", "PIN field")
            box.click()
            box.clear()
            if pin:
                box.send_keys(pin)
        else:
            for i in range(4):
                box = self.need_id(f"edt_{i + 1}Txt", f"PIN box {i + 1}")
                box.click()
                box.clear()
                if i < len(pin):
                    box.send_keys(pin[i])
        self.hide_keyboard()
        if verify:
            self.tap_id("verify", "Verify button")

    def login(self, mobile, pin):
        self.ensure_logged_out()
        self.enter_mobile_and_login(mobile)
        if not self.on_pin_screen(10):
            msg = self.wait_message(3)
            raise StepFailed(f"PIN screen did not open after Login{f' (app said: {msg})' if msg else ''}.")
        self.emit("   🔐 [PIN] Entering PIN -> Verify")
        self.enter_pin(pin)
        if not self.has_id("nav_view", 15):
            msg = self.wait_message(2)
            raise StepFailed(f"Home screen not reached after PIN{f' (app said: {msg})' if msg else ''}.")
        self.handle_startup()
        self.emit("   ✅ [LOGIN] Home screen reached")

    def ensure_logged_in(self, mobile, pin):
        self.handle_startup()
        if self.is_logged_in():
            shown = self.profile_mobile()
            if shown and shown != mobile:
                self.logout()
            else:
                self.go_home()
                return
        self.login(mobile, pin)

    def go_home(self):
        for _ in range(4):
            if self.has_id("navigation_home", 1):
                self.d.find_element(AppiumBy.ID, self.rid("navigation_home")).click()
                time.sleep(0.8)
                self.handle_startup()
                return
            self.back()
        self.restart()

    def open_more(self):
        if not self.has_id("menu", 2):
            self.go_home()
        self.tap_id("menu", "More tab")
        self.need_id("user_name_txt", "More screen (user name)", 8)

    def profile_name(self):
        self.open_more()
        return self.need_id("user_name_txt", "User name").text.strip()

    def profile_mobile(self):
        try:
            self.open_more()
            return self.need_id("user_mobile_txt", "User mobile", 4).text.strip()
        except StepFailed:
            return ""

    def open_menu_item(self, label):
        """Open an entry from the More menu list, scrolling if needed."""
        self.open_more()
        el = self.wait_text(f"^\\s*{label}\\s*$", 2)
        if el is None:
            try:
                el = self.d.find_element(
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView({_uia_text(label)})')
            except NoSuchElementException:
                el = None
        if el is None:
            raise StepFailed(f"Menu item '{label}' not found in More menu. Visible: {', '.join(self.screen_texts(15))}")
        self.emit(f"   👆 [MENU] {label}")
        el.click()
        time.sleep(1.2)

    # ------------------------------------------------------------ evidence
    def screenshot(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            return self.d.get_screenshot_as_file(str(path))
        except WebDriverException:
            return False

    def dump(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.write_text(self.d.page_source, encoding="utf-8")
        except WebDriverException:
            pass


def contains(haystack, needle):
    return re.search(re.escape(needle), haystack or "", re.I) is not None
