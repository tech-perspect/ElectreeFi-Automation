"""
Base Page Object containing resilient wrappers, explicit auto-waits,
and diagnostic utilities for Playwright automation.
"""
import time
from pathlib import Path
from playwright.sync_api import Page, Locator, TimeoutError as PlaywrightTimeoutError
from config.settings import DEFAULT_TIMEOUT, ACTION_TIMEOUT, SCREENSHOTS_DIR


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str):
        """Navigates to URL and waits for DOM to load."""
        print(f"[NAVIGATE] Loading: {url}")
        self.page.goto(url, wait_until="domcontentloaded", timeout=DEFAULT_TIMEOUT)

    def wait_for_seconds(self, seconds: float):
        """Standard explicit pause for animations / server AJAX responses."""
        time.sleep(seconds)

    def take_screenshot(self, name: str) -> str:
        """Captures diagnostic screenshot and saves to screenshots directory."""
        clean_name = name if name.endswith(".png") else f"{name}.png"
        filepath = SCREENSHOTS_DIR / clean_name
        self.page.screenshot(path=str(filepath), full_page=False)
        print(f"[SCREENSHOT] Saved: {filepath}")
        return str(filepath)

    def scroll_and_click(self, selector: str, timeout: int = ACTION_TIMEOUT):
        """Scrolls element into view and performs click with fallback to JavaScript."""
        try:
            loc = self.page.locator(selector).first
            loc.wait_for(state="visible", timeout=timeout)
            loc.scroll_into_view_if_needed()
            loc.click(timeout=timeout)
        except Exception:
            # Fallback to JavaScript execution if obscured by headers or backdrop
            print(f"[FALLBACK] Using JavaScript click on '{selector}'")
            self.page.evaluate(
                f"""() => {{
                    const el = document.querySelector('{selector}');
                    if (el) {{
                        el.scrollIntoView({{block: 'center'}});
                        el.click();
                    }}
                }}"""
            )

    def fill(self, selector: str, value: str, timeout: int = ACTION_TIMEOUT):
        """Clears field and fills value with native input dispatch."""
        loc = self.page.locator(selector).first
        loc.wait_for(state="visible", timeout=timeout)
        loc.fill(value)

    def get_text(self, selector: str, timeout: int = ACTION_TIMEOUT) -> str:
        """Retrieves trimmed inner text of element."""
        try:
            loc = self.page.locator(selector).first
            loc.wait_for(state="attached", timeout=timeout)
            return loc.inner_text().strip()
        except PlaywrightTimeoutError:
            return ""

    def is_visible(self, selector: str, timeout: int = 5000) -> bool:
        """Checks if element is visible within specified timeout."""
        try:
            return self.page.locator(selector).first.is_visible(timeout=timeout)
        except Exception:
            return False

    def select_dropdown_by_label(self, selector: str, label: str):
        """Selects option from HTML select by visible label."""
        loc = self.page.locator(selector).first
        loc.wait_for(state="visible", timeout=ACTION_TIMEOUT)
        loc.select_option(label=label)
