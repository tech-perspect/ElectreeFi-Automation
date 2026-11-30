import zipfile
import re

apk_path = r"D:\ElectreeFi\Automation\Appium\builds\app-stage_build.apk"
with zipfile.ZipFile(apk_path, 'r') as z:
    dex_files = [f for f in z.namelist() if f.endswith('.dex')]
    print(f"Found {len(dex_files)} dex files.")
    endpoints = set()
    for dex in dex_files:
        data = z.read(dex)
        # Find strings containing "api/"
        matches = re.findall(rb"api/[a-zA-Z0-9_/]+", data)
        for m in matches:
            endpoints.add(m.decode('utf-8', errors='ignore'))

print(f"Total API endpoints found: {len(endpoints)}")
for ep in sorted(endpoints):
    if any(k in ep.lower() for k in ["charging", "station", "charger", "location", "details"]):
        print("  -", ep)
