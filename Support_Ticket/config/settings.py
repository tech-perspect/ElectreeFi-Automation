"""
Global Test Settings, Timeouts, and Browser Configuration for Support Ticket Automation.
"""
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCREENSHOTS_DIR = ROOT_DIR / "screenshots"
REPORTS_DIR = ROOT_DIR / "reports"

SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# Standard Timeouts (in milliseconds)
DEFAULT_TIMEOUT = 30000        # 30 seconds
NAVIGATION_TIMEOUT = 45000     # 45 seconds
ACTION_TIMEOUT = 15000         # 15 seconds

# Desktop Browser Viewport
VIEWPORT = {"width": 1920, "height": 1080}

# Chromium Launch Flags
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
DEFAULT_HEADLESS = False  # Default to visible browser for desktop testing
