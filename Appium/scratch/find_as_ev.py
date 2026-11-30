import os
from pathlib import Path

root = Path(r"D:\ElectreeFi")
matches = []

for dirpath, dirnames, filenames in os.walk(root):
    if "venv" in dirpath or ".git" in dirpath or "node_modules" in dirpath:
        continue
    for fname in filenames:
        if fname.endswith((".robot", ".py", ".json", ".txt", ".md", ".csv", ".xml")):
            fpath = Path(dirpath) / fname
            try:
                content = fpath.read_text(encoding="utf-8", errors="ignore")
                if "AS EV" in content or "as ev" in content.lower():
                    matches.append((str(fpath), fname))
            except Exception:
                pass

print(f"Total matching files: {len(matches)}")
for p, f in matches[:20]:
    print(f"- {p}")
