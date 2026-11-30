"""Export a bug from the local store as a single self-contained HTML (embedded screenshots)."""
import base64, html, json, sys
from pathlib import Path

bug_id = sys.argv[1] if len(sys.argv) > 1 else "BUG-012"
out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(f"{bug_id}.html")

idx = json.load(open(r"D:\ElectreeFi\Bugs\bugs_index.json", encoding="utf-8"))
entry = next(b for b in idx if b["bug_id"] == bug_id)
folder = Path(entry["folder"])
bug = json.load(open(folder / "bug.json", encoding="utf-8"))

def data_uri(name):
    p = folder / name
    if not p.exists():
        return ""
    return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()

def esc(s):
    return html.escape(str(s or ""))

shots = bug.get("attachments", [])
cap = {
    "01_baseline_all_states.png": "1) Baseline — no filter. Map shows Busy (amber) and Unavailable (red) pins.",
    "02_available_on_unavailable_hidden.png": "2) 'Available' ON — Unavailable (red) pin hidden (correct).",
    "03_modal_show_all_stations_ON.png": "3) Filter screen — 'Show All stations' is ON, NOT synced to the 'Available' toggle.",
    "04_after_apply_available_active_badge.png": "4) After Apply — 'Available' still active + filter badge '1'; stations re-shown.",
    "05_pin_unavailable_while_available.png": "5) A re-shown pin 'M&M testing' = Unavailable while 'Available' is active.",
}

rows = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in [
    ("Bug ID", bug_id),
    ("Title", bug["title"]),
    ("Priority", bug.get("priority")),
    ("Module", entry.get("module")),
    ("Platform", bug.get("client_platform") + " / " + bug.get("issue_with", "")),
    ("Instance / Tested On", f"{bug.get('instance')} / {bug.get('tested_on')}"),
    ("Environment", " | ".join(str(v) for v in bug.get("environment", {}).values() if v)),
    ("Test case", "P3-021 (Phase 3 — F3 Filter Sync)"),
    ("Status", entry.get("status", "open")),
])
steps = "".join(f"<li>{esc(s)}</li>" for s in bug.get("steps", []))
pre = "".join(f"<li>{esc(s)}</li>" for s in bug.get("precondition", []))
td = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in bug.get("test_data", {}).items())
imgs = "".join(
    f'<figure><img src="{data_uri(s)}" alt="{esc(s)}"><figcaption>{esc(cap.get(s, s))}</figcaption></figure>'
    for s in shots if data_uri(s))

doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(bug_id)} — {esc(bug['title'])}</title>
<style>
 :root {{ --bg:#0b0f19; --card:#111827; --line:#26334d; --text:#e6edf6; --muted:#93a4bd; --accent:#38bdf8; --bad:#f43f5e; --ok:#10b981; }}
 *{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--text);font:15px/1.6 "Segoe UI",system-ui,Arial,sans-serif}}
 .wrap{{max-width:1000px;margin:0 auto;padding:28px 18px 70px}}
 h1{{font-size:21px;margin:0 0 4px}} h2{{font-size:15px;color:var(--accent);text-transform:uppercase;letter-spacing:.4px;margin:26px 0 10px}}
 .pill{{display:inline-block;font:12px/1 monospace;background:rgba(56,189,248,.15);color:var(--accent);padding:5px 10px;border-radius:6px}}
 .prio{{background:rgba(244,63,94,.18);color:#fca5b4;font-weight:700;padding:5px 10px;border-radius:6px;font-size:12px}}
 .card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}
 table{{width:100%;border-collapse:collapse}} td{{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}}
 td:first-child{{color:var(--muted);width:30%;font-weight:600}}
 ol,ul{{margin:0;padding-left:22px}} li{{margin-bottom:8px}}
 .actual{{border-left:3px solid var(--bad);padding-left:12px}} .expected{{border-left:3px solid var(--ok);padding-left:12px}}
 figure{{margin:0 0 20px;background:#0f172a;border:1px solid var(--line);border-radius:10px;padding:10px}}
 figure img{{width:100%;border-radius:6px;display:block}} figcaption{{color:var(--muted);font-size:13px;margin-top:8px}}
 .hdr{{display:flex;gap:12px;align-items:center;flex-wrap:wrap}}
 .muted{{color:var(--muted);font-size:13px}}
</style></head><body><div class="wrap">
 <div class="hdr"><span class="pill">{esc(bug_id)}</span><span class="prio">{esc(bug.get('priority'))} · Release blocker</span>
   <span class="muted">Charge_IN Android · Phase 3 (F3 Filter Sync)</span></div>
 <h1>{esc(bug['title'])}</h1>
 <h2>Details</h2><div class="card"><table>{rows}</table></div>
 <h2>Description</h2><div class="card">{esc(bug['summary'])}</div>
 <h2>Precondition</h2><div class="card"><ul>{pre}</ul></div>
 <h2>Steps to Reproduce</h2><div class="card"><ol>{steps}</ol></div>
 {"<h2>Test Data</h2><div class='card'><table>"+td+"</table></div>" if td else ""}
 <h2>Actual Result</h2><div class="card actual">{esc(bug['actual_result'])}</div>
 <h2>Expected Result</h2><div class="card expected">{esc(bug['expected_result'])}</div>
 <h2>Evidence ({len([s for s in shots if data_uri(s)])} screenshots)</h2><div class="card">{imgs}</div>
 <p class="muted">Generated from the ElectreeFi/Charge_IN QA bug store · {esc(bug.get('environment',{}).get('detected_at',''))}</p>
</div></body></html>"""

out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(doc, encoding="utf-8")
print(f"Wrote {out_path}  ({round(len(doc.encode('utf-8'))/1024)} KB)")
