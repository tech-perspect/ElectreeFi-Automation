"""Read/write per-client test data in .env and apply it to the running process (no restart needed).

Tests always read EF_* keys. Each client stores its own copy under its data prefix
(ElectreeFi: EF_*, Charge_IN Android: CIA_*); `client_env()` maps the active client's copy onto EF_* for a run.
"""
import os
import re
import threading
from contextlib import contextmanager
from pathlib import Path

from config.clients import CLIENTS
from utils.test_data_schema import SECTIONS, SECRET_KEYS, ALL_KEYS, QR_IMAGES

ENV_FILE = Path(__file__).resolve().parent.parent / ".env"
_LOCK = threading.Lock()
CMS_KEYS = {"ELECTREEFI_CMS_URL": "_CMS_URL", "ELECTREEFI_CMS_USER": "_CMS_USER", "ELECTREEFI_CMS_PASSWORD": "_CMS_PASSWORD"}
CMS_PREFIX = {"electreefi": "ELECTREEFI", "electreefi_ios": "ELECTREEFI", "chargein_android": "CHARGEIN", "chargein": "CHARGEIN"}


def android_clients():
    return [k for k, c in CLIENTS.items() if c.get("platform") == "android"]


def stored_key(key, client):
    """Schema key (EF_USER_PIN) -> key actually stored in .env for this client (CIA_USER_PIN)."""
    prefix = CLIENTS[client].get("data_prefix", "EF_")
    if key.startswith("EF_"):
        return prefix + key[3:]
    if key in CMS_KEYS:
        return CMS_PREFIX.get(client, "ELECTREEFI") + CMS_KEYS[key]
    return key


def current_values(client="electreefi"):
    return {k: os.getenv(stored_key(k, client), "") for k in ALL_KEYS}


def validate(values):
    errors = {}
    for _, _, fields in SECTIONS:
        for key, label, pattern, _ in fields:
            v = values.get(key, "")
            if v and pattern and not re.search(pattern, v):
                errors[key] = f"{label}: invalid value '{v}'"
    return errors


def _quote(v):
    if v == "" or re.fullmatch(r"[\w@.:/\\+\-=,]+", v):
        return v
    return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'


def save(values, client="electreefi"):
    """Update KEY=value lines in .env in place (comments kept), append new keys, update os.environ."""
    clean = {}
    for k in ALL_KEYS:
        if k not in values:
            continue
        v = str(values[k]).strip()
        if k in SECRET_KEYS and v == "":
            continue                      # blank secret = keep current
        clean[stored_key(k, client)] = v
    write_env(clean, f"Test Data page ({CLIENTS[client]['name']})")
    _reload()
    return sorted(clean)


def write_env(clean, source):
    """Set KEY=value in .env (update in place, keep comments, append new keys) and in os.environ."""
    with _LOCK:
        lines = ENV_FILE.read_text(encoding="utf-8").splitlines() if ENV_FILE.exists() else []
        done = set()
        for i, line in enumerate(lines):
            m = re.match(r"^\s*([A-Z0-9_]+)\s*=", line)
            if m and m.group(1) in clean:
                lines[i] = f"{m.group(1)}={_quote(clean[m.group(1)])}"
                done.add(m.group(1))
        missing = [k for k in clean if k not in done]
        if missing:
            lines += ["", f"# ---- added from runner {source} ----"] + [f"{k}={_quote(clean[k])}" for k in missing]
        ENV_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
        for k, v in clean.items():
            os.environ[k] = v


@contextmanager
def client_env(client):
    """For the duration of a run, expose this client's test data under the EF_* / ELECTREEFI_CMS_* names."""
    keys = [k for k in ALL_KEYS if k.startswith("EF_")]
    saved = {k: os.environ.get(k) for k in keys}
    try:
        for k in keys:
            os.environ[k] = os.getenv(stored_key(k, client), "")
        _reload()
        yield
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        _reload()


def _reload():
    try:
        from utils import ef_phase1_tests
        ef_phase1_tests.reload_data()
    except Exception:
        pass


def qr_dir(client="electreefi"):
    base = Path(os.getenv("EF_QR_DIR") or ENV_FILE.parent / "apps" / "qr")
    return base if client == "electreefi" else base.parent / f"qr_{client}"


def qr_status(client="electreefi"):
    d = qr_dir(client)
    return {name: (d / f"{name}.png").exists() for name, _ in QR_IMAGES}


def save_qr(name, file_storage, client="electreefi"):
    """Save an uploaded image as <name>.png (converted to PNG)."""
    if name not in dict(QR_IMAGES):
        raise ValueError(f"Unknown QR slot '{name}'")
    from PIL import Image
    d = qr_dir(client)
    d.mkdir(parents=True, exist_ok=True)
    img = Image.open(file_storage.stream)
    img.load()
    img.convert("RGB").save(d / f"{name}.png", "PNG")
