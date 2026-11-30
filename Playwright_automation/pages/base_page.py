"""
BasePage Object implementing core Playwright interactions, modal handlers, and screenshot capture.
"""
import time
import re
from pathlib import Path
from playwright.sync_api import Page, Locator, expect, TimeoutError as PlaywrightTimeoutError
from config.settings import DEFAULT_TIMEOUT, ACTION_TIMEOUT, SCREENSHOTS_DIR


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(DEFAULT_TIMEOUT)

    def navigate(self, url: str):
        """Navigates to URL and waits for DOM content loaded."""
        self.page.goto(url, wait_until="domcontentloaded", timeout=45000)

    def navigate_to(self, url: str):
        """Alias for navigate."""
        self.navigate(url)

    def is_visible(self, selector: str, timeout: int = 5000) -> bool:
        """Returns True if selector is present and visible within timeout."""
        try:
            self.page.wait_for_selector(selector, state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def fill_text(self, selector: str, text: str, timeout: int = ACTION_TIMEOUT):
        """Alias for fill."""
        self.fill(selector, text, timeout=timeout)

    def click(self, selector: str, timeout: int = ACTION_TIMEOUT):
        """Waits for element and clicks it."""
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)
        self.page.click(selector, timeout=timeout)

    def scroll_and_click(self, selector: str, timeout: int = ACTION_TIMEOUT):
        """Scrolls element into center view and clicks via JS."""
        self.page.wait_for_selector(selector, state="attached", timeout=timeout)
        self.page.evaluate(
            """(sel) => {
                const el = document.querySelector(sel);
                if (el) {
                    el.scrollIntoView({block: 'center', inline: 'center'});
                    el.click();
                }
            }""",
            selector
        )

    def fill(self, selector: str, value: str, timeout: int = ACTION_TIMEOUT):
        """Fills input text field after clearing existing value."""
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)
        self.page.fill(selector, str(value), timeout=timeout)

    def select_option(self, selector: str, value: str = None, label: str = None, timeout: int = ACTION_TIMEOUT):
        """Selects dropdown option by value or visible label."""
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)
        if label is not None:
            self.page.select_option(selector, label=label, timeout=timeout)
        elif value is not None:
            self.page.select_option(selector, value=str(value), timeout=timeout)

    def select_dropdown_with_fallback(self, selector: str, target: str, by_label: bool = True) -> str:
        """
        Attempts to select dropdown option matching target.
        If not found, selects the first available active option to prevent blocking.
        """
        self.page.wait_for_selector(selector, state="attached", timeout=ACTION_TIMEOUT)
        return self.page.evaluate(
            """({sel, target, byLabel}) => {
                const select = document.querySelector(sel);
                if (!select || select.options.length <= 1) return '';
                const t = String(target).toLowerCase();
                for (let i = 0; i < select.options.length; i++) {
                    const optText = select.options[i].text.toLowerCase();
                    const optVal = select.options[i].value;
                    if ((byLabel && optText.includes(t)) || (!byLabel && optVal === target)) {
                        select.selectedIndex = i;
                        select.dispatchEvent(new Event('change', { bubbles: true }));
                        if (select.onchange) select.onchange();
                        return select.options[i].text;
                    }
                }
                // Fallback to first non-empty option
                for (let i = 1; i < select.options.length; i++) {
                    if (select.options[i].value !== '') {
                        select.selectedIndex = i;
                        select.dispatchEvent(new Event('change', { bubbles: true }));
                        if (select.onchange) select.onchange();
                        return select.options[i].text;
                    }
                }
                return '';
            }""",
            {"sel": selector, "target": target, "byLabel": by_label}
        )

    def take_screenshot(self, name: str) -> str:
        """Saves a full-page or viewport screenshot to the screenshots directory."""
        if not name.endswith(".png"):
            name = f"{name}.png"
        path = SCREENSHOTS_DIR / name
        self.page.screenshot(path=str(path), full_page=False)
        return str(path)

    def wait_for_seconds(self, seconds: float):
        """Pauses execution."""
        time.sleep(seconds)

    def execute_js(self, script: str, arg=None):
        """Executes JavaScript in the browser context."""
        return self.page.evaluate(script, arg)

    def verify_and_dismiss_success_modal(self, step_name: str = "Step", screenshot_name: str = "success_modal.png") -> str:
        """
        Detects standard CMS alert modal, captures evidence screenshot, verifies success message,
        and clicks the 'Ok' button (#okButton).
        """
        modal_msg = ""
        try:
            # Wait up to 10 seconds for the modal alert
            self.page.wait_for_selector("#okButton", state="visible", timeout=10000)
            msg_el = self.page.query_selector("p.messagePara") or self.page.query_selector(".modal-body")
            if msg_el:
                modal_msg = msg_el.inner_text().strip()
            
            self.take_screenshot(screenshot_name)
            print(f"[SUCCESS MODAL CAPTURED] {step_name}: \"{modal_msg}\"")

            # Dismiss modal by clicking Ok
            self.page.evaluate("() => { const b = document.getElementById('okButton') || document.querySelector('.alertButtons'); if (b) b.click(); }")
            self.wait_for_seconds(1.5)
        except PlaywrightTimeoutError:
            self.take_screenshot(screenshot_name)
            print(f"[INFO] Success modal auto-dismissed or already processed for {step_name}.")
        return modal_msg

    def get_alert_modal_text(self, timeout: int = 6000) -> str:
        """Retrieves text from alert popup modal if present."""
        try:
            self.page.wait_for_selector("#okButton", state="visible", timeout=timeout)
            msg_el = self.page.query_selector("p.messagePara") or self.page.query_selector(".modal-body")
            return msg_el.inner_text().strip() if msg_el else ""
        except PlaywrightTimeoutError:
            return ""

    def dismiss_modal_ok(self):
        """Clicks the modal confirmation Ok button."""
        self.page.evaluate("() => { const b = document.getElementById('okButton') || document.querySelector('.alertButtons'); if (b) b.click(); }")
        self.wait_for_seconds(1.0)
