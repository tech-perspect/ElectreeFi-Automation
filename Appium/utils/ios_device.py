"""Thin wrapper around go-ios (ios.exe) for driving a real iPhone from Windows."""
import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

from config import config  # noqa: F401  (loads .env)

_TOOLS_DIR = Path(__file__).resolve().parent.parent / "tools" / "go-ios"
GO_IOS = os.getenv("GO_IOS_PATH") or str(_TOOLS_DIR / ("ios.exe" if os.name == "nt" else "ios"))
DDI_DIR = Path(os.getenv("IOS_DDI_DIR") or (_TOOLS_DIR / "devimages"))
UDID = os.getenv("IOS_UDID", "")
WDA_BUNDLE_ID = os.getenv("WDA_BUNDLE_ID", "")   # empty = auto-detect *WebDriverAgentRunner.xctrunner on the phone
WDA_PORT = int(os.getenv("WDA_PORT", "8100"))
WDA_URL = f"http://127.0.0.1:{WDA_PORT}"

_NO_WINDOW = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
_BACKGROUND = {}  # name -> Popen of long-running helpers (tunnel, wda, forward)


def _run(*args, timeout=60):
    cmd = [GO_IOS, *args]
    if UDID and args and args[0] not in ("list", "tunnel"):
        cmd.append(f"--udid={UDID}")
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                          check=False, creationflags=_NO_WINDOW)
    return proc.returncode, proc.stdout or "", proc.stderr or ""


def _spawn(name, *args):
    """Start a long-running go-ios command once; reuse it while it is alive."""
    p = _BACKGROUND.get(name)
    if p and p.poll() is None:
        return p
    cmd = [GO_IOS, *args]
    if UDID:
        cmd.append(f"--udid={UDID}")
    log_dir = Path(__file__).resolve().parent.parent / "reports" / "ios_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    out = open(log_dir / f"{name}.log", "a", encoding="utf-8")
    p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, creationflags=_NO_WINDOW)
    _BACKGROUND[name] = p
    return p


def list_devices():
    try:
        code, out, _ = _run("list", timeout=15)
        data = json.loads(out.strip().splitlines()[-1]) if out.strip() else {}
        devs = data.get("deviceList", [])
        return [d if isinstance(d, str) else d.get("Udid", "") for d in devs]
    except Exception:
        return []


def device_connected():
    devs = list_devices()
    return (UDID in devs) if UDID else bool(devs)


def device_info():
    try:
        code, out, _ = _run("info", timeout=20)
        for line in reversed(out.strip().splitlines()):
            if line.startswith("{") and "ProductVersion" in line:
                return json.loads(line)
    except Exception:
        pass
    return {}


def tunnel_running():
    try:
        code, out, _ = _run("tunnel", "ls", timeout=10)
        return UDID in out if UDID else '"udid"' in out
    except Exception:
        return False


def ensure_tunnel(wait=15):
    """iOS 17+ needs a tunnel for XCTest/instruments. Userspace mode needs no admin rights."""
    if tunnel_running():
        return True
    _spawn("tunnel", "tunnel", "start", "--userspace")
    deadline = time.time() + wait
    while time.time() < deadline:
        time.sleep(1.5)
        if tunnel_running():
            return True
    return False


def wda_status():
    try:
        with urllib.request.urlopen(f"{WDA_URL}/status", timeout=3) as r:
            return json.loads(r.read().decode())
    except Exception:
        return None


last_error = ""   # human-readable reason of the last failed ensure_* call (shown in Device Lab)


def ddi_mounted():
    try:
        _, out, err = _run("image", "list", timeout=20)
        return '"image signature"' in (out + err)        # prints "msg":"none" when nothing is mounted
    except Exception:
        return False


def ensure_ddi():
    """iOS 17+: the Developer Disk Image must be mounted (again after every iPhone reboot) or
    testmanagerd / WDA are not available. go-ios downloads the matching image itself."""
    global last_error
    if ddi_mounted():
        return True
    DDI_DIR.mkdir(parents=True, exist_ok=True)
    try:
        _, out, err = _run("image", "auto", f"--basedir={DDI_DIR}", timeout=240)
    except Exception as e:
        last_error = f"Could not mount the Developer Disk Image: {e}"
        return False
    txt = out + err
    if "success mounting" in txt or "already mounted" in txt.lower() or ddi_mounted():
        return True
    if "DeviceLocked" in txt:
        last_error = "The iPhone is locked. Unlock it (and keep it unlocked), then click Prepare iOS again."
    else:
        last_error = "Could not mount the Developer Disk Image: " + (txt.strip().splitlines() or ["no output"])[-1][:300]
    return False


