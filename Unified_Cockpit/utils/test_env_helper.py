import json
import os
from pathlib import Path

PRIMARY_CONFIG_PATH = Path(r"D:\ElectreeFi\automation\test_env_config.json")
BACKUP_CONFIG_PATH = Path(r"D:\ElectreeFi\automation\Unified_Cockpit\utils\test_env_config.json")

def get_config_path():
    if PRIMARY_CONFIG_PATH.exists():
        return PRIMARY_CONFIG_PATH
    if BACKUP_CONFIG_PATH.exists():
        return BACKUP_CONFIG_PATH
    return PRIMARY_CONFIG_PATH

def load_env_config():
    p = get_config_path()
    if p.exists():
        try:
            with open(p, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"[WARN] Failed to load test environment config: {e}")
    return {"environments": {}, "mobile_apps": {}}

def save_env_config(data):
    try:
        with open(PRIMARY_CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        with open(BACKUP_CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return True, "Saved successfully"
    except Exception as e:
        return False, str(e)

def get_active_web_env():
    cfg = load_env_config()
    return cfg.get("active_web_env", "eks_staging")

def get_web_credentials(env_key=None):
    cfg = load_env_config()
    envs = cfg.get("environments", {})
    if not env_key:
        env_key = cfg.get("active_web_env", "eks_staging")
    
    # Direct match
    if env_key in envs:
        return envs[env_key]
    
    # Common aliases
    alias_map = {
        "evuat": "ev_uat",
        "ev_uat": "ev_uat",
        "eks": "eks_staging",
        "eks_staging": "eks_staging",
        "emonitoring": "eks_staging",
        "chargein": "chargein_web",
        "chargein_web": "chargein_web",
        "electreefi": "electreefi_cms",
        "electreefi_cms": "electreefi_cms",
        "vida": "vida_prod",
        "vida_prod": "vida_prod"
    }
    mapped_key = alias_map.get(str(env_key).lower())
    if mapped_key and mapped_key in envs:
        return envs[mapped_key]
    
    active_key = cfg.get("active_web_env")
    if active_key and active_key in envs:
        return envs[active_key]
    return envs.get("eks_staging", envs.get("ev_uat", {}))

def get_mobile_credentials(platform="android"):
    cfg = load_env_config()
    apps = cfg.get("mobile_apps", {})
    return apps.get(platform, {})

def get_active_mobile_platform():
    cfg = load_env_config()
    return cfg.get("active_mobile_platform", "android")

get_active_web_environment = get_active_web_env
