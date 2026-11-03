"""
Client registry: one entry per client portal (same EVSP product, different host and login).

Robot loads this as a variable file from config/test_config.robot:
    Variables    clients.py    ${CLIENT}
so a run against another client only needs:  robot --variable CLIENT:chargein tests/chargein

Each client's test cases live in tests/<key>/ and its results in results/<key>/.
The runner UI (D:\\ElectreeFi\\automation-runner) reads CLIENTS to build the client picker.
"""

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
        # Bug logger (SharePoint Portal-Issues-V2 choices)
        "sp_client_platform": "ElectreeFi",
        "sp_instance": "STAGING",
        "sp_tested_on": "EVSP-STAGING",
    },
    "chargein": {
        "name": "Mahindra (Charge_IN)",
        "group": "Mahindra",
        "host": "https://web-chargein.m-devsecops.com",
        "username": "AmitSheoran",
        "password": "AmitSheoran@123",
        "env_label": "Dev",
        "cpo_name": "ARYAN TESTING CPO",
        # Login form has Google reCAPTCHA: tests that sign in fail until it is disabled for test env
        "login_note": "Login has Google reCAPTCHA. Tests that sign in will fail until the dev team disables it on this environment.",
        "sp_client_platform": "ChargeIn",
        "sp_instance": "STAGING",
        "sp_tested_on": "MAHI-STAGING",
    },
    "vida": {
        "name": "VIDA",
        "group": "Hero MotoCorp",
        "host": "https://charging-dev.vidaworld.com",
        "username": "Amit123",
        "password": "Amit@1234",
        "env_label": "Dev",
        "cpo_name": "ElectreeFi",
        "sp_client_platform": "HEROMOTOCORP",
        "sp_instance": "STAGING",
        "sp_tested_on": "HMCL-DEV",
    },
    "evuat": {
        "name": "EV_UAT (Kubernetes Staging)",
        "group": "ElectreeFi",
        "host": "https://evuat.electreefi.com",
        "username": "LakshyaAdmin",
        "password": "Admin@123",
        "env_label": "Kubernetes Staging",
        "cpo_name": "ELECTREEFI",
        "sp_client_platform": "ElectreeFi",
        "sp_instance": "STAGING",
        "sp_tested_on": "EVUAT-K8S",
    },
}

CLIENT_ALIASES = {
    "mahindra": "chargein",
    "mm": "chargein",
    "m&m": "chargein",
    "hero": "vida",
    "uat": "evuat",
    "k8s": "evuat",
    "ev_uat": "evuat",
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
    return canonical_key, CLIENTS[canonical_key]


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
        # Older names, still used by some keywords
        "ELECTREEFI_LOGIN_URL": login_url,
        "ELECTREEFI_USERNAME": c["username"],
        "ELECTREEFI_PASSWORD": c["password"],
    }
    for name, route in ROUTES.items():
        variables[f"{name}_ROUTE"] = route
        variables[f"{name}_URL"] = host + route
    return variables
