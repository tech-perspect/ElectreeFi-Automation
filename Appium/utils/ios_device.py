"""Thin wrapper around go-ios (ios.exe) for driving a real iPhone from Windows."""
import json
import os
import subprocess
import time
import urllib.request
from pathlib import Path

from config import config  # noqa: F401  (loads .env)

GO_IOS = os.getenv("GO_IOS_PATH", r"D:\ElectreeFi\appium\tools\go-ios\ios.exe")
UDID = os.getenv("IOS_UDID", "")
WDA_BUNDLE_ID = os.getenv("WDA_BUNDLE_ID", "com.facebook.WebDriverAgentRunner.xctrunner")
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


def ensure_wda(wait=60):
    """Start WebDriverAgent on the phone via go-ios and forward its port to localhost."""
    if wda_status():
        return True
    if not ensure_tunnel():
        return False
    _spawn("wda", "runwda", f"--bundleid={WDA_BUNDLE_ID}", f"--testrunnerbundleid={WDA_BUNDLE_ID}",
           "--xctestconfig=WebDriverAgentRunner.xctest")
    _spawn("forward", "forward", str(WDA_PORT), "8100")
    deadline = time.time() + wait
    while time.time() < deadline:
        time.sleep(2)
        if wda_status():
            return True
    return False


def wda_installed():
    try:
        code, out, _ = _run("apps", "--list", timeout=30)
        return WDA_BUNDLE_ID in out
    except Exception:
        return False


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
