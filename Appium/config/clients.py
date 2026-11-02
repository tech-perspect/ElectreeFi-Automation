"""
Client (product x platform) registry for the App Runner. Everything comes from .env and is edited on the
runner's Config page (/config); call reload_clients() after .env changes - CLIENTS is updated in place.

  ElectreeFi  (own product)      -> electreefi (Android), electreefi_ios (iOS)
  Charge_IN   (Mahindra, client) -> chargein_android (Android), chargein (iOS)
"""
import os

from config import config  # noqa: F401  (loads .env)

PRODUCTS = {
    "ELECTREEFI": {"label": "ElectreeFi", "note": "Own product", "clients": {"android": "electreefi", "ios": "electreefi_ios"}},
    "CHARGEIN": {"label": "Charge_IN", "note": "Mahindra - client", "clients": {"android": "chargein_android", "ios": "chargein"}},
}

# Defaults used only when a key is missing from .env (older .env files keep working)
DEFAULTS = {
    "ELECTREEFI_ANDROID_PACKAGE": os.getenv("ANDROID_APP_PACKAGE", "com.electreefi.techperspect"),
    "ELECTREEFI_ANDROID_ACTIVITY": os.getenv("ANDROID_APP_ACTIVITY", "com.electreefi.techperspect.ui.splash.SplashScreenActivity"),
    "ELECTREEFI_ANDROID_APP": os.getenv("ANDROID_APP", ""),
    "ELECTREEFI_ANDROID_VERSION": "8.9.4 (Build 124)",
    "ELECTREEFI_IOS_BUNDLE": "",
    "ELECTREEFI_IOS_IPA": "",
    "ELECTREEFI_IOS_VERSION": "",
    "ELECTREEFI_IOS_SIGNUP_MOBILE": "",
    "ELECTREEFI_IOS_SIGNUP_PIN": "",
    "CHARGEIN_ANDROID_PACKAGE": "com.mahendra.chargin",
    "CHARGEIN_ANDROID_ACTIVITY": "com.mahendra.chargin.ui.splash.SplashScreenActivity",
    "CHARGEIN_ANDROID_APP": "",
    "CHARGEIN_ANDROID_VERSION": "1.1.4 (Build 32)",
    "CHARGEIN_IOS_BUNDLE": os.getenv("IOS_BUNDLE_ID", "com.chargein.techperspect"),
    "CHARGEIN_IOS_IPA": os.getenv("CHARGEIN_IPA", ""),
    "CHARGEIN_IOS_VERSION": "1.0.7",
    "CHARGEIN_IOS_SIGNUP_MOBILE": os.getenv("CHARGEIN_SIGNUP_MOBILE", ""),
    "CHARGEIN_IOS_SIGNUP_PIN": os.getenv("CHARGEIN_SIGNUP_PIN", ""),
}


def cfg(key):
    v = os.getenv(key)
    return v if v not in (None, "") else DEFAULTS.get(key, "")


def _build():
    out = {}
    for prod, p in PRODUCTS.items():
        common = {"product": prod, "name": p["label"], "cms_url": cfg(f"{prod}_CMS_URL"),
                  "cms_user": cfg(f"{prod}_CMS_USER"), "cms_password": cfg(f"{prod}_CMS_PASSWORD")}
        a = p["clients"]["android"]
        out[a] = {**common, "key": a, "platform": "android",
                  "app_id": cfg(f"{prod}_ANDROID_PACKAGE"), "app_activity": cfg(f"{prod}_ANDROID_ACTIVITY"),
                  "app_path": cfg(f"{prod}_ANDROID_APP"), "app_version": cfg(f"{prod}_ANDROID_VERSION"),
                  "data_prefix": "EF_" if prod == "ELECTREEFI" else "CIA_"}
        i = p["clients"]["ios"]
        out[i] = {**common, "key": i, "platform": "ios",
                  "app_id": cfg(f"{prod}_IOS_BUNDLE"), "app_path": cfg(f"{prod}_IOS_IPA"),
                  "app_version": cfg(f"{prod}_IOS_VERSION"),
                  "signup_mobile": cfg(f"{prod}_IOS_SIGNUP_MOBILE"), "signup_pin": cfg(f"{prod}_IOS_SIGNUP_PIN"),
                  "user_mobile": cfg(f"{prod}_IOS_USER_MOBILE") or cfg(f"{prod}_IOS_SIGNUP_MOBILE"),
                  "user_pin": cfg(f"{prod}_IOS_USER_PIN") or cfg(f"{prod}_IOS_SIGNUP_PIN")}
    return out


CLIENTS = _build()
DEFAULT_CLIENT = os.getenv("ACTIVE_CLIENT", "electreefi")


def reload_clients():
    """Rebuild from os.environ after the Config page saves; mutate in place so importers see the change."""
    fresh = _build()
    for k, v in fresh.items():
        CLIENTS.setdefault(k, {}).clear()
        CLIENTS[k].update(v)


def label(key):
    c = CLIENTS[key]
    return f"{c['name']} · {'iOS' if c['platform'] == 'ios' else 'Android'}"


def public_info(key: str) -> dict:
    """Client details safe to send to the browser (no passwords)."""
    c = CLIENTS[key]
    info = {k: v for k, v in c.items() if "password" not in k and k != "signup_pin"}
    info["label"] = label(key)
    return info
