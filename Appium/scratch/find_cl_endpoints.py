import zipfile
import re

apk_path = r"D:\ElectreeFi\Automation\Appium\builds\app-stage_build.apk"
with zipfile.ZipFile(apk_path, 'r') as z:
    for dex in [f for f in z.namelist() if f.endswith('.dex')]:
        data = z.read(dex)
        matches = set(re.findall(rb"ChargingLocation/[a-zA-Z0-9_]+", data))
        for m in matches:
            print("ChargingLocation Endpoint:", m.decode('utf-8', errors='ignore'))
