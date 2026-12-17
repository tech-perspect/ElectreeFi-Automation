"""
Client registry: one entry per client portal (same EVSP product, different host and login).

Robot loads this as a variable file from config/test_config.robot:
    Variables    clients.py    ${CLIENT}
so a run against another client only needs:  robot --variable CLIENT:chargein tests/chargein

Each client's test cases live in tests/<key>/ and its results in results/<key>/.
The runner UI reads CLIENTS to build the client picker.
"""
import sys
import os
from pathlib import Path

# Connect test_env_helper for runtime dynamic URL and credential loading
AUTOMATION_ROOT = Path(__file__).resolve().parent.parent.parent
if str(AUTOMATION_ROOT) not in sys.path:
    sys.path.insert(0, str(AUTOMATION_ROOT))

try:
    import test_env_helper
except Exception:
    test_env_helper = None

DEFAULT_CLIENT = "electreefi"

CLIENTS = {
    "electreefi": {
        "name": "ElectreeFi",
        "group": "ElectreeFi",
        "host": "https://ev.electreefi.com",
        "username": "Amit123",
        "password": "Amit@1234",
        "env_label": "Staging",
        "cpo_name": "ARYAN TESTING CPO",
        "sp_client_platform": "ElectreeFi",
        "sp_instance": "STAGING",
        "sp_tested_on": "EVSP-STAGING",
        "two_factor_auth": "No",
        "has_captcha": False,
        "login_note": "No Google reCAPTCHA integrated. Direct automated login supported.",
    },
    "chargein": {
        "name": "Mahindra (Charge_IN)",
        "group": "Mahindra",
        "host": "https://web-chargein.m-devsecops.com",
        "username": "AmitSheoran",
        "password": "AmitSheoran@123",
        "env_label": "Dev",
        # 'ARYAN TESTING CPO' is not in the Charge_IN CPO list; the form fell back to this first option anyway
        "cpo_name": "Mahindra & Mahindra Ltd",
        "has_captcha": False,
        "login_note": "reCAPTCHA removed on 2026-12-08. Direct automated login supported.",
        "sp_client_platform": "ChargeIn",
        "sp_instance": "STAGING",
        "sp_tested_on": "MAHI-STAGING",
        "two_factor_auth": "No",
    },
    "vida": {
        "name": "VIDA",
        "group": "Hero MotoCorp",
        "host": "https://charging-dev.vidaworld.com",
        "username": "Amit123",
        "password": "Amit@1234",
        "env_label": "Dev",
        "cpo_name": "ElectreeFi",
        "has_captcha": True,
        "login_note": "Google reCAPTCHA integrated. Cockpit runner pauses and waits for manual captcha click before signing in (Web CMS only).",
        "sp_client_platform": "HEROMOTOCORP",
        "sp_instance": "STAGING",
        "sp_tested_on": "HMCL-DEV",
        "two_factor_auth": "Yes",
    },
    "evuat": {
        "name": "EV_UAT (Kubernetes Staging)",
        "group": "ElectreeFi",
        "host": "https://emonitoring.electreefi.com",
        "username": "AnupAdmin",
        "password": "AnupAdmin@1195",
        "env_label": "Kubernetes Staging",
        "cpo_name": "ELECTREEFI",
        "sp_client_platform": "ElectreeFi",
        "sp_instance": "STAGING",
        "sp_tested_on": "EVUAT-K8S",
        "two_factor_auth": "Yes",
    },
    "eks_staging": {
        "name": "EKS Staging (emonitoring)",
        "group": "ElectreeFi",
        "host": "https://emonitoring.electreefi.com",
        "username": "AnupAdmin",
        "password": "AnupAdmin@1195",
        "env_label": "Kubernetes Staging",
        "cpo_name": "ELECTREEFI",
        "sp_client_platform": "ElectreeFi",
        "sp_instance": "STAGING",
        "sp_tested_on": "EVUAT-K8S",
        "two_factor_auth": "Yes",
    }
}

