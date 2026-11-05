import xml.etree.ElementTree as ET

tree = ET.parse(r"D:\ElectreeFi\Automation\Appium\scratch\home.xml") if False else None

# Read directly from adb exec-out
import subprocess
xml_str = subprocess.run(["adb", "-s", "10.158.51.91:5037", "exec-out", "cat", "/sdcard/home.xml"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout

root = ET.fromstring(xml_str)
for node in root.iter("node"):
    text = node.get("text") or ""
    rid = node.get("resource-id") or ""
    desc = node.get("content-desc") or ""
    bounds = node.get("bounds") or ""
    if any(k in (text + rid + desc).lower() for k in ["search", "filter", "station", "station_name", "edit"]):
        print(f"Node: rid='{rid}' text='{text}' desc='{desc}' bounds='{bounds}'")
