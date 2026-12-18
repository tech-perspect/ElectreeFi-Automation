"""
ElectreeFi Device Agent
=======================
Runs on any machine that has Android / iOS phones attached (the Linux server
192.168.1.20 or a QA Windows PC) and turns it into a *Device Node* for the
Unified Cockpit.

  * Discovers devices  : `adb devices -l` (USB + Wi-Fi ADB) and go-ios (`ios list`)
  * Heartbeat (15s)    : POST /api/agent/heartbeat  -> receives pending commands
  * Commands           : USB->Wi-Fi switch, Wireless-debugging pair, connect/disconnect,
                         stay-awake, iOS WebDriverAgent prepare
  * Jobs               : claims queued Appium jobs, runs pytest LOCALLY against the
                         device, streams the log, uploads results.json + junit.xml +
                         screenshots. The Cockpit builds the new_format report & email.
  * Headed web runs    : when Chrome is installed the PC is offered as "Chrome on <PC>".
                         A headed Orchestrator run downloads the server's Robot code for
                         that job, runs it in a VISIBLE Chrome here and uploads output.xml,
                         log.html and screenshots (Robot Framework is pip-installed on first use).

Only outbound HTTPS to the Cockpit is required (works behind NAT).

Configuration (.env next to this file, or environment variables):
    COCKPIT_URL        https://automation.electreefi.com   (server node: http://127.0.0.1:5050)
    AGENT_TOKEN        <node_id>.<secret>  (from Cockpit -> Device Lab -> Add Node)
    NODE_NAME          free text, informational
    APPIUM_SERVER_URL  http://127.0.0.1:4723
    ADB_PATH           adb            (full path if not on PATH)
    GO_IOS_PATH        path to go-ios `ios` binary (optional, enables iOS)
    PYTHON_BIN         python used to run pytest (default: this interpreter)
    VERIFY_TLS         1 (set 0 only for self-signed lab setups)

Run:  python Appium/device_agent/agent.py
"""

import json
import os
import platform as _platform
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
import zipfile
from pathlib import Path

AGENT_VERSION = "1.3.12"
AGENT_DIR = Path(__file__).resolve().parent
APPIUM_DIR = AGENT_DIR.parent
RUNS_DIR = APPIUM_DIR / ".agent_runs"

# --- load .env (agent dir first, then Appium/.env) without hard dependency on python-dotenv
def _load_env(path: Path):
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, _, v = line.partition("=")
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

_load_env(AGENT_DIR / ".env")
_load_env(APPIUM_DIR / ".env")

try:
    import requests
except ImportError:  # pragma: no cover
    sys.exit("The 'requests' package is required: pip install -r Appium/requirements.txt")

COCKPIT_URL = os.getenv("COCKPIT_URL", "https://automation.electreefi.com").rstrip("/")
AGENT_TOKEN = os.getenv("AGENT_TOKEN", "")
NODE_NAME = os.getenv("NODE_NAME", _platform.node())
APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723").rstrip("/")
ADB = os.getenv("ADB_PATH", "adb")
GO_IOS = os.getenv("GO_IOS_PATH", "")
_GO_IOS_LOCAL = APPIUM_DIR / "tools" / "go-ios" / ("ios.exe" if os.name == "nt" else "ios")
WDA_PORT = int(os.getenv("WDA_PORT", "8100"))
PYTHON_BIN = os.getenv("PYTHON_BIN", sys.executable)
VERIFY_TLS = os.getenv("VERIFY_TLS", "1") != "0"
HEARTBEAT_SEC = 15
JOB_POLL_SEC = 10

_NO_WINDOW = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
_session = requests.Session()
_session.headers.update({"X-Agent-Token": AGENT_TOKEN, "User-Agent": f"ElectreeFi-DeviceAgent/{AGENT_VERSION}"})
_busy_udids = set()
_busy_lock = threading.Lock()
_info_cache = {}


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def api(method, path, **kw):
    kw.setdefault("timeout", 30)
    kw.setdefault("verify", VERIFY_TLS)
    return _session.request(method, f"{COCKPIT_URL}{path}", **kw)


def run(cmd, timeout=30):
    """Run argv (never a shell string). Returns (rc, combined_output)."""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False,
                           creationflags=_NO_WINDOW, encoding="utf-8", errors="replace")
        return p.returncode, ((p.stdout or "") + (p.stderr or "")).strip()
    except FileNotFoundError:
        return 127, f"{cmd[0]} not found"
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {' '.join(cmd)}"


# ------------------------------------------------------------------------------
# Device discovery
# ------------------------------------------------------------------------------
def android_devices():
    rc, out = run([ADB, "devices", "-l"], timeout=15)
    if rc != 0:
        return []
    devs = []
    for line in out.splitlines()[1:]:
        parts = line.split()
        if len(parts) < 2 or parts[1] != "device":
            continue
        serial = parts[0]
        meta = dict(p.split(":", 1) for p in parts[2:] if ":" in p)
        if serial not in _info_cache:
            _, ver = run([ADB, "-s", serial, "shell", "getprop", "ro.build.version.release"], timeout=10)
            _, man = run([ADB, "-s", serial, "shell", "getprop", "ro.product.manufacturer"], timeout=10)
            _info_cache[serial] = {"os_version": ver.strip()[:20], "maker": man.strip()[:30]}
        info = _info_cache[serial]
        model = f"{info['maker']} {meta.get('model', '').replace('_', ' ')}".strip()
        wifi = ":" in serial or "_adb-tls-connect" in serial
        if wifi and re.match(r"^\d+\.\d+\.\d+\.\d+:\d+$", serial):
            _known_wifi.add(serial)
        devs.append({
            "udid": serial, "platform": "android", "model": model or serial,
            "os_version": info["os_version"],
            "connection": "wifi" if wifi else "usb",
            **android_health(serial),
        })
    reconnect_wifi_devices({d["udid"] for d in devs})
    return devs


