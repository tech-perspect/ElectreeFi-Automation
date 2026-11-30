"""
Client Registry and Central Configuration for EV CMS Portals.
Supports VIDA, ElectreeFi, Mahindra (Charge_IN), and Staging environments.
Includes dynamic JSON persistence for Environment & Client Configuration Manager.
"""
import json
from pathlib import Path

DEFAULT_CLIENT = "vida"
CONFIG_JSON_PATH = Path(__file__).resolve().parent / "environments.json"

DEFAULT_CLIENTS = {
    "vida": {
        "name": "VIDA",
        "group": "Hero MotoCorp",
        "host": "https://charging-dev.vidaworld.com",
        "username": "Amit123",
        "password": "Amit@1234",
        "env_label": "Dev",
        "cpo_name": "ElectreeFi",
        "has_captcha": False,
        "default_station_id": "552",
        "login_note": "Direct automated login supported.",
    },
    "chargein": {
        "name": "Mahindra (Charge_IN)",
        "group": "Mahindra",
        "host": "https://web-chargein.m-devsecops.com",
        "username": "AmitSheoran",
        "password": "AmitSheoran@123",
        "env_label": "Dev",
        "cpo_name": "ARYAN TESTING CPO",
        "has_captcha": True,
        "default_station_id": "",
        "login_note": "Login form has Google reCAPTCHA integrated.",
    },
    "electreefi": {
        "name": "ElectreeFi",
        "group": "ElectreeFi",
        "host": "https://ev.electreefi.com",
        "username": "Amit123",
        "password": "Amit@1234",
        "env_label": "Staging",
        "cpo_name": "ARYAN TESTING CPO",
        "has_captcha": False,
        "default_station_id": "",
        "login_note": "Direct automated login supported.",
    },
    "evuat": {
        "name": "EV_UAT (Kubernetes Staging)",
        "group": "ElectreeFi",
        "host": "https://emonitoring.electreefi.com",
        "username": "AnupAdmin",
        "password": "AnupAdmin@1195",
        "env_label": "Kubernetes Staging",
        "cpo_name": "ELECTREEFI",
        "has_captcha": False,
        "default_station_id": "",
        "login_note": "Direct automated login supported.",
    }
}


def load_clients() -> dict:
    """Loads clients from environments.json if present, otherwise returns defaults."""
    if CONFIG_JSON_PATH.exists():
        try:
            with open(CONFIG_JSON_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict) and "clients" in data:
                    return data["clients"]
                elif isinstance(data, dict):
                    return data
        except Exception as e:
            print(f"[WARN] Error loading environments.json: {e}")
    return DEFAULT_CLIENTS.copy()


def save_clients(clients_dict: dict):
    """Saves updated client and environment configuration to environments.json."""
    CONFIG_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump({"clients": clients_dict}, f, indent=2)
    # Refresh module-level CLIENTS
    global CLIENTS
    CLIENTS = clients_dict


CLIENTS = load_clients()

CLIENT_ALIASES = {
    "mahindra": "chargein",
    "mm": "chargein",
    "m&m": "chargein",
    "hero": "vida",
    "uat": "evuat",
    "k8s": "evuat",
    "ev_uat": "evuat",
}

# Standard EVSP portal page routes shared across all clients
ROUTES = {
    "CHARGING_STATION": "/ChargingStationManagement/ChargingStation",
    "CHARGING_STATION_FORM": "/ChargingStationManagement/ChargingStation/LoadChargingStationForm",
    "CHARGING_STATION_EDIT": "/ChargingStationManagement/ChargingStation/LoadChargingStationEditForm",
    "SUPPORT_REQUESTS": "/Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384",
    "EDIT_SUPPORT_TICKET": "/Support/AssistanceNew/EditSupportTicket",
    "CHARGER_LOAD": "/LoadManagement/ChargerLoad/Report?moc=2|settingsMenuItems|NA|Charger Load|403",
    "ENERGY_CONSUMPTION": "/LoadManagement/MeterLoad/Report?moc=2|settingsMenuItems|NA|Energy Consumption|404",
    "ALERT_CONFIG": "/AlertManagement/AlertManagement?moc=2|settingsMenuItems|NA|Alert Configuration|410",
    "MY_ALERTS": "/AlertManagement/SentAlert?moc=2|settingsMenuItems|NA|My Alerts|411",
    "POS_DEVICE_INVENTORY": "/POSDeviceManagement/POSDevice/LoadPosDeviceListView?moc=2|settingsMenuItems|NA|Device%20Inventory|421",
    "POS_DEVICE_MODELS": "/POSDeviceManagement/POSDevice/GetAllPOSDeviceModel?moc=2|settingsMenuItems|NA|Device%20Models|434",
}


def get_client(key: str = None):
    """
    Returns canonical client key and configuration dictionary.
    Resolves any aliases (e.g., 'mahindra' -> 'chargein').
    """
    current_clients = load_clients()
    raw_key = (key or DEFAULT_CLIENT).strip().lower()
    canonical_key = CLIENT_ALIASES.get(raw_key, raw_key)
    if canonical_key not in current_clients:
        known = list(current_clients.keys()) + list(CLIENT_ALIASES.keys())
        raise ValueError(f"Unknown client '{key}'. Known clients: {', '.join(known)}")
    return canonical_key, current_clients[canonical_key]


def get_client_config(client_key: str = None) -> dict:
    """
    Returns a consolidated configuration dictionary for the specified client.
    """
    key, c = get_client(client_key)
    host = c["host"].rstrip("/")
    login_url = f"{host}/Account/Login"
    cfg = {
        "key": key,
        "name": c["name"],
        "group": c.get("group", ""),
        "host": host,
        "login_url": login_url,
        "username": c["username"],
        "password": c["password"],
        "cpo_name": c.get("cpo_name", ""),
        "env_label": c.get("env_label", "Dev"),
        "has_captcha": c.get("has_captcha", False),
        "login_note": c.get("login_note", ""),
        "default_station_id": c.get("default_station_id", ""),
        "routes": {k: f"{host}{v}" for k, v in ROUTES.items()},
    }
    return cfg
