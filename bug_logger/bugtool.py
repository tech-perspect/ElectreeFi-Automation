"""
Small helper for the local bug store (D:\\ElectreeFi\\Bugs).

    python bugtool.py list [--status raw|draft|logged|discarded]
    python bugtool.py show BUG-001
    python bugtool.py set BUG-001 status=draft "title=Login fails ..."

Statuses: raw (captured by listener) -> draft (bug.md/bug.json written)
          -> logged (pushed to SharePoint) | discarded (not a real bug)
"""

import json
import os
import sys

BUGS_DIR = os.environ.get("ELECTREEFI_BUGS_DIR", r"D:\ElectreeFi\Bugs")
INDEX_PATH = os.path.join(BUGS_DIR, "bugs_index.json")
STATUSES = {"raw", "draft", "logged", "discarded"}


def load_index():
    if not os.path.exists(INDEX_PATH):
        return []
    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_index(index):
    tmp = INDEX_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)
    os.replace(tmp, INDEX_PATH)


def normalize_id(value):
    value = value.upper().replace("BUG-", "").replace("BUG", "").strip()
    return f"BUG-{int(value):03d}"


def find(index, bug_id):
    bug_id = normalize_id(bug_id)
    for bug in index:
        if bug["bug_id"] == bug_id:
            return bug
    sys.exit(f"{bug_id} not found in {INDEX_PATH}")


def cmd_list(args):
    status = None
    if "--status" in args:
        status = args[args.index("--status") + 1]
    rows = [b for b in load_index() if not status or b["status"] == status]
    if not rows:
        print("No bugs found.")
        return
    print(f"{'BUG':<9}{'STATUS':<11}{'MODULE':<17}{'TEST':<7}{'SP ID':<8}TITLE / TEST NAME")
    for b in rows:
        label = b.get("title") or b["test_name"]
        dup = f"  [dup of {b['duplicate_of']}]" if b.get("duplicate_of") else ""
        print(f"{b['bug_id']:<9}{b['status']:<11}{b['module']:<17}{b['test_id']:<7}"
              f"{str(b.get('sharepoint_item_id') or '-'):<8}{label}{dup}")


def cmd_show(args):
    print(json.dumps(find(load_index(), args[0]), indent=2, ensure_ascii=False))


def cmd_set(args):
    index = load_index()
    bug = find(index, args[0])
    for pair in args[1:]:
        key, _, value = pair.partition("=")
        if key == "status" and value not in STATUSES:
            sys.exit(f"Invalid status '{value}'. Use one of: {', '.join(sorted(STATUSES))}")
        bug[key] = None if value == "" else value
    save_index(index)
    print(json.dumps(bug, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in {"list", "show", "set"}:
        sys.exit(__doc__)
    {"list": cmd_list, "show": cmd_show, "set": cmd_set}[sys.argv[1]](sys.argv[2:])
