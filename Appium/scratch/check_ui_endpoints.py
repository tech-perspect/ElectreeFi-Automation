import requests

r1 = requests.get('http://127.0.0.1:5050/bugs')
print(f"/bugs status: {r1.status_code}")
print(f"BUG-013 present in /bugs: {'BUG-013' in r1.text}")

r2 = requests.get('http://127.0.0.1:5050/bugs/BUG-013')
print(f"/bugs/BUG-013 status: {r2.status_code}")
print(f"Title present in /bugs/BUG-013: {'Duplicate vehicle registration' in r2.text}")

r3 = requests.get('http://127.0.0.1:5050/api/bugs?client=chargein_android')
print(f"/api/bugs status: {r3.status_code}")
print(f"API Summary: {r3.json().get('summary')}")
bugs_list = r3.json().get('bugs', [])
print(f"Total bugs in API: {len(bugs_list)}")
for b in bugs_list:
    if b.get('bug_id') in ['BUG-011', 'BUG-012', 'BUG-013']:
        print(f"  [{b.get('bug_id')}] status={b.get('status')} title={b.get('title')[:60]} priority={b.get('priority')}")
