import xml.etree.ElementTree as ET

tree = ET.parse(r"D:\ElectreeFi\automation\results\e2e_step3\output.xml")
root = tree.getroot()

for elem in root.iter("status"):
    if elem.get("status") == "FAIL":
        print("FAIL STATUS:", elem.attrib)
        print("FAIL TEXT:", elem.text)
