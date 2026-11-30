import subprocess
from pathlib import Path
from PIL import Image

SERIAL = "10.158.61.9:5037"
test_png = Path(r"D:\ElectreeFi\appium\scratch\test_pull.png")

subprocess.run(["adb", "-s", SERIAL, "shell", "screencap", "-p", "/sdcard/test_pull.png"], check=True)
subprocess.run(["adb", "-s", SERIAL, "pull", "/sdcard/test_pull.png", str(test_png)], check=True)

with Image.open(test_png) as img:
    print(f"Pulled image successfully: size={img.size}, format={img.format}")
