from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
import os
from config import config


def _apply_unlock(options):
    """If the test phone keeps a screen-lock PIN, let Appium unlock it (DEVICE_UNLOCK_PIN in the node .env).
    Recommended instead: Screen lock = None on dedicated test phones."""
    pin = os.getenv("DEVICE_UNLOCK_PIN", "").strip()
    if pin.isdigit():
        options.set_capability("appium:unlockType", "pin")
        options.set_capability("appium:unlockKey", pin)
    return options


def get_android_options(app_package=None, app_activity=None, app_path=None) -> UiAutomator2Options:
    """Returns Appium UiAutomator2Options for Android automation.
    app_package/app_activity/app_path override the .env defaults (used for non-default clients);
    when app_package is given and app_path is not, the already-installed app is used (no APK install)."""
    if app_package:
        options = UiAutomator2Options()
        options.platform_name = config.ANDROID_PLATFORM_NAME
        options.automation_name = config.ANDROID_AUTOMATION_NAME
        options.device_name = config.ANDROID_DEVICE_NAME
        if config.ANDROID_PLATFORM_VERSION:
            options.platform_version = config.ANDROID_PLATFORM_VERSION
        if config.ANDROID_UDID:
            options.udid = config.ANDROID_UDID
        options.app_package = app_package
        options.app_wait_package = app_package
        options.app_wait_activity = "*"
        options.app_wait_duration = 30000
        if app_activity:
            options.app_activity = app_activity
        if app_path:
            options.app = app_path
        options.no_reset = True
        options.auto_grant_permissions = True
        options.new_command_timeout = 300
        options.uiautomator2_server_install_timeout = 120000
        options.adb_exec_timeout = 120000
        return _apply_unlock(options)
    options = UiAutomator2Options()
    options.platform_name = config.ANDROID_PLATFORM_NAME
    options.automation_name = config.ANDROID_AUTOMATION_NAME
    options.device_name = config.ANDROID_DEVICE_NAME

    if config.ANDROID_PLATFORM_VERSION:
        options.platform_version = config.ANDROID_PLATFORM_VERSION

    if config.ANDROID_UDID:
        options.udid = config.ANDROID_UDID

    # App package & launch activity
    if config.ANDROID_APP_PACKAGE:
        options.app_package = config.ANDROID_APP_PACKAGE
        options.app_wait_package = config.ANDROID_APP_PACKAGE
        options.app_wait_activity = "*"
        options.app_wait_duration = 30000

    if config.ANDROID_APP_ACTIVITY:
        options.app_activity = config.ANDROID_APP_ACTIVITY

    # If APK is provided and exists
    if config.ANDROID_APP and str(config.ANDROID_APP).strip():
        options.app = config.ANDROID_APP

    options.no_reset = True
    options.auto_grant_permissions = True
    options.ensure_webviews_have_pages = True
    options.native_web_screenshot = True
    options.new_command_timeout = 300

    # Extended timeouts for physical device
    options.uiautomator2_server_install_timeout = 120000
    options.adb_exec_timeout = 120000
    options.android_install_timeout = 120000

    return _apply_unlock(options)

def get_ios_options() -> XCUITestOptions:
    """Returns Appium XCUITestOptions for iOS automation."""
    options = XCUITestOptions()
    options.platform_name = config.IOS_PLATFORM_NAME
    options.automation_name = config.IOS_AUTOMATION_NAME
    options.device_name = config.IOS_DEVICE_NAME

    if config.IOS_PLATFORM_VERSION:
        options.platform_version = config.IOS_PLATFORM_VERSION

    if config.IOS_UDID:
        options.udid = config.IOS_UDID

    if config.IOS_BUNDLE_ID:
        options.bundle_id = config.IOS_BUNDLE_ID

    # No Mac in the lab: WebDriverAgent is started on the phone by go-ios (`ios runwda` +
    # `ios forward 8100`), so Appium must attach to it instead of trying to xcodebuild it.
    if config.IOS_WDA_URL:
        options.set_capability("appium:webDriverAgentUrl", config.IOS_WDA_URL)
        options.set_capability("appium:usePreinstalledWDA", False)

    options.no_reset = True
    options.new_command_timeout = 300
    return options
