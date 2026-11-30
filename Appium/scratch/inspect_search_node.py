import xml.etree.ElementTree as ET

tree = ET.parse(r"D:\ElectreeFi\Automation\Appium\scratch\parse_home.py") if False else None
import subprocess
xml_str = subprocess.run(["adb", "-s", "10.158.51.91:5037", "exec-out", "cat", "/sdcard/home.xml"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
root = ET.fromstring(xml_str)

for node in root.iter("node"):
    rid = node.get("resource-id") or ""
    if "search" in rid.lower():
        print("MATCH:", rid, node.attrib)
        for child in node:
            print("  CHILD:", child.get("resource-id"), child.attrib)
