"""Ledger of charging stations created by the automation itself.

Station deletion tests may ONLY delete stations recorded here, so a test run can never remove a
station somebody else created on the staging CMS. One JSON file per client in <repo>/results/.
"""
import json
import os
import time
from pathlib import Path

from robot.libraries.BuiltIn import BuiltIn

_DIR = Path(os.getenv("CREATED_STATIONS_DIR") or (Path(__file__).resolve().parent.parent / "results"))


def _client():
    try:
        return str(BuiltIn().get_variable_value("${CLIENT}", "electreefi") or "electreefi").lower()
    except Exception:
        return "electreefi"


def _path():
    return _DIR / f"created_stations_{_client()}.json"


def _load():
    p = _path()
    try:
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    except Exception:
        return {}


def _save(data):
    p = _path()
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    os.replace(tmp, p)


def register_created_station(station_id, station_name="", test_name=""):
    """Record a station this run created (call right after the create succeeded)."""
    sid = str(station_id).strip()
    if not sid.isdigit():
        BuiltIn().log_to_console(f"\n[LEDGER] Not recording station id '{sid}' (not numeric)")
        return
    data = _load()
    if not test_name:
        try:
            test_name = BuiltIn().get_variable_value("${TEST NAME}", "")
        except Exception:
            test_name = ""
    data[sid] = {"name": str(station_name), "test": str(test_name), "created": time.strftime("%Y-%m-%d %H:%M:%S")}
    _save(data)
    BuiltIn().log_to_console(f"\n[LEDGER] Recorded automation-created station {sid} ({station_name})")


def get_created_station_ids():
    """All station ids the automation created and has not deleted yet (oldest first)."""
    data = _load()
    return sorted(data.keys(), key=lambda k: data[k].get("created", ""))


def get_created_station_name(station_id):
    return (_load().get(str(station_id).strip()) or {}).get("name", "")


def is_created_station(station_id):
    return str(station_id).strip() in _load()


def forget_created_station(station_id):
    data = _load()
    if data.pop(str(station_id).strip(), None) is not None:
        _save(data)


def split_owned_station_ids(station_ids_string):
    """Splits '300, 304' into ([ids we created], [ids we did not create])."""
    owned = _load()
    ours, foreign = [], []
    for raw in str(station_ids_string or "").split(","):
        sid = raw.strip()
        if not sid:
            continue
        (ours if sid in owned else foreign).append(sid)
    return ours, foreign