# ------------------------------------------------------------------------------
# Overnight reliability: health, Wi-Fi auto-reconnect, night mode
# ------------------------------------------------------------------------------
_known_wifi = set()          # Wi-Fi ADB serials seen this session (ip:port)
_last_reconnect = {}
_orig_settings = {}          # serial -> {setting: original value} restored after a job
APPIUM_HELPER_PACKAGES = ["io.appium.uiautomator2.server", "io.appium.uiautomator2.server.test", "io.appium.settings"]


def android_health(serial):
    """Battery level, charging state and screen state for the Device Lab table."""
    health = {"battery_level": None, "charging": None, "screen": None}
    rc, out = run([ADB, "-s", serial, "shell", "dumpsys", "battery"], timeout=10)
    if rc == 0:
        m = re.search(r"^\s*level:\s*(\d+)", out, re.M)
        health["battery_level"] = int(m.group(1)) if m else None
        health["charging"] = bool(re.search(r"(AC|USB|Wireless) powered:\s*true", out))
    rc, out = run([ADB, "-s", serial, "shell", "dumpsys", "power"], timeout=10)
    if rc == 0:
        m = re.search(r"mWakefulness=(\w+)", out)
        health["screen"] = ("on" if m.group(1) == "Awake" else "off") if m else None
    return health


def reconnect_wifi_devices(present):
    """Wi-Fi ADB drops when the phone sleeps or roams: try to re-attach every 60 s."""
    for serial in list(_known_wifi):
        if serial in present or time.time() - _last_reconnect.get(serial, 0) < 60:
            continue
        _last_reconnect[serial] = time.time()
        rc, out = run([ADB, "connect", serial], timeout=15)
        log(f"Wi-Fi device {serial} missing -> adb connect: {out.strip()[:120]}")


def _sh(serial, *args, timeout=15):
    return run([ADB, "-s", serial, "shell", *args], timeout=timeout)


def has_secure_lock(serial):
    """True when the phone has a PIN/pattern/password (adb cannot remove that by itself)."""
    rc, out = _sh(serial, "locksettings", "verify")
    return not (rc == 0 and "verified successfully" in out.lower())


def keyguard_showing(serial):
    """True / False when the lock screen is (not) showing; None if unknown."""
    rc, out = _sh(serial, "dumpsys", "window")
    if rc != 0:
        return None
    for pat in (r"isKeyguardShowing=(true|false)", r"mDreamingLockscreen=(true|false)", r"mShowingLockscreen=(true|false)"):
        m = re.search(pat, out)
        if m:
            return m.group(1) == "true"
    return None


def _screen_size(serial):
    _, out = _sh(serial, "wm", "size")
    m = re.findall(r"(\d+)x(\d+)", out)
    return (int(m[-1][0]), int(m[-1][1])) if m else (1080, 2400)


