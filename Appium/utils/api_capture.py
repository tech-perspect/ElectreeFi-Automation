"""Starts/stops mitmdump to capture the iPhone app's API traffic (phone Wi-Fi proxy -> this PC)."""
import json
import os
import socket
import subprocess
import time
from pathlib import Path

from config import config  # noqa: F401  (loads .env)

BASE_DIR = Path(__file__).resolve().parent.parent
MITMDUMP = BASE_DIR / "tools" / "mitm-venv" / "Scripts" / "mitmdump.exe"
ADDON = BASE_DIR / "tools" / "mitm_capture_addon.py"
PORT = int(os.getenv("CAPTURE_PROXY_PORT", "8080"))
_NO_WINDOW = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0


def pc_lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


class ApiCapture:
    def __init__(self, out_file: Path, hosts=("m-devsecops.com", "mahindra.com", "techperspect.com")):
        self.out_file = out_file
        self.hosts = hosts
        self.proc = None

    def start(self):
        self.out_file.parent.mkdir(parents=True, exist_ok=True)
        self.out_file.write_text("", encoding="utf-8")
        env = dict(os.environ, CAPTURE_FILE=str(self.out_file), CAPTURE_HOSTS=",".join(self.hosts))
        log = open(self.out_file.with_suffix(".mitm.log"), "w", encoding="utf-8")
        self.proc = subprocess.Popen(
            [str(MITMDUMP), "--listen-host", "0.0.0.0", "--listen-port", str(PORT),
             "-s", str(ADDON), "--set", "termlog_verbosity=warn", "--set", "flow_detail=0"],
            stdout=log, stderr=subprocess.STDOUT, env=env, creationflags=_NO_WINDOW)
        time.sleep(2.5)
        return self.proc.poll() is None

    def stop(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=10)
            except Exception:
                self.proc.kill()

    def records(self):
        if not self.out_file.exists():
            return []
        out = []
        for line in self.out_file.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(line))
            except ValueError:
                pass
        return out
