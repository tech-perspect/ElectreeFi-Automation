"""
Pytest Fixtures and Global Configuration for Playwright Automation.
Supports multi-client parameterization (VIDA, ElectreeFi, Mahindra),
dynamic station IDs, headed/headless switching, and automatic failure screenshots.
"""
import os
import sys
import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config.clients import get_client_config, DEFAULT_CLIENT
from config.settings import CHROMIUM_ARGS, VIEWPORT, SCREENSHOTS_DIR
from pages.login_page import LoginPage


def pytest_addoption(parser):
    """Adds custom command-line flags to pytest."""
    parser.addoption("--client", action="store", default=DEFAULT_CLIENT, help="Target portal client (vida, chargein, electreefi)")
    parser.addoption("--station-ids", action="store", default="", help="Comma-separated station IDs for deletion tests")
    parser.addoption("--visible", action="store_true", default=False, help="Run browser in visible (headed) mode")
    parser.addoption("--headed", action="store_true", default=False, help="Alias for running browser in headed mode")


@pytest.fixture(scope="session")
def client_key(pytestconfig) -> str:
    return pytestconfig.getoption("--client") or os.environ.get("TARGET_CLIENT", DEFAULT_CLIENT)


@pytest.fixture(scope="session")
def client_config(client_key: str) -> dict:
    return get_client_config(client_key)


@pytest.fixture(scope="session")
def station_ids(pytestconfig) -> str:
    return pytestconfig.getoption("--station-ids") or os.environ.get("STATION_IDS", "")


@pytest.fixture(scope="session")
def is_headless(pytestconfig) -> bool:
    # If pytest was invoked with --headed or --visible, headless is False
    if pytestconfig.getoption("--visible") or pytestconfig.getoption("--headed"):
        return False
    env_headless = os.environ.get("HEADLESS", "true").lower()
    return env_headless in ["true", "1", "yes"]


@pytest.fixture(scope="function")
def browser_context(is_headless: bool):
    """Launches Playwright Google Chrome browser and creates a clean context."""
    mode_str = "Headless" if is_headless else "Visible (Headed)"
    print(f"\n[BROWSER] Launching Google Chrome in {mode_str} mode...")
    with sync_playwright() as p:
        launch_kwargs = {
            "headless": is_headless,
            "args": CHROMIUM_ARGS,
        }
        try:
            browser = p.chromium.launch(channel="chrome", **launch_kwargs)
            print("[BROWSER] Official Google Chrome browser launched successfully.")
        except Exception as e:
            print(f"[BROWSER WARN] Google Chrome channel launch failed ({e}), falling back to bundled Chromium.")
            browser = p.chromium.launch(**launch_kwargs)

        context = browser.new_context(
            viewport=VIEWPORT,
            ignore_https_errors=True,
            no_viewport=False
        )
        yield context
        context.close()
        browser.close()


@pytest.fixture(scope="function")
def page(browser_context: BrowserContext) -> Page:
    """Creates a new page in the browser context with default timeout."""
    page = browser_context.new_page()
    page.set_default_timeout(30000)
    return page


@pytest.fixture(scope="function")
def authenticated_page(page: Page, client_config: dict) -> Page:
    """Logs into the target CMS portal and returns the authenticated page."""
    login_pg = LoginPage(page)
    login_pg.login(
        login_url=client_config["login_url"],
        username=client_config["username"],
        password=client_config["password"],
        client_name=client_config["name"]
    )
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captures screenshot upon test failure."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page") or item.funcargs.get("authenticated_page")
        if page:
            test_name = item.name.replace(" ", "_").replace(":", "_").replace("/", "_")
            fail_path = SCREENSHOTS_DIR / f"FAILURE_{test_name}.png"
            try:
                page.screenshot(path=str(fail_path))
                print(f"\n[FAILURE SCREENSHOT SAVED] -> {fail_path}")
            except Exception as e:
                print(f"\n[WARN] Failed to capture failure screenshot: {e}")
