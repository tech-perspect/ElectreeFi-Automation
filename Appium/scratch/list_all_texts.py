import re

with open(r"D:\ElectreeFi\appium\scratch\dump_menu2.xml", encoding="utf-8") as f:
    xml = f.read()

texts = re.findall(r'text="([^"]+)"', xml)
print(f"Total non-empty texts: {len(texts)}")
for t in set(texts):
    print("  Text:", t)
