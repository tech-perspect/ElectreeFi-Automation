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

AGENT_VERSION = "1.0.0"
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
        devs.append({
            "udid": serial, "platform": "android", "model": model or serial,
            "os_version": info["os_version"],
            "connection": "wifi" if (":" in serial or "_adb-tls-connect" in serial) else "usb",
        })
    return devs


def ios_devices():
    if not GO_IOS or not Path(GO_IOS).exists():
        return []
    rc, out = run([GO_IOS, "list"], timeout=15)
    if rc != 0 or not out:
        return []
    try:
        data = json.loads(out.strip().splitlines()[-1])
    except Exception:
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
                     "os_version": _info_cache[udid]["os_version"], "connection": "usb"})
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
        rc, out = run([ADB, "disconnect", udid], timeout=15)
        return rc == 0, out
    if t == "android_stay_awake":
        if not udid:
            return False, "Select a device"
        rc, out = run([ADB, "-s", udid, "shell", "svc", "power", "stayon", "true"], timeout=15)
        return rc == 0, out or "Screen will stay on while charging/connected"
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
        if not ios_device.wda_installed():
            return False, "WebDriverAgent is not installed on the iPhone. Install the signed WDA IPA first (see DEVICE_LAB_SETUP.md)."
        ok = ios_device.ensure_wda()
        return ok, "WebDriverAgent running on http://127.0.0.1:%s" % ios_device.WDA_PORT if ok else "WDA did not start (check signing / Developer Mode / trust)"
    except Exception as e:
        return False, f"iOS prepare failed: {e}"


# ------------------------------------------------------------------------------
# Heartbeat loop
# ------------------------------------------------------------------------------
def heartbeat_loop():
    while True:
        try:
            devices = android_devices() + ios_devices()
            r = api("POST", "/api/agent/heartbeat", json={
                "devices": devices, "appium_status": appium_status(),
                "host_os": f"{_platform.system()} {_platform.release()}",
                "agent_version": AGENT_VERSION, "node_name": NODE_NAME,
            })
            if r.status_code == 401:
                log("Cockpit rejected AGENT_TOKEN (401). Re-issue the token in Device Lab.")
            elif r.ok:
                for cmd in r.json().get("commands", []):
                    log(f"Command #{cmd['id']}: {cmd['type']} {cmd.get('device_udid') or ''}")
                    ok, msg = execute_command(cmd)
                    log(f"  -> {'OK' if ok else 'FAILED'}: {msg[:300]}")
                    api("POST", f"/api/agent/commands/{cmd['id']}/result", json={"ok": ok, "message": msg[:5000]})
        except Exception as e:
            log(f"Heartbeat error: {e}")
        time.sleep(HEARTBEAT_SEC)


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

    if plat == "android":
        run([ADB, "-s", udid, "shell", "svc", "power", "stayon", "true"], timeout=10)
        run([ADB, "-s", udid, "shell", "input", "keyevent", "KEYCODE_WAKEUP"], timeout=10)
    elif plat == "ios":
        ok, msg = ios_prepare(udid)
        shipper.write(f"[AGENT] iOS prepare: {msg}\n")

    env = os.environ.copy()
    env.update({str(k): str(v) for k, v in (job.get("env") or {}).items()})
    env.update({"APPIUM_SERVER_URL": APPIUM_SERVER_URL, "PLATFORM": plat, "PYTHONUNBUFFERED": "1",
                "PYTHONIOENCODING": "utf-8"})
    env["ANDROID_UDID" if plat == "android" else "IOS_UDID"] = udid

    cmd = [PYTHON_BIN, "-m", "pytest", f"@{work / 'nodeids.txt'}", "-p", "no:cacheprovider", "-v", "-rA",
           "--platform", plat,
           "--junitxml", str(work / "junit.xml"),
           "--results-json", str(work / "results.json"),
           "--artifacts-dir", str(work / "shots")]
    if _has_module("pytest_timeout"):
        cmd += ["--timeout", str(job.get("per_test_timeout", 300))]
    else:
        shipper.write("[AGENT] WARNING: pytest-timeout not installed; a hung test can block the run\n")
    if job.get("reruns") and _has_module("pytest_rerunfailures"):
        cmd += ["--reruns", str(job["reruns"])]

    deadline = time.time() + int(job.get("timeout_sec", 8 * 3600))
    error = None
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
        shipper.close()

    results = {"tests": [], "error": error}
    rj = work / "results.json"
    if rj.exists():
        try:
            results["tests"] = json.loads(rj.read_text(encoding="utf-8")).get("tests", [])
        except Exception as e:
            results["error"] = results["error"] or f"results.json unreadable: {e}"
    elif not error:
        results["error"] = "pytest produced no results.json (collection error? see log)"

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
    log(f"adb: {ADB} | go-ios: {GO_IOS or 'disabled'} | Appium: {APPIUM_SERVER_URL} ({appium_status()})")
    threading.Thread(target=heartbeat_loop, daemon=True).start()
    job_loop()


if __name__ == "__main__":
    main()
