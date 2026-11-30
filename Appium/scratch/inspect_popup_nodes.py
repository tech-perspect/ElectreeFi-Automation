import re

with open(r"D:\ElectreeFi\appium\scratch\dump_menu2.xml", "w", encoding="utf-8") as out:
    import subprocess
    xml = subprocess.run(["adb", "-s", "10.158.61.9:5037", "exec-out", "cat", "/sdcard/dump_menu2.xml"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    out.write(xml)

for n in re.findall(r'<node[^>]+>', xml):
    b = re.search(r'bounds="([^"]+)"', n)
    t = re.search(r'text="([^"]*)"', n)
    r = re.search(r'resource-id="([^"]*)"', n)
    c = re.search(r'class="([^"]*)"', n)
    b_val = b.group(1) if b else ""
    t_val = t.group(1) if t else ""
    r_val = r.group(1) if r else ""
    c_val = c.group(1) if c else ""
    if any(k in b_val for k in ["500,", "600,", "700,", "800,", "900,", "1000,", "1100,"]):
        if any(w in r_val for w in ["menu", "title", "text", "item", "pop"]) or t_val:
            print(f"{c_val} | {r_val} [{b_val}] => '{t_val}'")
