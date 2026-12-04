import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
DEFAULT_IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))

# Android Defaults
ANDROID_PLATFORM_NAME = "Android"
ANDROID_AUTOMATION_NAME = "UiAutomator2"
ANDROID_DEVICE_NAME = os.getenv("ANDROID_DEVICE_NAME", "Android_Device")
ANDROID_PLATFORM_VERSION = os.getenv("ANDROID_PLATFORM_VERSION", "")
ANDROID_UDID = os.getenv("ANDROID_UDID", "")

# App configuration: Can either be an APK path or installed app package/activity
DEFAULT_APK_PATH = BASE_DIR / "apps" / "app-release.apk"
ANDROID_APP = os.getenv("ANDROID_APP", str(DEFAULT_APK_PATH) if DEFAULT_APK_PATH.exists() else "")

# Fallback: Default to Android Settings app if no custom APK is provided
ANDROID_APP_PACKAGE = os.getenv("ANDROID_APP_PACKAGE", "com.android.settings")
ANDROID_APP_ACTIVITY = os.getenv("ANDROID_APP_ACTIVITY", ".Settings")

# iOS Defaults
IOS_PLATFORM_NAME = "iOS"
IOS_AUTOMATION_NAME = "XCUITest"
IOS_DEVICE_NAME = os.getenv("IOS_DEVICE_NAME", "iPhone 15")
IOS_PLATFORM_VERSION = os.getenv("IOS_PLATFORM_VERSION", "17.0")
IOS_UDID = os.getenv("IOS_UDID", "")
IOS_BUNDLE_ID = os.getenv("IOS_BUNDLE_ID", "com.chargein.mahindra")   # Charge_iN (Mahindra) iOS app
# WebDriverAgent already running on the device (go-ios). Empty = let Appium manage WDA (needs Xcode/Mac).
IOS_WDA_URL = os.getenv("IOS_WDA_URL", f"http://127.0.0.1:{os.getenv('WDA_PORT', '8100')}")
