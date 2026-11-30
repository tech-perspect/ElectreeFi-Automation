import glob
import os
import json

sessions = sorted(glob.glob('D:/ElectreeFi/appium/reports/telemetry/manual_session_*'))
if sessions:
    latest = sessions[-1]
    print('Latest Session Directory:', latest)
    summary_file = os.path.join(latest, 'api_summary.json')
    if os.path.exists(summary_file):
        with open(summary_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        txs = data.get('api_transactions', [])
        print(f'Total Captured API Calls: {len(txs)}')
        for i, tx in enumerate(txs):
            m = tx.get('method')
            u = tx.get('url')
            st = tx.get('status_code')
            dur = tx.get('duration_ms')
            req_b = tx.get('request_payload')
            print(f"[{i+1}] {m} {u} -> Status: {st} ({dur}ms)")
            if req_b:
                s = json.dumps(req_b) if isinstance(req_b, (dict, list)) else str(req_b)
                print(f"    Req Body: {s[:100]}")
    else:
        print('api_summary.json not yet created.')
else:
    print('No manual session directory found.')