CLIENT_ALIASES = {
    "mahindra": "chargein",
    "mm": "chargein",
    "m&m": "chargein",
    "hero": "vida",
    "uat": "evuat",
    "k8s": "evuat",
    "ev_uat": "evuat",
    "eks": "eks_staging",
    "emonitoring": "eks_staging",
}

# Page routes shared by every client (same product)
ROUTES = {
    "CHARGING_STATION": "/ChargingStationManagement/ChargingStation",
    "CHARGING_STATION_FORM": "/ChargingStationManagement/ChargingStation/LoadChargingStationForm",
    "CHARGER_LOAD": "/LoadManagement/ChargerLoad/Report?moc=2|settingsMenuItems|NA|Charger Load|403",
    "ENERGY_CONSUMPTION": "/LoadManagement/MeterLoad/Report?moc=2|settingsMenuItems|NA|Energy Consumption|404",
    "ALERT_CONFIG": "/AlertManagement/AlertManagement?moc=2|settingsMenuItems|NA|Alert Configuration|410",
    "MY_ALERTS": "/AlertManagement/SentAlert?moc=2|settingsMenuItems|NA|My Alerts|411",
    "CREATE_ALERT": "/AlertManagement/AlertManagement/CreateAlert?AlertId=0",
    "POS_DEVICE_INVENTORY": "/POSDeviceManagement/POSDevice/LoadPosDeviceListView?moc=2|settingsMenuItems|NA|Device%20Inventory|421",
    "POS_DEVICE_MODELS": "/POSDeviceManagement/POSDevice/GetAllPOSDeviceModel?moc=2|settingsMenuItems|NA|Device%20Models|434",
}


def get_client(key):
    raw_key = (key or DEFAULT_CLIENT).strip().lower()
    canonical_key = CLIENT_ALIASES.get(raw_key, raw_key)
    if canonical_key not in CLIENTS:
        known = list(CLIENTS.keys()) + list(CLIENT_ALIASES.keys())
        raise ValueError(f"Unknown client '{key}'. Known clients: {', '.join(known)}")
    
    client_dict = dict(CLIENTS[canonical_key])

    # Dynamic credentials overlay from test_env_helper
    if test_env_helper:
        try:
            target_env = canonical_key
            if canonical_key in ["evuat", "eks_staging"]:
                target_env = test_env_helper.get_active_web_env() or "eks_staging"
            creds = test_env_helper.get_web_credentials(target_env)
            if creds:
                if creds.get("url"):
                    client_dict["host"] = creds["url"].rstrip("/")
                if creds.get("user_id"):
                    client_dict["username"] = creds["user_id"]
                if creds.get("password"):
                    client_dict["password"] = creds["password"]
                if creds.get("two_factor_auth") is not None:
                    client_dict["two_factor_auth"] = str(creds["two_factor_auth"])
        except Exception:
            pass

    return canonical_key, client_dict


def get_variables(client=DEFAULT_CLIENT):
    key, c = get_client(client)
    host = c["host"].rstrip("/")
    login_url = f"{host}/Account/Login"
    variables = {
        "CLIENT": key,
        "CLIENT_NAME": c["name"],
        "BASE_HOST": host,
        "BASE_URL": login_url,
        "LOGIN_URL": login_url,
        "LOGIN_USERNAME": c["username"],
        "LOGIN_PASSWORD": c["password"],
        "DEFAULT_CPO_NAME": c["cpo_name"],
        "TWO_FA": c.get("two_factor_auth", "No"),
        # Older names, still used by some keywords
        "ELECTREEFI_LOGIN_URL": login_url,
        "ELECTREEFI_USERNAME": c["username"],
        "ELECTREEFI_PASSWORD": c["password"],
    }
    for name, route in ROUTES.items():
        variables[f"{name}_ROUTE"] = route
        variables[f"{name}_URL"] = host + route
    return variables