def wda_bundle():
    """The WDA runner bundle id installed on the phone (a re-signed WDA gets the team's prefix)."""
    if WDA_BUNDLE_ID:
        return WDA_BUNDLE_ID
    try:
        _, out, _ = _run("apps", "--list", timeout=30)
    except Exception:
        return ""
    for line in out.splitlines():
        bid = line.strip().split(" ")[0]
        if bid.endswith("WebDriverAgentRunner.xctrunner"):
            return bid
    return ""


def _free_stale_forward_port():
    """Stop any leftover go-ios forwarder already listening on WDA_PORT."""
    p = _BACKGROUND.get("forward")
    if p and p.poll() is None:
        return
    try:
        if os.name == "nt":
            out = subprocess.check_output(
                ["netstat", "-ano", "-p", "tcp"],
                text=True, creationflags=_NO_WINDOW, stderr=subprocess.DEVNULL, timeout=10,
            )
            pids = set()
            for line in out.splitlines():
                parts = line.split()
                if len(parts) >= 5 and parts[3] == "LISTENING" and parts[1].endswith(f":{WDA_PORT}"):
                    if parts[4].isdigit():
                        pids.add(parts[4])
            for pid in pids:
                tl = subprocess.run(
                    ["tasklist", "/FI", f"PID eq {pid}", "/FO", "CSV", "/NH"],
                    capture_output=True, text=True, creationflags=_NO_WINDOW, timeout=10,
                )
                if "ios.exe" in (tl.stdout or "").lower():
                    subprocess.run(["taskkill", "/PID", pid, "/F"], capture_output=True, creationflags=_NO_WINDOW)
        else:
            subprocess.run(["pkill", "-f", f"forward {WDA_PORT} 8100"], capture_output=True, timeout=5)
    except Exception:
        pass


def ensure_wda(wait=90):
    """Start WebDriverAgent on the phone via go-ios and forward its port to localhost."""
    global last_error
    last_error = ""
    if wda_status():
        return True
    if not ensure_ddi():
        return False
    if not ensure_tunnel():
        last_error = "The go-ios tunnel did not start (is Apple Devices / iTunes installed and the phone trusted?)"
        return False
    bid = wda_bundle()
    if not bid:
        last_error = "WebDriverAgent is not installed on the iPhone. Install the signed WDA IPA first (see DEVICE_LAB_SETUP.md)."
        return False
    _free_stale_forward_port()
    _spawn("wda", "runwda", f"--bundleid={bid}", f"--testrunnerbundleid={bid}",
           "--xctestconfig=WebDriverAgentRunner.xctest")
    _spawn("forward", "forward", str(WDA_PORT), "8100")
    deadline = time.time() + wait
    while time.time() < deadline:
        time.sleep(2)
        if wda_status():
            return True
    last_error = ("WebDriverAgent did not answer. Look at the iPhone: unlock it and enter the passcode / allow "
                  "UI Automation if asked, then click Prepare iOS again.")
    return False


def wda_installed():
    return bool(wda_bundle())


def screenshot(dest: Path) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        _run("screenshot", f"--output={dest}", timeout=30)
        return dest.exists() and dest.stat().st_size > 2000
    except Exception:
        return False


def launch(bundle_id):
    return _run("launch", bundle_id, timeout=60)[0] == 0


def kill(bundle_id):
    return _run("kill", bundle_id, timeout=30)[0] == 0


def uninstall(bundle_id):
    return _run("uninstall", bundle_id, timeout=120)[0] == 0


def crash_files():
    """Names of crash / diagnostic reports currently on the iPhone (go-ios 'crash ls')."""
    try:
        code, out, _ = _run("crash", "ls", timeout=40)
        for line in reversed(out.strip().splitlines()):
            if line.startswith("{") and '"files"' in line:
                return json.loads(line).get("files", [])
    except Exception:
        pass
    return []


def copy_crash(name, dest_dir):
    """Copy one crash report from the iPhone; returns the local path or None."""
    dest = Path(dest_dir)
    dest.mkdir(parents=True, exist_ok=True)
    try:
        _run("crash", "cp", name, str(dest), timeout=60)
    except Exception:
        return None
    local = dest / Path(name).name
    if local.exists():
        return local
    hits = list(dest.rglob(Path(name).name))
    return hits[0] if hits else None


def crash_is_app(name, bundle_id, tmp_dir=None):
    """True if the crash report `name` belongs to `bundle_id` (reads the .ips JSON header)."""
    if not name.endswith(".ips"):
        return False
    tmp = Path(tmp_dir or (Path(__file__).resolve().parent.parent / "reports" / "ios_crashes" / "_check"))
    local = copy_crash(name, tmp)
    if not local:
        return False
    try:
        head = local.read_text(encoding="utf-8", errors="replace").split("\n", 1)[0]
        return json.loads(head).get("bundleID") == bundle_id
    except Exception:
        return False


def install(ipa_path):
    code, out, err = _run("install", f"--path={ipa_path}", timeout=600)
    return code == 0 and "installation successful" in (out + err)