def wake_and_unlock(serial, pin=None):
    """Wake the screen and get past the lock screen. Returns True when unlocked (or no lock)."""
    pin = (pin or os.getenv("DEVICE_UNLOCK_PIN", "")).strip()
    _sh(serial, "input", "keyevent", "KEYCODE_WAKEUP")
    time.sleep(0.5)
    _sh(serial, "wm", "dismiss-keyguard")
    time.sleep(0.8)
    if not keyguard_showing(serial):
        return True
    if not pin.isdigit():
        return False
    w, h = _screen_size(serial)

    def _enter_pin():
        # Clear first: on vivo/others the PIN pad may already be up and a swipe that starts
        # on a key (e.g. "0" at the bottom) types a stray digit before the real PIN.
        _sh(serial, "input", "keyevent", *(["KEYCODE_DEL"] * 8))
        time.sleep(0.3)
        _sh(serial, "input", "text", pin)
        time.sleep(0.4)
        _sh(serial, "input", "keyevent", "KEYCODE_ENTER")
        for _ in range(8):                      # some phones need a few seconds to drop the lock screen
            time.sleep(0.5)
            if keyguard_showing(serial) is False:
                return True
        return False

    # Attempt 1: dismiss-keyguard usually opens the PIN pad directly: no swipe.
    if _enter_pin():
        return True
    # Attempt 2: swipe up from the upper-middle area (clock/notification area, never the keypad) to show the PIN pad.
    _sh(serial, "input", "keyevent", "KEYCODE_WAKEUP")
    _sh(serial, "input", "swipe", str(w // 2), str(int(h * 0.45)), str(w // 2), str(int(h * 0.10)), "250")
    time.sleep(1.2)
    return _enter_pin()


def night_mode(serial, app_package=None, pin=None):
    """Prepare an Android phone for a long unattended run.
    Returns (ok, message, extra): ok=False only when the phone could not be configured;
    extra = {"checks": [{name, status ok|warn|bad, detail, fix}], "warning": bool}."""
    pin = (pin or os.getenv("DEVICE_UNLOCK_PIN", "")).strip()
    checks = []

    def add(name, status, detail, fix=""):
        checks.append({"name": name, "status": status, "detail": detail, "fix": fix})

    rc, _ = _sh(serial, "settings", "put", "global", "stay_on_while_plugged_in", "7")   # AC + USB + wireless
    if rc != 0:
        add("Connection to phone", "bad", "The computer could not change settings on the phone.",
            "Check the cable, tap Allow on the phone, or reconnect it.")
        return False, "Could not configure the phone", {"checks": checks, "warning": True}
    orig = _orig_settings.setdefault(serial, {})
    for ns, key in (("system", "screen_off_timeout"), ("global", "window_animation_scale"),
                    ("global", "transition_animation_scale"), ("global", "animator_duration_scale")):
        if key not in orig:
            _, val = _sh(serial, "settings", "get", ns, key)
            orig[key] = (ns, val.strip())
    _sh(serial, "svc", "power", "stayon", "true")
    _sh(serial, "settings", "put", "system", "screen_off_timeout", "1800000")  # 30 min even on battery
    _sh(serial, "settings", "put", "global", "wifi_sleep_policy", "2")          # keep Wi-Fi on while asleep
    add("Screen stays on", "ok", "Screen stays on while charging; 30-minute timeout on battery; Wi-Fi kept on.")
    for key in ("window_animation_scale", "transition_animation_scale", "animator_duration_scale"):
        _sh(serial, "settings", "put", "global", key, "0")
    add("Animations off", "ok", "Faster, more stable tests.")
    for pkg in APPIUM_HELPER_PACKAGES + ([app_package] if app_package else []):
        _sh(serial, "dumpsys", "deviceidle", "whitelist", f"+{pkg}")
    add("Battery saver exemption", "ok", "Appium" + (" and the app" if app_package else "") + " will not be stopped by Doze.")

    h = android_health(serial)
    if h["charging"] is False:
        add("Charging", "warn", f"Not charging (battery {h['battery_level']}%).", "Keep the phone on a charger for overnight runs.")
    else:
        add("Charging", "ok", f"Charging, battery {h['battery_level']}%.")

    locked = has_secure_lock(serial)
    unlocked = wake_and_unlock(serial, pin)
    if not locked:
        add("Screen lock", "ok", "No screen lock PIN: nothing to unlock.")
    elif not pin.isdigit():
        add("Screen lock", "warn", "The phone has a screen lock PIN, so tests would stop at the lock screen.",
            "Click 'Set PIN' in this phone's row and save the PIN, or set Screen lock = None on the phone.")
    elif unlocked:
        add("Screen lock", "ok", "PIN lock detected and the phone was unlocked automatically with the saved PIN.")
    else:
        add("Screen lock", "warn", "A PIN is saved, but the phone is still on the lock screen.",
            "Check that the saved PIN is correct. If it is, set Screen lock = None on this test phone.")
    if unlocked:
        add("Awake", "ok", "Phone is awake and unlocked." + (" (screen was off, woke it up)" if h["screen"] == "off" else ""))

    warning = any(c["status"] != "ok" for c in checks)
    msg = "; ".join(f"{c['name']}: {c['detail']}" for c in checks)
    return True, msg, {"checks": checks, "warning": warning}


def restore_settings(serial):
    for key, (ns, val) in _orig_settings.pop(serial, {}).items():
        if val and val != "null":
            _sh(serial, "settings", "put", ns, key, val)
        else:
            _sh(serial, "settings", "delete", ns, key)     # was never set: go back to the phone's default


def keep_pc_awake():
    """Stop Windows from sleeping while the agent runs (a sleeping PC = offline node at night)."""
    if os.name != "nt" or os.getenv("KEEP_PC_AWAKE", "1") == "0":
        return
    try:
        import ctypes
        ES_CONTINUOUS, ES_SYSTEM_REQUIRED = 0x80000000, 0x00000001
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
        log("PC sleep blocked while the agent runs (closing a laptop lid can still sleep it: "
            "set 'When I close the lid' = Do nothing).")
    except Exception as e:
        log(f"Could not block PC sleep: {e}")


def ensure_go_ios():
    """iPhone support: use GO_IOS_PATH, else Appium/tools/go-ios, else download it once from the Cockpit
    (Windows). Set IOS_SUPPORT=0 in .env to switch iPhone discovery off on this node."""
    global GO_IOS
    if os.getenv("IOS_SUPPORT", "1") == "0":
        GO_IOS = ""
        return
    if GO_IOS and Path(GO_IOS).exists():
        return
    if _GO_IOS_LOCAL.exists():
        GO_IOS = str(_GO_IOS_LOCAL)
        return
    if os.name != "nt":
        GO_IOS = ""
        return
    try:
        r = api("GET", "/api/agent/tools/go-ios", timeout=300)
        if r.ok and len(r.content) > 1_000_000:
            _GO_IOS_LOCAL.parent.mkdir(parents=True, exist_ok=True)
            tmp = _GO_IOS_LOCAL.with_suffix(".part")
            tmp.write_bytes(r.content)
            os.replace(tmp, _GO_IOS_LOCAL)
            GO_IOS = str(_GO_IOS_LOCAL)
            log(f"go-ios downloaded -> {GO_IOS} (iPhone support on)")
        else:
            log(f"go-ios not available from the Cockpit (HTTP {r.status_code}); iPhone support off")
    except Exception as e:
        log(f"go-ios download failed ({e}); iPhone support off")


def _wda_state():
    try:
        r = requests.get(f"http://127.0.0.1:{WDA_PORT}/status", timeout=2)
        return "ready" if r.ok else "not_running"
    except Exception:
        return "not_running"


def ios_devices():
    if not GO_IOS or not Path(GO_IOS).exists():
        return []
    rc, out = run([GO_IOS, "list"], timeout=15)
    if rc != 0 or not out:
        return []
    data = {}
    for line in reversed(out.splitlines()):
        if '"deviceList"' in line:
            try:
                data = json.loads(line)
                break
            except Exception:
                pass
    if not data:
        return []
    devs = []
    for d in data.get("deviceList", []):
        udid = d if isinstance(d, str) else d.get("Udid", "")
        if not udid:
            continue
        if udid not in _info_cache:
            _, info_out = run([GO_IOS, "info", f"--udid={udid}"], timeout=20)
            info = {}
            for line in reversed(info_out.splitlines()):
                if line.startswith("{") and "ProductVersion" in line:
                    try:
                        info = json.loads(line)
                    except Exception:
                        pass
                    break
            _info_cache[udid] = {"os_version": info.get("ProductVersion", ""),
                                 "model": info.get("DeviceName") or info.get("ProductType") or "iPhone"}
        devs.append({"udid": udid, "platform": "ios", "model": _info_cache[udid]["model"],
                     "os_version": _info_cache[udid]["os_version"], "connection": "usb",
                     "wda": _wda_state()})
    return devs


def appium_status():
    try:
        r = requests.get(f"{APPIUM_SERVER_URL}/status", timeout=3)
        return "ready" if r.ok else f"http_{r.status_code}"
    except Exception:
        return "down"


# ------------------------------------------------------------------------------
# Commands from the Cockpit
# ------------------------------------------------------------------------------
def _wifi_ip(serial):
    _, out = run([ADB, "-s", serial, "shell", "ip", "-f", "inet", "addr", "show", "wlan0"], timeout=10)
    m = re.search(r"inet (\d+\.\d+\.\d+\.\d+)", out)
    return m.group(1) if m else None


def execute_command(cmd):
    t, udid, a = cmd["type"], cmd.get("device_udid"), cmd.get("args") or {}
    if t == "refresh":
        _info_cache.clear()
        return True, "Device cache refreshed"
    if t == "android_usb_to_wifi":
        if not udid:
            return False, "Select a USB-connected Android device"
        ip = a.get("ip") or _wifi_ip(udid)
        if not ip:
            return False, "Could not read the phone Wi-Fi IP. Is the phone on Wi-Fi?"
        port = a.get("port", "5555")
        rc, out = run([ADB, "-s", udid, "tcpip", port], timeout=20)
        if rc != 0:
            return False, out
        time.sleep(3)
        rc, out2 = run([ADB, "connect", f"{ip}:{port}"], timeout=20)
        ok = rc == 0 and "connected" in out2 and "cannot" not in out2
        return ok, f"{out}\n{out2}\n{'You can now unplug the USB cable.' if ok else ''}".strip()
    if t == "android_wifi_pair":
        ip, pair_port, code = a.get("ip"), a.get("pair_port"), a.get("code")
        if not (ip and pair_port and code):
            return False, "ip, pair_port and code are required"
        rc, out = run([ADB, "pair", f"{ip}:{pair_port}", code], timeout=30)
        if rc != 0 or "Successfully paired" not in out:
            return False, out
        if a.get("port"):
            _, out2 = run([ADB, "connect", f"{ip}:{a['port']}"], timeout=20)
            out += "\n" + out2
        return True, out
    if t == "android_wifi_connect":
        if not (a.get("ip") and a.get("port")):
            return False, "ip and port are required"
        rc, out = run([ADB, "connect", f"{a['ip']}:{a['port']}"], timeout=20)
        return rc == 0 and "connected" in out and "cannot" not in out, out
    if t == "android_disconnect":
        if not udid:
            return False, "Select a device"
        _known_wifi.discard(udid)          # user asked to disconnect: stop auto-reconnect
        rc, out = run([ADB, "disconnect", udid], timeout=15)
        return rc == 0, out
    if t == "android_stay_awake":
        if not udid:
            return False, "Select a device"
        _orig_settings.pop(udid, None)     # manual night mode is kept (not restored after a job)
        return night_mode(udid, os.getenv("ANDROID_APP_PACKAGE") or "com.mahendra.chargin", a.get("pin"))
    if t == "ios_prepare":
        return ios_prepare(udid)
    return False, f"Unknown command {t}"


def ios_prepare(udid):
    if not GO_IOS:
        return False, "GO_IOS_PATH is not configured on this node"
    os.environ["GO_IOS_PATH"] = GO_IOS
    if udid:
        os.environ["IOS_UDID"] = udid
    sys.path.insert(0, str(APPIUM_DIR))
    try:
        from utils import ios_device
        ios_device.GO_IOS = GO_IOS
        ios_device.UDID = udid or ios_device.UDID
        ok = ios_device.ensure_wda()
        if ok:
            return True, "iPhone ready: WebDriverAgent running on http://127.0.0.1:%s" % ios_device.WDA_PORT
        return False, ios_device.last_error or "WDA did not start (check signing / Developer Mode / trust)"
    except Exception as e:
        return False, f"iOS prepare failed: {e}"


# ------------------------------------------------------------------------------
# Heartbeat loop
# ------------------------------------------------------------------------------
def heartbeat_loop():
    while True:
        try:
            devices = android_devices() + ios_devices() + web_runner_devices()
            r = api("POST", "/api/agent/heartbeat", json={
                "devices": devices, "appium_status": appium_status(),
                "host_os": f"{_platform.system()} {_platform.release()}",
                "agent_version": AGENT_VERSION, "node_name": NODE_NAME,
            })
            if r.status_code == 401:
                log("Cockpit rejected AGENT_TOKEN (401). Re-issue the token in Device Lab.")
            elif r.ok:
                body = r.json()
                for cmd in body.get("commands", []):
                    log(f"Command #{cmd['id']}: {cmd['type']} {cmd.get('device_udid') or ''}")
                    res = execute_command(cmd)
                    ok, msg = res[0], res[1]
                    extra = res[2] if len(res) > 2 else {}
                    log(f"  -> {'OK' if ok else 'FAILED'}{' (with warnings)' if extra.get('warning') else ''}: {msg[:300]}")
                    api("POST", f"/api/agent/commands/{cmd['id']}/result",
                        json={"ok": ok, "message": msg[:5000], **extra})
                maybe_self_update(body.get("latest_agent_version"))
        except Exception as e:
            log(f"Heartbeat error: {e}")
        time.sleep(HEARTBEAT_SEC)


# ------------------------------------------------------------------------------
# Self-update: pull newer agent + test code from the Cockpit when idle
# ------------------------------------------------------------------------------
_update_failed_for = set()


def _ver(v):
    try:
        return tuple(int(x) for x in str(v).split("."))
    except Exception:
        return (0,)


def maybe_self_update(latest):
    if not latest or _ver(latest) <= _ver(AGENT_VERSION) or latest in _update_failed_for:
        return
    with _busy_lock:
        if _busy_udids:
            return                      # never update in the middle of a test run
    log(f"Updating agent {AGENT_VERSION} -> {latest} ...")
    try:
        import hashlib, io as _io
        r = api("GET", "/api/agent/bundle.zip", timeout=120)
        r.raise_for_status()
        req_file = APPIUM_DIR / "requirements.txt"
        old_req = hashlib.sha256(req_file.read_bytes()).hexdigest() if req_file.exists() else ""
        with zipfile.ZipFile(_io.BytesIO(r.content)) as zf:
            root = APPIUM_DIR.resolve()
            for m in zf.infolist():
                target = (APPIUM_DIR / m.filename).resolve()
                if m.is_dir() or not str(target).startswith(str(root)) or target.name == ".env":
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(m))
        new_req = hashlib.sha256(req_file.read_bytes()).hexdigest() if req_file.exists() else ""
        if new_req != old_req:
            log("requirements.txt changed -> pip install")
            run([PYTHON_BIN, "-m", "pip", "install", "--quiet", "-r", str(req_file)], timeout=900)
        log(f"Agent updated to {latest}. Restarting...")
    except Exception as e:
        _update_failed_for.add(latest)
        log(f"Self-update failed (will keep running {AGENT_VERSION}): {e}")
        return
    # Restart: the new start file loops on exit code 3; older start files get a respawn.
    if os.getenv("AGENT_RESTART_LOOP") == "1":
        os._exit(3)
    subprocess.Popen([sys.executable, str(Path(__file__).resolve())], cwd=str(APPIUM_DIR))
    os._exit(0)


# ------------------------------------------------------------------------------
# Job execution
# ------------------------------------------------------------------------------
class LogShipper:
    """Buffers pytest output and ships it every 2s. Exposes the server's abort flag."""

    def __init__(self, job_id):
        self.job_id, self.q, self.abort, self._stop = job_id, queue.Queue(), False, threading.Event()
        self.t = threading.Thread(target=self._loop, daemon=True)
        self.t.start()

    def write(self, line):
        self.q.put(line)

    def _flush(self):
        lines = []
        while not self.q.empty():
            lines.append(self.q.get_nowait())
        try:
            r = api("POST", f"/api/agent/jobs/{self.job_id}/log", json={"text": "".join(lines)}, timeout=20)
            if r.ok and r.json().get("abort"):
                self.abort = True
        except Exception as e:
            log(f"log ship error: {e}")

    def _loop(self):
        while not self._stop.is_set():
            time.sleep(2)
            self._flush()

    def close(self):
        self._stop.set()
        self.t.join(timeout=5)
        self._flush()


_module_cache = {}


def _has_module(name):
    """True when PYTHON_BIN (the pytest interpreter) can import `name`."""
    if name not in _module_cache:
        rc, _ = run([PYTHON_BIN, "-c", f"import {name}"], timeout=30)
        _module_cache[name] = rc == 0
    return _module_cache[name]


def run_job(job):
    job_id, udid, plat = job["job_id"], job["udid"], job["platform"]
    work = RUNS_DIR / str(job_id)
    shutil.rmtree(work, ignore_errors=True)
    (work / "shots").mkdir(parents=True)
    nodeids = [n for n in job.get("nodeids", []) if n]
    (work / "nodeids.txt").write_text("\n".join(nodeids), encoding="utf-8")
    shipper = LogShipper(job_id)
    shipper.write(f"[AGENT {NODE_NAME}] Job #{job_id} | {plat.upper()} device {udid} | {len(nodeids)} test(s)\n")

    job_pin = (job.get("env") or {}).get("DEVICE_UNLOCK_PIN")
    if plat == "android":
        ok, report, extra = night_mode(udid, (job.get("env") or {}).get("ANDROID_APP_PACKAGE"), job_pin)
        state = "FAILED" if not ok else ("WARNING" if extra.get("warning") else "OK")
        shipper.write(f"[AGENT] Night mode {state}: {report}\n")
        for c in extra.get("checks", []):
            if c.get("fix"):
                shipper.write(f"[AGENT]   Fix -> {c['name']}: {c['fix']}\n")
    elif plat == "ios":
        ok, msg = ios_prepare(udid)
        shipper.write(f"[AGENT] iOS prepare: {msg}\n")

    env = os.environ.copy()
    env.update({str(k): str(v) for k, v in (job.get("env") or {}).items()})
    env.update({"APPIUM_SERVER_URL": APPIUM_SERVER_URL, "PLATFORM": plat, "PYTHONUNBUFFERED": "1",
                "PYTHONIOENCODING": "utf-8"})
    env["ANDROID_UDID" if plat == "android" else "IOS_UDID"] = udid

    extra_args = []
    if _has_module("pytest_timeout"):
        extra_args += ["--timeout", str(job.get("per_test_timeout", 300))]
    else:
        shipper.write("[AGENT] WARNING: pytest-timeout not installed; a hung test can block the run\n")
    if job.get("reruns") and _has_module("pytest_rerunfailures"):
        extra_args += ["--reruns", str(job["reruns"])]

    def _cmd(attempt):
        sfx = "" if attempt == 0 else f"_{attempt}"
        return [PYTHON_BIN, "-m", "pytest", f"@{work / ('nodeids' + sfx + '.txt')}", "-p", "no:cacheprovider",
                "-v", "-rA", "--platform", plat,
                "--junitxml", str(work / f"junit{sfx}.xml"),
                "--results-json", str(work / f"results{sfx}.json"),
                "--artifacts-dir", str(work / "shots")] + extra_args

    deadline = time.time() + int(job.get("timeout_sec", 8 * 3600))
    error = None
    merged = {}                  # nodeid -> result, over all attempts
    remaining = list(nodeids)
    max_attempts = int(job.get("resume_attempts", 4))
    for attempt in range(max_attempts):
        if attempt:
            (work / f"nodeids_{attempt}.txt").write_text("\n".join(remaining), encoding="utf-8")
            shipper.write(f"\n[AGENT] pytest stopped early (crash or per-test timeout): resuming the remaining "
                          f"{len(remaining)} test(s), attempt {attempt + 1}/{max_attempts}\n")
        before = len(merged)
        error = _run_pytest(_cmd(attempt), env, shipper, deadline, udid, job_pin, plat)
        rj = work / ("results.json" if attempt == 0 else f"results_{attempt}.json")
        if rj.exists():
            try:
                for t in json.loads(rj.read_text(encoding="utf-8")).get("tests", []):
                    if t.get("nodeid"):
                        merged[t["nodeid"]] = t
            except Exception as e:
                shipper.write(f"[AGENT] results file unreadable: {e}\n")
        remaining = [n for n in remaining if n not in merged]
        if error or not remaining or len(merged) == before:
            break                 # aborted / out of time / all done / no progress (e.g. collection error)
    shipper.close()
    if plat == "android":
        restore_settings(udid)

    results = {"tests": list(merged.values()), "error": error}
    if not merged and not error:
        results["error"] = "pytest produced no results.json (collection error? see log)"
    elif remaining and not error:
        results["error"] = f"{len(remaining)} test(s) did not run: pytest kept stopping early (see log)"
    return _finish_job(job_id, work, results)


def _run_pytest(cmd, env, shipper, deadline, udid, job_pin, plat):
    """Run one pytest process, streaming its output. Returns an error string, or None."""
    error = None

    # Watchdog for long runs: every 2 min make sure the phone is still awake and unlocked
    keepalive_stop = threading.Event()

    def _keepalive():
        while not keepalive_stop.wait(120):
            if plat != "android":
                continue
            h = android_health(udid)
            if h["screen"] == "off" or keyguard_showing(udid):
                wake_and_unlock(udid, job_pin)
                shipper.write("[AGENT] Watchdog: screen was off -> woke and unlocked the phone\n")
            if h["charging"] is False and (h["battery_level"] or 100) < 20:
                shipper.write(f"[AGENT] Watchdog WARNING: battery {h['battery_level']}% and not charging\n")
    threading.Thread(target=_keepalive, daemon=True).start()
    shipper.write("$ " + " ".join(cmd[1:]) + "\n")
    try:
        proc = subprocess.Popen(cmd, cwd=str(APPIUM_DIR), env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, encoding="utf-8", errors="replace", creationflags=_NO_WINDOW)
        reader_q = queue.Queue()
        threading.Thread(target=lambda: [reader_q.put(l) for l in iter(proc.stdout.readline, "")] + [reader_q.put(None)],
                         daemon=True).start()
        while True:
            try:
                line = reader_q.get(timeout=1)
            except queue.Empty:
                line = ""
            if line is None:
                break
            if line:
                shipper.write(line)
            if shipper.abort:
                error = "Aborted by user"
                shipper.write("\n[AGENT] Abort requested -> terminating pytest\n")
                proc.terminate()
            if time.time() > deadline:
                error = "Run exceeded the maximum allowed time"
                shipper.write(f"\n[AGENT] {error} -> terminating pytest\n")
                proc.terminate()
        proc.wait(timeout=60)
        shipper.write(f"\n[AGENT] pytest exited with code {proc.returncode}\n")
    except Exception as e:
        error = f"Agent failed to run pytest: {e}"
        shipper.write(f"[AGENT] {error}\n")
    finally:
        keepalive_stop.set()
    return error


def _finish_job(job_id, work, results):
    """Zip the screenshots and upload the results of a job (all resume attempts merged)."""
    zpath = work / "shots.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in (work / "shots").glob("*.png"):
            zf.write(p, p.name)

    files = {"shots": ("shots.zip", zpath.open("rb"), "application/zip")}
    if (work / "junit.xml").exists():
        files["junit"] = ("junit.xml", (work / "junit.xml").open("rb"), "application/xml")
    for attempt in range(5):
        try:
            r = api("POST", f"/api/agent/jobs/{job_id}/result", data={"results": json.dumps(results)},
                    files=files, timeout=300)
            if r.ok:
                log(f"Job #{job_id} uploaded ({len(results['tests'])} results)")
                break
            log(f"Upload failed HTTP {r.status_code}: {r.text[:200]}")
        except Exception as e:
            log(f"Upload error: {e}")
        for f in files.values():
            f[1].seek(0)
        time.sleep(10 * (attempt + 1))
    for f in files.values():
        f[1].close()


# ------------------------------------------------------------------------------
# Headed web (Robot Framework) runs in this PC's visible Chrome
# ------------------------------------------------------------------------------
WEB_RUNNER = os.getenv("WEB_RUNNER", "1") != "0"
ROBOT_PYTHON = os.getenv("ROBOT_PYTHON", PYTHON_BIN)
ROBOT_REQS = ["robotframework>=7.0", "robotframework-seleniumlibrary>=6.3.0", "selenium>=4.20.0"]
_chrome_cache = {"t": 0, "dev": None}


def _chrome_path():
    if os.name == "nt":
        for base in (os.getenv("PROGRAMFILES"), os.getenv("PROGRAMFILES(X86)"), os.getenv("LOCALAPPDATA")):
            if base:
                p = Path(base) / "Google" / "Chrome" / "Application" / "chrome.exe"
                if p.exists():
                    return str(p)
        return None
    if _platform.system() == "Darwin":
        p = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        return str(p) if p.exists() else None
    if not (os.getenv("DISPLAY") or os.getenv("WAYLAND_DISPLAY")):
        return None                                   # no screen -> nothing to watch
    return shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")


def _chrome_version(path):
    if os.name == "nt":
        rc, out = run(["reg", "query", r"HKCU\Software\Google\Chrome\BLBeacon", "/v", "version"], timeout=10)
        m = re.search(r"version\s+REG_SZ\s+([\d.]+)", out or "")
        if m:
            return m.group(1)
        vers = sorted((d.name for d in Path(path).parent.iterdir() if d.is_dir() and re.match(r"^\d+\.\d+", d.name)),
                      key=lambda v: [int(x) for x in re.findall(r"\d+", v)], reverse=True)
        return vers[0] if vers else ""
    rc, out = run([path, "--version"], timeout=10)
    m = re.search(r"([\d.]{4,})", out or "")
    return m.group(1) if m else ""


def web_runner_devices():
    """'Chrome on this PC' as a device, so the Orchestrator can send a headed web run here."""
    if not WEB_RUNNER:
        return []
    if time.time() - _chrome_cache["t"] > 600:
        path = _chrome_path()
        ver = _chrome_version(path).split(".")[0] if path else ""
        _chrome_cache["dev"] = None if not path else {
            "udid": f"chrome-{NODE_NAME}"[:120], "platform": "web", "model": f"Chrome {ver}".strip(),
            "os_version": f"{_platform.system()} {_platform.release()}", "connection": "local"}
        _chrome_cache["t"] = time.time()
    return [_chrome_cache["dev"]] if _chrome_cache["dev"] else []


def _ensure_robot(shipper):
    def ok():
        rc, _ = run([ROBOT_PYTHON, "-c", "import robot, SeleniumLibrary, selenium"], timeout=60)
        return rc == 0
    if ok():
        return True
    shipper.write("[AGENT] Robot Framework is not installed on this PC yet -> installing (one time, about a minute)...\n")
    rc, out = run([ROBOT_PYTHON, "-m", "pip", "install", "--quiet", *ROBOT_REQS], timeout=900)
    if rc != 0:
        shipper.write(f"[AGENT] pip install failed:\n{out[-2000:]}\n")
        return False
    return ok()


def _safe_extract(zf, dest):
    root = dest.resolve()
    for m in zf.infolist():
        target = (dest / m.filename).resolve()
        if m.is_dir() or not target.is_relative_to(root):
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(zf.read(m))


def run_robot_job(job):
    """Headed web job: run the server's Robot suite in a visible Chrome on this PC."""
    import io as _io
    job_id = job["job_id"]
    work = RUNS_DIR / f"web_{job_id}"
    shutil.rmtree(work, ignore_errors=True)
    code, out = work / "code", work / "out"
    out.mkdir(parents=True)
    shipper = LogShipper(job_id)
    shipper.write(f"[AGENT {NODE_NAME}] Job #{job_id} | headed Chrome on this PC | {job.get('suite')} | "
                  f"{len(job.get('test_patterns') or [])} test(s)\n")
    results, rc = {"tests": [], "error": None}, None
    try:
        r = api("GET", f"/api/agent/jobs/{job_id}/bundle.zip", timeout=120)
        r.raise_for_status()
        with zipfile.ZipFile(_io.BytesIO(r.content)) as zf:
            _safe_extract(zf, code)
        if not _ensure_robot(shipper):
            raise RuntimeError("Robot Framework could not be installed on this PC")
        suite = (code / job["suite"]).resolve()
        if not suite.is_relative_to(code.resolve()) or not suite.exists():
            raise RuntimeError(f"Suite {job['suite']} missing from the code bundle")
        cmd = [ROBOT_PYTHON, "-m", "robot", "--outputdir", str(out), "--output", "output.xml",
               "--log", "log.html", "--report", "robot_report.html"]
        for lst in (code / "resources" / "ScreenshotOnPassListener.py", code / "_cockpit" / "robot_live_listener.py"):
            if lst.exists():
                cmd += ["--listener", str(lst)]
        for v in job.get("variables") or []:
            cmd += ["--variable", str(v)]
        for t in job.get("test_patterns") or []:
            cmd += ["--test", str(t)]
        cmd.append(str(suite))
        env = os.environ.copy()
        env.update({"PYTHONUNBUFFERED": "1", "CREATED_STATIONS_DIR": str(code / "results")})
        env.pop("PYTHONIOENCODING", None)          # robot's console writer recurses with it set on Windows
        if job.get("e2e"):
            # E2E (CMS + App): the suite drives this phone over adb next to the browser
            env["ANDROID_UDID"] = str(job.get("udid") or "")
            env["APPIUM_DIR"] = str(code / "Appium")
            pin = (job.get("env") or {}).get("DEVICE_UNLOCK_PIN")
            if pin:
                env["CIA_DEVICE_UNLOCK_PIN"] = str(pin)
            shipper.write(f"[AGENT] E2E: phone {job.get('udid')} + browser on this PC\n")
        shown = [a.split(":", 1)[0] + ":***" if ":" in a and a.split(":", 1)[0].upper().endswith("PASSWORD") else a
                 for a in cmd[1:]]
        shipper.write("$ " + " ".join(shown) + "\n")
        deadline = time.time() + int(job.get("timeout_sec", 3600))
        proc = subprocess.Popen(cmd, cwd=str(code), env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, encoding="utf-8", errors="replace", creationflags=_NO_WINDOW)
        reader_q = queue.Queue()
        threading.Thread(target=lambda: [reader_q.put(l) for l in iter(proc.stdout.readline, "")] + [reader_q.put(None)],
                         daemon=True).start()
        while True:
            try:
                line = reader_q.get(timeout=1)
            except queue.Empty:
                line = ""
            if line is None:
                break
            if line:
                shipper.write(line)
            if shipper.abort and proc.poll() is None:
                results["error"] = "Aborted by user"
                shipper.write("\n[AGENT] Abort requested -> stopping robot\n")
                proc.terminate()
            if time.time() > deadline and proc.poll() is None:
                results["error"] = "Run exceeded the maximum allowed time"
                proc.terminate()
        rc = proc.wait(timeout=60)
        shipper.write(f"\n[AGENT] robot exited with code {rc}\n")
    except Exception as e:
        results["error"] = f"Headed run failed on this PC: {e}"
        shipper.write(f"[AGENT] {results['error']}\n")
    shipper.close()
    results["rc"] = rc

    zpath = work / "artifacts.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in (out.iterdir() if out.exists() else []):
            if p.is_file() and p.suffix.lower() in (".xml", ".html", ".png", ".jpg", ".jpeg"):
                zf.write(p, p.name)
    data = {"results": json.dumps(results)}
    ledger = code / "results" / f"created_stations_{job.get('client', '')}.json"
    if ledger.exists():
        data["ledger"] = ledger.read_text(encoding="utf-8", errors="replace")
    tickets = code / "results" / "created_support_tickets.txt"
    if job.get("e2e") and tickets.exists():
        data["support_tickets"] = tickets.read_text(encoding="utf-8", errors="replace")
    for attempt in range(5):
        try:
            with zpath.open("rb") as fh:
                r = api("POST", f"/api/agent/jobs/{job_id}/result", data=data,
                        files={"artifacts": ("artifacts.zip", fh, "application/zip")}, timeout=300)
            if r.ok:
                log(f"Job #{job_id} (headed web) uploaded, robot rc={rc}")
                break
            log(f"Upload failed HTTP {r.status_code}: {r.text[:200]}")
        except Exception as e:
            log(f"Upload error: {e}")
        time.sleep(10 * (attempt + 1))
    shutil.rmtree(code, ignore_errors=True)        # the bundle holds the CMS config; do not keep it on the PC


def job_loop():
    while True:
        try:
            r = api("POST", "/api/agent/jobs/next", json={})
            job = r.json().get("job") if r.ok else None
            if job:
                log(f"Claimed job #{job['job_id']} ({job['platform']} on {job['udid']})")
                with _busy_lock:
                    _busy_udids.add(job["udid"])
                try:
                    if job.get("platform") == "web":
                        run_robot_job(job)
                    else:
                        run_job(job)
                finally:
                    with _busy_lock:
                        _busy_udids.discard(job["udid"])
                continue
        except Exception as e:
            log(f"Job poll error: {e}")
        time.sleep(JOB_POLL_SEC)


def main():
    if not AGENT_TOKEN:
        sys.exit("AGENT_TOKEN is not set. Create a node in Cockpit -> Device Lab -> Add Node and put the token in Appium/device_agent/.env")
    RUNS_DIR.mkdir(exist_ok=True)
    log(f"ElectreeFi Device Agent {AGENT_VERSION} | node '{NODE_NAME}' -> {COCKPIT_URL}")
    ensure_go_ios()
    log(f"adb: {ADB} | go-ios: {GO_IOS or 'disabled'} | Appium: {APPIUM_SERVER_URL} (starting up; Device Lab shows the live status)")
    keep_pc_awake()     # ES_CONTINUOUS applies to this (main) thread, which runs job_loop forever
    threading.Thread(target=heartbeat_loop, daemon=True).start()
    job_loop()


if __name__ == "__main__":
    main()
