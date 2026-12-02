"""
Checks every spec in utils/chargein_qa_specs.py against the 9-field test case rules.

    python tools/validate_qa_specs.py
Exit code 1 if any rule is broken.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils.chargein_qa_specs import QA_SPECS  # noqa: E402

RULES = {"title": (10, 15), "description": (100, 120), "expected_result": (10, 20)}


def words(s):
    return len(str(s).split())


def main():
    problems = 0
    for tid, s in QA_SPECS.items():
        errs = []
        if not re.fullmatch(r"TC\d{3}", s.get("tc_id", "")):
            errs.append(f"tc_id '{s.get('tc_id')}' is not TC###")
        if not 1 <= words(s.get("module", "")) <= 3:
            errs.append(f"module '{s.get('module')}' must be 1-3 words")
        for key, (lo, hi) in RULES.items():
            n = words(s.get(key, ""))
            if not lo <= n <= hi:
                errs.append(f"{key}: {n} words (rule {lo}-{hi})")
        steps = s.get("steps") or []
        if not 5 <= len(steps) <= 7:
            errs.append(f"steps: {len(steps)} lines (rule 5-7)")
        for i, st in enumerate(steps, 1):
            if words(st) > 12:
                errs.append(f"step {i}: {words(st)} words (max 12)")
        print(f"{tid} {s.get('tc_id')}: " + ("OK" if not errs else "; ".join(errs)))
        problems += len(errs)
    print(f"\n{len(QA_SPECS)} specs, {problems} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
