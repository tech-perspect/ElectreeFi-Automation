import xml.etree.ElementTree as ET

tree = ET.parse('D:/ElectreeFi/appium/scratch/ui_reg.xml')
for e in tree.iter('node'):
    res_id = e.get('resource-id', '')
    text = e.get('text', '')
    cls = e.get('class', '')
    bounds = e.get('bounds', '')
    clickable = e.get('clickable', '')
    if text or 'button' in cls.lower() or 'edit' in cls.lower() or res_id:
        print(f"[{cls}] id={res_id} text='{text}' bounds={bounds} clickable={clickable}")
