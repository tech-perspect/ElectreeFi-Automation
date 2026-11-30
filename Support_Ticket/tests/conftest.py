"""
Pytest Fixtures and Global Configuration for Support Ticketing Automation.
Configures Playwright browser contexts, authentication lifecycle,
and automatic screenshot captures upon test failure.
"""
import os
import sys
import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright, Page, BrowserContext

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config.settings import CHROMIUM_ARGS, VIEWPORT, SCREENSHOTS_DIR, DEFAULT_HEADLESS
from config.portal_config import PORTAL, ROUTES
from pages.login_page import LoginPage


def pytest_addoption(parser):
    """Adds CLI flags for visible browser mode."""
    parser.addoption("--visible", action="store_true", default=False, help="Run in headed/visible browser mode")
    parser.addoption("--headless", action="store_true", default=False, help="Force headless execution")


@pytest.fixture(scope="session")
def is_headless(pytestconfig) -> bool:
    if pytestconfig.getoption("--visible"):
        return False
    if pytestconfig.getoption("--headless"):
        return True
    return DEFAULT_HEADLESS


@pytest.fixture(scope="function")
def browser_context(is_headless: bool):
    """Initializes Playwright Chromium engine with isolated context."""
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=is_headless,
            args=CHROMIUM_ARGS
        )
        context = browser.new_context(
            viewport=VIEWPORT,
            ignore_https_errors=True
        )
        yield context
        context.close()
        browser.close()


@pytest.fixture(scope="function")
def page(browser_context: BrowserContext) -> Page:
    """Creates a new page with standard default timeout."""
    p = browser_context.new_page()
    p.set_default_timeout(30000)
    return p


@pytest.fixture(scope="function")
def authenticated_page(page: Page) -> Page:
    """Logs into Mahindra ChargeIN CMS and yields the authenticated session."""
    login_pg = LoginPage(page)
    login_pg.login(
        login_url=ROUTES["LOGIN"],
        username=PORTAL["username"],
        password=PORTAL["password"],
        client_name=PORTAL["name"]
    )
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Automatically captures failure screenshot when an assertion fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page_instance = item.funcargs.get("page") or item.funcargs.get("authenticated_page")
        if page_instance:
            try:
                screenshot_name = f"FAILED_{item.name}.png"
                filepath = SCREENSHOTS_DIR / screenshot_name
                page_instance.screenshot(path=str(filepath))
                print(f"\n[FAILURE CAPTURE] Screenshot saved: {filepath}")
            except Exception as e:
                print(f"[WARN] Could not capture failure screenshot: {e}")
