import os
from pathlib import Path

bug_dir = Path(r"D:\ElectreeFi\Bugs\BUG-013_DuplicateVehicleRegistration_Android")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

for p in sorted(bug_dir.glob("*.png")):
    with open(p, "rb") as f:
        header = f.read(16)
        is_png = header.startswith(PNG_MAGIC)
        has_crlf_bug = b"\x89PNG\r\r\n" in header or b"\r\n" in header[:8]
        print(f"{p.name:45s} -> valid={is_png}, crlf_corrupt={has_crlf_bug}, size={p.stat().st_size}")
