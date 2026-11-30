"""Minimal W3C client for WebDriverAgent running on a real iPhone (no macOS/Appium server needed)."""
import base64
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

from utils.ios_device import WDA_URL


class WDAError(Exception):
    pass


class WDASession:
    def __init__(self, bundle_id: str, base_url: str = WDA_URL):
        self.base = base_url.rstrip("/")
        r = requests.post(f"{self.base}/session", json={
            "capabilities": {"alwaysMatch": {"bundleId": bundle_id, "shouldWaitForQuiescence": False}}
        }, timeout=90)
        body = r.json()
        self.sid = body.get("sessionId") or body.get("value", {}).get("sessionId")
        if not self.sid:
            raise WDAError(f"Could not start WDA session: {body}")
        self.url = f"{self.base}/session/{self.sid}"

    # --- low level -------------------------------------------------------
    def _req(self, method, path, payload=None, timeout=60):
        r = requests.request(method, f"{self.url}{path}", json=payload, timeout=timeout)
        try:
            return r.json().get("value")
        except ValueError:
            return None

    def close(self):
        try:
            requests.delete(self.url, timeout=15)
        except Exception:
            pass

    # --- elements --------------------------------------------------------
    def find_all(self, predicate: str):
        val = self._req("POST", "/elements", {"using": "predicate string", "value": predicate}) or []
        return [list(e.values())[0] for e in val if isinstance(e, dict)]

    def find(self, predicate: str, timeout: float = 10):
        deadline = time.time() + timeout
        while True:
            els = [e for e in self.find_all(predicate) if self.is_visible(e)]
            if els:
                return els[0]
            if time.time() >= deadline:
                return None
            time.sleep(0.7)

    def is_visible(self, el):
        return bool(self._req("GET", f"/element/{el}/displayed"))

    def click(self, el):
        self._req("POST", f"/element/{el}/click", {})

    def type(self, el, text: str):
        self._req("POST", f"/element/{el}/clear", {})
        self._req("POST", f"/element/{el}/value", {"text": text, "value": list(text)})

    def attr(self, el, name):
        return self._req("GET", f"/element/{el}/attribute/{name}")

    def hide_keyboard(self):
        self._req("POST", "/wda/keyboard/dismiss", {})

    def rect(self, el):
        r = self._req("GET", f"/element/{el}/rect") or {}
        return {k: int(r.get(k, 0)) for k in ("x", "y", "width", "height")}

    def tap_xy(self, x, y):
        self._req("POST", "/actions", {"actions": [{"type": "pointer", "id": "finger1", "parameters": {"pointerType": "touch"},
                                                     "actions": [{"type": "pointerMove", "duration": 0, "x": int(x), "y": int(y)},
                                                                 {"type": "pointerDown", "button": 0},
                                                                 {"type": "pause", "duration": 80},
                                                                 {"type": "pointerUp", "button": 0}]}]})

    def swipe(self, x1, y1, x2, y2, duration=0.4):
        self._req("POST", "/wda/dragfromtoforduration",
                  {"fromX": x1, "fromY": y1, "toX": x2, "toY": y2, "duration": duration})

    def window_size(self):
        r = self._req("GET", "/window/size") or {}
        return int(r.get("width", 390)), int(r.get("height", 844))

    def background(self, seconds=3):
        self._req("POST", "/wda/deactivateApp", {"duration": seconds}, timeout=seconds + 30)

    # --- alerts ----------------------------------------------------------
    def alert_text(self):
        val = self._req("GET", "/alert/text")
        return val if isinstance(val, str) else None  # WDA returns an error object when no alert is open

    def alert_buttons(self):
        return self._req("GET", "/wda/alert/buttons") or []

    def alert_click(self, name):
        self._req("POST", "/alert/accept", {"name": name})

    # --- page ------------------------------------------------------------
    def source(self) -> str:
        return self._req("GET", "/source", timeout=90) or ""

    def visible_labels(self, limit=40):
        """Labels/values on screen - logged when a step cannot find its element."""
        out = []
        try:
            root = ET.fromstring(self.source())
            for n in root.iter():
                if n.get("visible") != "true":
                    continue
                txt = n.get("label") or n.get("value") or n.get("name")
                if txt and txt not in out:
                    out.append(f"{n.tag.replace('XCUIElementType', '')}:{txt}")
        except Exception:
            pass
        return out[:limit]

    def screenshot(self, dest: Path) -> bool:
        b64 = self._req("GET", "/screenshot", timeout=60)
        if not b64:
            return False
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(base64.b64decode(b64))
        return True
