import json
p = r'D:\ElectreeFi\Bugs\bugs_index.json'
idx = json.load(open(p, encoding='utf-8'))
for b in idx:
    if b['bug_id'] == 'BUG-012':
        b['title'] = ("[Home Filter] 'Available' quick filter and modal Filter are not in sync "
                      "- applying the Filter re-shows non-Available stations")
        b['drafted_at'] = '2026-10-23T16:30:00'
json.dump(idx, open(p, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print("index title updated for BUG-012")
