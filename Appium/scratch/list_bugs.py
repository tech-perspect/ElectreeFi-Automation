import json

with open(r"D:\ElectreeFi\Bugs\bugs_index.json", encoding="utf-8") as f:
    bugs = json.load(f)

print(f"Total bugs in repository: {len(bugs)}")
for b in bugs:
    bid = b.get("bug_id")
    status = b.get("status")
    sp_id = b.get("sharepoint_item_id") or "None"
    title = b.get("title")
    module = b.get("module")
    client = b.get("client")
    print(f"[{bid}] [{status}] SP#{sp_id} | {module} | {title}")
