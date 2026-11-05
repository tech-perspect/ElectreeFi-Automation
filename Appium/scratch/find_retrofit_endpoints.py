import zipfile
import re

apk_path = r"D:\ElectreeFi\Automation\Appium\builds\app-stage_build.apk"
with zipfile.ZipFile(apk_path, 'r') as z:
    for dex in [f for f in z.namelist() if f.endswith('.dex')]:
        data = z.read(dex)
        # Search for POST or GET endpoints that start with "api/"
        endpoints = re.findall(rb"(?:POST|GET)\s*\(\s*\"([^\"]+)\"", data)
        if endpoints:
            for ep in endpoints:
                print("Endpoint:", ep.decode('utf-8', errors='ignore'))
        
        # Search for string literals that look like API endpoints
        raw_eps = re.findall(rb"api/[A-Z][a-zA-Z0-9_]+/[A-Z][a-zA-Z0-9_]+", data)
        for ep in set(raw_eps):
            s = ep.decode('utf-8', errors='ignore')
            if any(k in s.lower() for k in ["charging", "station", "charger"]):
                print("Match:", s)
