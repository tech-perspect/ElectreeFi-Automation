import os
import sys
import time
import subprocess
from pathlib import Path

if sys.platform == "win32":
    try:
        import win32gui
        import win32con
    except ImportError:
        win32gui = None
        win32con = None

SIMULATOR_EXE = r"\\192.168.1.159\sdk\Amit Sheoran\OCPP Simulator\TP.OCPP.Simulator.exe"
WINDOW_TITLE_KEYWORD = "OCPP 1.6 Charger Simulator"


class OCPPSimulatorController:
    """Controls the Windows OCPP 1.6 Charger Simulator via Win32 messages."""

    def __init__(self, exe_path: str = SIMULATOR_EXE):
        self.exe_path = exe_path
        self.hwnd = None

    def find_window(self):
        """Finds the OCPP Simulator window handle."""
        if not win32gui:
            return None
        found = []

        def enum_cb(h, acc):
            if WINDOW_TITLE_KEYWORD in win32gui.GetWindowText(h):
                acc.append(h)

        win32gui.EnumWindows(enum_cb, found)
        self.hwnd = found[0] if found else None
        return self.hwnd

    def is_running(self) -> bool:
        """Returns True if OCPP simulator window exists."""
        return self.find_window() is not None

    def launch(self, timeout: int = 15) -> bool:
        """Launches the simulator executable if not already running."""
        if self.is_running():
            return True
        if not os.path.exists(self.exe_path):
            return False
        subprocess.Popen([self.exe_path], cwd=str(Path(self.exe_path).parent))
        for _ in range(timeout):
            time.sleep(1)
            if self.find_window():
                return True
        return False

    def click_button(self, button_text: str) -> bool:
        """Finds a child button by text and sends a click message."""
        if not self.hwnd:
            self.find_window()
        if not self.hwnd or not win32gui:
            return False
        children = []
        win32gui.EnumChildWindows(self.hwnd, lambda h, acc: acc.append(h), children)
        for c in children:
            if win32gui.GetWindowText(c).strip().lower() == button_text.strip().lower():
                win32gui.SendMessage(c, win32con.BM_CLICK, 0, 0)
                return True
        return False

    def send_heartbeat(self):
        """Sends a Heartbeat notification."""
        self.click_button("HeartBeat")

    def send_boot_notification(self):
        """Sends a BootNotification message."""
        self.click_button("Boot Notification")
