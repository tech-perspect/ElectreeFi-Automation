"""
Global Test Settings, Timeouts, and Browser Configuration for Playwright.
"""
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCREENSHOTS_DIR = ROOT_DIR / "screenshots"
REPORTS_DIR = ROOT_DIR / "reports"

SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# Timeouts in milliseconds
DEFAULT_TIMEOUT = 30000        # 30s
NAVIGATION_TIMEOUT = 45000     # 45s
ACTION_TIMEOUT = 15000         # 15s

# Standard Desktop Browser Viewport
VIEWPORT = {"width": 1920, "height": 1080}

# Chromium Launch Arguments
CHROMIUM_ARGS = [
    "--start-maximized",
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--disable-notifications",
    "--disable-save-password-bubble",
    "--disable-search-engine-choice-screen",
    "--disable-features=PasswordCheck,PasswordLeakDetection,AutofillServerCommunication",
]

DEFAULT_BROWSER = "chromium"
DEFAULT_HEADLESS = False  # Set to False by default for visible browser runs on desktop
