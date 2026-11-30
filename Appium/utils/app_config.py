"""Config page (/config): product CMS + Android/iOS app settings + shared device settings, stored in .env."""
import os
import re
import subprocess
from pathlib import Path

from config.clients import PRODUCTS, DEFAULTS, cfg, reload_clients
from utils.test_data_store import write_env

URL = r"^https?://\S+$"
PKG = r"^[A-Za-z][\w]*(\.[A-Za-z_][\w]*)+$"
MOBILE = r"^\d{10}$"
PIN = r"^\d{4}$"


def product_fields(prod):
    return [
        ("CMS (web portal)", [
            (f"{prod}_CMS_URL", "CMS login URL", URL, ""),
            (f"{prod}_CMS_USER", "Username (Login ID)", None, ""),
            (f"{prod}_CMS_PASSWORD", "Password", None, "secret"),
        ]),
        ("Android app", [
            (f"{prod}_ANDROID_PACKAGE", "Package name", PKG, "e.g. com.mahendra.chargin"),
            (f"{prod}_ANDROID_ACTIVITY", "Launch activity", None, "Splash activity; blank = app default"),
            (f"{prod}_ANDROID_APP", "APK path (optional)", None, "path"),
            (f"{prod}_ANDROID_VERSION", "Version label", None, "Shown in runner and reports"),
        ]),
        ("iOS app", [
            (f"{prod}_IOS_BUNDLE", "Bundle ID", PKG, "e.g. com.chargein.techperspect"),
            (f"{prod}_IOS_IPA", "IPA path", None, "path"),
            (f"{prod}_IOS_VERSION", "Version label", None, ""),
            (f"{prod}_IOS_USER_MOBILE", "iOS test user - mobile", MOBILE, "Registered user for iOS Basic Sanity (blank = sign-up mobile)"),
            (f"{prod}_IOS_USER_PIN", "iOS test user - PIN", PIN, ""),
            (f"{prod}_IOS_SIGNUP_MOBILE", "Sign-up test mobile (iOS)", MOBILE, "Used by iOS sign-up test CI-01"),
            (f"{prod}_IOS_SIGNUP_PIN", "Sign-up test PIN (iOS)", PIN, ""),
        ]),
    ]


DEVICE_FIELDS = [
    ("ANDROID_UDID", "Android device serial (adb)", None, "Blank = first connected device"),
    ("IOS_UDID", "iPhone UDID", None, ""),
    ("WDA_BUNDLE_ID", "WebDriverAgent bundle ID", None, "Set after WebDriverAgent is signed/installed"),
    ("APPIUM_SERVER_URL", "Appium server URL", URL, ""),
    ("CMS_HEADLESS", "CMS browser: 0 = visible, 1 = hidden", r"^[01]$", ""),
]


def all_fields():
    out = []
    for prod in PRODUCTS:
        for _, fields in product_fields(prod):
            out += fields
    return out + DEVICE_FIELDS


def secret_keys():
    return {k for k, _, _, h in all_fields() if h == "secret"}


def current_values():
    return {k: cfg(k) if k in DEFAULTS or k.endswith(("_CMS_URL", "_CMS_USER", "_CMS_PASSWORD")) else os.getenv(k, "")
            for k, _, _, _ in all_fields()}


def validate(values):
    errors = {}
    for key, label, pattern, _ in all_fields():
        v = values.get(key, "")
        if v and pattern and not re.search(pattern, v):
            errors[key] = f"{label}: invalid value '{v}'"
        if v and key.endswith(("_ANDROID_APP", "_IOS_IPA")) and not Path(v).exists():
            errors[key] = f"{label}: file not found '{v}'"
    return errors


def save(values):
    clean = {}
    for key, _, _, hint in all_fields():
        if key not in values:
            continue
        v = str(values[key]).strip()
        if hint == "secret" and v == "":
            continue
        clean[key] = v
    write_env(clean, "Config page")
    reload_clients()
    try:  # go-ios helper caches these at import
        from utils import ios_device
        ios_device.UDID = os.getenv("IOS_UDID", "")
        ios_device.WDA_BUNDLE_ID = os.getenv("WDA_BUNDLE_ID", ios_device.WDA_BUNDLE_ID)
    except Exception:
        pass
    return sorted(clean)


def android_install_status(packages):
    """{package: True/False/None} - None when no Android device is connected."""
    try:
        out = subprocess.run(["adb", "devices"], capture_output=True, text=True, timeout=5).stdout
        if not any(l.endswith("\tdevice") for l in out.splitlines()):
            return {p: None for p in packages}
        res = {}
        for p in packages:
            if not p:
                continue
            r = subprocess.run(["adb", "shell", "pm", "path", p], capture_output=True, text=True, timeout=8).stdout
            res[p] = bool(r.strip())
        return res
    except Exception:
        return {p: None for p in packages}
