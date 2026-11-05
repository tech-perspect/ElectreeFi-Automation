import subprocess
import xml.etree.ElementTree as ET

xml_str = subprocess.run(["adb", "-s", "10.158.51.91:5037", "exec-out", "cat", "/sdcard/all_st.xml"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
root = ET.fromstring(xml_str)

print("--- Visible Stations in List ---")
for node in root.iter("node"):
    rid = node.get("resource-id") or ""
    text = node.get("text") or ""
    if "stationName" in rid or "charging_station_name" in rid:
        print(f"Station: {text}")
