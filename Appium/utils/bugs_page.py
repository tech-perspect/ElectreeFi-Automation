"""Bugs page for the App Runner: reads the team bug store (D:\\ElectreeFi\\Bugs, same as bugtool.py) read-only."""
import json
import os
from pathlib import Path

BUGS_DIR = Path(os.environ.get("ELECTREEFI_BUGS_DIR", r"D:\ElectreeFi\Bugs"))
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp"}


def load_index():
    p = BUGS_DIR / "bugs_index.json"
    if not p.exists():
        return []
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        # Sort descending so newest bugs appear at the top
        import re
        def _num(b):
            m = re.search(r'\d+', str(b.get("bug_id", "")))
            return int(m.group(0)) if m else 0
        data.sort(key=_num, reverse=True)
        return data
    except ValueError:
        return []


def get_bug(bug_id):
    entry = next((b for b in load_index() if b["bug_id"].upper() == bug_id.upper()), None)
    if not entry:
        return None, None, []
    folder = Path(entry["folder"])
    data = {}
    for name in ("bug.json", "raw.json"):
        f = folder / name
        if f.exists():
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
                break
            except ValueError:
                pass
    images = sorted(p.name for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXT) if folder.exists() else []
    # attachments order first (failure screenshot first)
    order = [a for a in data.get("attachments", []) if a in images]
    images = order + [i for i in images if i not in order]
    return entry, data, images


def _bug_json(folder):
    try:
        return json.loads((Path(folder) / "bug.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _platform(entry, data):
    """ANDROID / IOS / WEB. Drafted bugs say it in bug.json; raw ones are guessed from the folder name."""
    p = (data.get("issue_with") or "").upper()
    if p:
        return p
    name = Path(entry.get("folder", "")).name.lower()
    return "IOS" if "ios" in name else ("ANDROID" if "android" in name else "WEB")


def _product(entry, data):
    """ELECTREEFI / CHARGEIN / other, from bug.json client_platform or the index client (old bugs: ElectreeFi)."""
    p = (data.get("client_platform") or entry.get("client") or "electreefi").lower().replace("_", "")
    return {"chargein": "CHARGEIN", "electreefi": "ELECTREEFI"}.get(p, p.upper())


def dashboard_bugs(product, scope="all"):
    """Mobile (Android + iOS) bugs of one product for the runner dashboard, filtered like the web runner (port 6060).
    Both platforms are shown because app bugs often affect both apps; each row carries its platform."""
    from datetime import datetime
    mine = []
    for e in reversed(load_index()):
        data = _bug_json(e["folder"])
        platform = _platform(e, data)
        if _product(e, data) != product or platform not in ("ANDROID", "IOS"):
            continue
        folder = Path(e["folder"])
        imgs = sorted(p.name for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXT) \
            if folder.exists() else []
        thumbs = [a for a in data.get("attachments", []) if a in imgs][:4] or imgs[:4]
        mine.append({**e, "platform": platform, "thumbs": thumbs, "image_count": len(imgs),
                     "title": e.get("title") or data.get("title"), "priority": data.get("priority"),
                     "module_label": data.get("module") or e.get("module"),
                     "created_date": (e.get("created_at") or "")[:10]})
    summary = {"total": sum(b["status"] != "discarded" for b in mine),
               "local": sum(b["status"] in ("raw", "draft") for b in mine),
               "sharepoint": sum(b["status"] == "logged" for b in mine),
               "discarded": sum(b["status"] == "discarded" for b in mine)}
    dates = {}
    for b in mine:
        d = dates.setdefault(b["created_date"], {"date": b["created_date"], "count": 0, "sharepoint": 0})
        d["count"] += 1
        d["sharepoint"] += b["status"] == "logged"
    latest = max((b.get("run_started") or b.get("created_at") or "" for b in mine), default="")
    if scope == "latest":
        shown = [b for b in mine if (b.get("run_started") or b.get("created_at") or "") == latest
                 and b["status"] != "discarded"]
    elif scope == "today":
        shown = [b for b in mine if b["created_date"] == datetime.now().strftime("%Y-%m-%d")
                 and b["status"] != "discarded"]
    elif scope == "open":
        shown = [b for b in mine if b["status"] in ("raw", "draft")]
    elif scope == "sharepoint":
        shown = [b for b in mine if b["status"] == "logged"]
    elif scope == "discarded":
        shown = [b for b in mine if b["status"] == "discarded"]
    elif scope.startswith("date:"):
        shown = [b for b in mine if b["created_date"] == scope[5:] and b["status"] != "discarded"]
    else:  # 'all' and any default: discarded bugs are hidden from the runner UI
        shown = [b for b in mine if b["status"] != "discarded"]
    return {"bugs": shown, "summary": summary, "latest_run": latest,
            "dates": sorted(dates.values(), key=lambda d: d["date"], reverse=True)}


def _caption(name):
    """'ios_05_step5-6_edit_mode_no_changes.png' -> 'Step 5-6 · edit mode no changes'."""
    import re
    stem = re.sub(r"^(ios_)?\d+_", "", Path(name).stem)
    stem = re.sub(r"^step(\d[\d-]*)_", r"Step \1 · ", stem)
    return stem.replace("_", " ")


def screenshot_groups(images, attachments, platform):
    """Group a bug's screenshots for the detail page: SMS / notification proof, Android, iOS (or one group)."""
    groups = {"proof": [], "android": [], "ios": []}
    for img in images:
        low = img.lower()
        key = "proof" if ("sms" in low or "notification" in low) else ("ios" if low.startswith("ios_") else "android")
        groups[key].append(img)
    has_ios = bool(groups["ios"])
    titles = {"proof": "📩 SMS / notification proof",
              "android": "🤖 Android app" if (has_ios or platform == "ANDROID") else
                         ("📱 iOS app" if platform == "IOS" else "Screenshots"),
              "ios": "📱 iOS app"}
    out = []
    for key in ("proof", "android", "ios"):
        imgs = sorted(groups[key])
        if imgs:
            out.append({"title": titles[key],
                        "items": [{"file": i, "caption": _caption(i), "attached": i in attachments} for i in imgs]})
    return out


def api_evidence(folder, limit_kb=60):
    """Small api_*.json files (not the full api_calls.json) shown as request/response on the detail page."""
    out = []
    for p in sorted(Path(folder).glob("api_*.json")):
        if p.name == "api_calls.json" or p.stat().st_size > limit_kb * 1024:
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for tx in (data if isinstance(data, list) else data.get("api_transactions", [data])):
            if not isinstance(tx, dict) or "url" not in tx:
                continue
            out.append({"file": p.name, "method": tx.get("method"), "url": tx.get("url"),
                        "status": tx.get("status_code") or tx.get("status"), "ms": tx.get("duration_ms"),
                        "request": json.dumps(tx.get("request_payload"), indent=2, ensure_ascii=False),
                        "response": json.dumps(tx.get("response_payload"), indent=2, ensure_ascii=False)})
    return out


def bug_file(bug_id, name):
    """Path of a file inside the bug folder, or None (no path traversal)."""
    entry = next((b for b in load_index() if b["bug_id"].upper() == bug_id.upper()), None)
    if not entry or "/" in name or "\\" in name or name.startswith("."):
        return None
    p = Path(entry["folder"]) / name
    return p if p.is_file() else None


LOG_SCRIPT = r"D:\ElectreeFi\automation\bug_logger\Log-Bug.ps1"


def _pwsh():
    p = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WindowsApps" / "pwsh.exe"
    return str(p) if p.exists() else "pwsh"


def run_log_bug(bug_id, dry_run=True, timeout=600):
    """Run the team's Log-Bug.ps1 (PowerShell 7). Returns (exit_code, output_text)."""
    import re
    import subprocess
    num = int(re.sub(r"\D", "", bug_id) or 0)
    cmd = [_pwsh(), "-NoProfile", "-File", LOG_SCRIPT, "-BugId", str(num)]
    if dry_run:
        cmd.append("-DryRun")
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        out = (proc.stdout or "") + (("\n" + proc.stderr) if proc.stderr else "")
        out = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", out)        # strip ANSI colours
        return proc.returncode, out.strip()
    except subprocess.TimeoutExpired:
        return 124, "Timed out - if a Microsoft sign-in window opened, complete it and try again."
    except Exception as e:
        return 1, f"Could not run Log-Bug.ps1: {e}"


LOG_UI_JS = """
<div class="lb" id="spModal" style="z-index:10;">
  <div style="background:#111827;border:1px solid rgba(255,255,255,.12);border-radius:14px;max-width:820px;width:94vw;max-height:88vh;overflow:auto;padding:20px;" onclick="event.stopPropagation()">
    <h2 id="spTitle" style="margin:0 0 6px;color:#38bdf8;font-size:17px;">Log to SharePoint</h2>
    <p id="spSub" style="margin:0 0 12px;color:#94a3b8;font-size:13px;"></p>
    <pre id="spOut" style="white-space:pre-wrap;background:#0f172a;padding:12px;border-radius:8px;font-size:12.5px;min-height:60px;">Working...</pre>
    <div style="display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap;margin-top:12px;">
      <a id="spPreviewLink" href="#" target="_blank" style="display:none;align-self:center;">Open description preview</a>
      <button id="spCancel" onclick="spClose()" style="background:#1e293b;color:#e2e8f0;border:1px solid rgba(255,255,255,.2);border-radius:8px;padding:9px 18px;font-weight:700;cursor:pointer;">Close</button>
      <button id="spConfirm" style="display:none;background:#10b981;color:#0b0f19;border:none;border-radius:8px;padding:9px 18px;font-weight:800;cursor:pointer;">✔ Confirm &amp; Log to SharePoint</button>
    </div>
  </div>
</div>
<script>
function spClose(){ document.getElementById('spModal').style.display='none'; }
function spLog(bugId){
  const m=document.getElementById('spModal'), out=document.getElementById('spOut'), ok=document.getElementById('spConfirm'),
        sub=document.getElementById('spSub'), pl=document.getElementById('spPreviewLink');
  document.getElementById('spTitle').innerText='Log '+bugId+' to SharePoint - preview';
  sub.innerText='Step 1 of 2: dry run, nothing is sent yet. Check the values below.';
  out.innerText='Running dry run...'; ok.style.display='none'; pl.style.display='none'; m.style.display='flex';
  fetch('/api/bugs/'+bugId+'/sharepoint/preview',{method:'POST'}).then(r=>r.json()).then(d=>{
    out.innerText=d.output||d.message;
    if(d.status==='ok'){
      pl.href='/bugs/'+bugId+'/file/sharepoint_preview.html'; pl.style.display='inline';
      ok.style.display='inline-block';
      ok.onclick=()=>{
        if(!confirm('Create this bug in SharePoint (Portal-Issues-V2)? It will be visible to the whole team.')) return;
        ok.style.display='none'; sub.innerText='Step 2 of 2: logging... (a Microsoft sign-in window may open - complete it)';
        out.innerText='Logging to SharePoint...';
        fetch('/api/bugs/'+bugId+'/sharepoint/log',{method:'POST'}).then(r=>r.json()).then(x=>{
          out.innerText=x.output||x.message
          if(x.status==='ok' && x.item_id){
            sub.innerHTML = '✔ Logged as Issue ID <b>#'+x.item_id+'</b>'+(x.url?' - <a target=_blank href="'+x.url+'">open in SharePoint</a>':'')
            setTimeout(()=>location.reload(), 3000)
          } else if(x.status==='partial'){
            sub.innerHTML = '⚠ Logged as Issue ID <b>#'+(x.item_id||'?')+'</b>, but some attachments failed (see output).'
            setTimeout(()=>location.reload(), 4000)
          } else {
            sub.innerHTML = '✖ Not logged - see output.'
          }
        }).catch(()=>{ out.innerText='Runner not reachable.' })
      };
    } else { sub.innerText='Dry run failed - fix the bug fields first.'; }
  }).catch(()=>{ out.innerText='Runner not reachable.'; });
}
function spDiscard(bugId){
  if(!confirm('Discard '+bugId+'? This marks the defect as not genuine / discarded.')) return;
  fetch('/api/bugs/'+bugId+'/discard',{method:'POST'}).then(r=>r.json()).then(d=>{
    if(d.status==='ok'){
      location.reload();
    } else {
      alert(d.message||'Failed to discard bug.');
    }
  }).catch(e=>alert('Error: '+e));
}
function spRestore(bugId){
  if(!confirm('Restore '+bugId+' back to active draft?')) return;
  fetch('/api/bugs/'+bugId+'/restore',{method:'POST'}).then(r=>r.json()).then(d=>{
    if(d.status==='ok'){
      location.reload();
    } else {
      alert(d.message||'Failed to restore bug.');
    }
  }).catch(e=>alert('Error: '+e));
}
</script>
"""

BASE_CSS = """
  :root { --bg:#0b0f19; --card:#111827; --sub:#0f172a; --line:rgba(255,255,255,0.09); --text:#e2e8f0; --muted:#94a3b8;
          --accent:#38bdf8; --ok:#10b981; --bad:#f43f5e; --warn:#fbbf24; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--text); font:14px/1.55 "Segoe UI", system-ui, sans-serif; }
  .wrap { max-width:1200px; margin:0 auto; padding:24px 16px 60px; }
  header { display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:18px; }
  h1 { margin:0; font-size:22px; } header p { margin:4px 0 0; color:var(--muted); }
  a { color:var(--accent); } a.back { text-decoration:none; font-weight:700; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:18px; margin-bottom:16px; }
  table { width:100%; border-collapse:collapse; }
  th, td { text-align:left; padding:10px 12px; border-bottom:1px solid var(--line); vertical-align:top; }
  th { font-size:12px; text-transform:uppercase; letter-spacing:.4px; color:var(--muted); }
  tr.row:hover { background:rgba(56,189,248,.06); cursor:pointer; }
  .badge { font-size:11.5px; font-weight:800; padding:3px 10px; border-radius:20px; white-space:nowrap; }
  .s-draft { background:rgba(251,191,36,.15); color:var(--warn); } .s-logged { background:rgba(16,185,129,.15); color:var(--ok); }
  .s-raw { background:rgba(148,163,184,.15); color:var(--muted); } .s-discarded { background:rgba(244,63,94,.12); color:var(--bad); }
  .pill { font-size:11.5px; padding:2px 8px; border-radius:6px; background:rgba(255,255,255,.06); color:#cbd5e1; font-family:monospace; }
  .muted { color:var(--muted); }
  @media (max-width:700px) { .hide-sm { display:none; } }
  .spbtn { background:linear-gradient(135deg,#0ea5e9,#2563eb); color:#fff; border:none; border-radius:8px; padding:6px 12px;
           font-weight:800; font-size:12.5px; cursor:pointer; white-space:nowrap; }
  .discardbtn { background:rgba(244,63,94,.15); color:var(--bad); border:1px solid rgba(244,63,94,.4); border-radius:8px; padding:6px 10px;
                font-weight:700; font-size:12px; cursor:pointer; white-space:nowrap; transition: background .15s ease; }
  .discardbtn:hover { background:rgba(244,63,94,.3); }
  .restorebtn { background:rgba(56,189,248,.15); color:var(--accent); border:1px solid rgba(56,189,248,.4); border-radius:8px; padding:6px 10px;
                font-weight:700; font-size:12px; cursor:pointer; white-space:nowrap; transition: background .15s ease; }
  .restorebtn:hover { background:rgba(56,189,248,.3); }
  .lb { position:fixed; inset:0; background:rgba(0,0,0,.85); display:none; align-items:center; justify-content:center; z-index:9; }
  .filter-bar { display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:14px; }
  .filter-tabs { display:flex; gap:8px; flex-wrap:wrap; align-items:center; }
  .ftab { background:var(--card); color:var(--muted); border:1px solid var(--line); border-radius:10px; padding:8px 14px;
          font-weight:700; font-size:12.5px; cursor:pointer; display:inline-flex; align-items:center; gap:8px;
          transition:all .15s ease; user-select:none; }
  .ftab:hover { color:var(--text); border-color:rgba(255,255,255,.2); background:rgba(255,255,255,.04); }
  .ftab.active { background:#1e293b; color:#fff; border-color:var(--accent); box-shadow:0 0 0 1px var(--accent); }
  .ftab-sp.active { border-color:var(--ok); box-shadow:0 0 0 1px var(--ok); color:#a7f3d0; background:rgba(16,185,129,.12); }
  .ftab-draft.active { border-color:var(--warn); box-shadow:0 0 0 1px var(--warn); color:#fde68a; background:rgba(251,191,36,.12); }
  .ftab-discarded.active { border-color:var(--bad); box-shadow:0 0 0 1px var(--bad); color:#fecdd3; background:rgba(244,63,94,.12); }
  .ftab-badge { font-size:11px; padding:2px 8px; border-radius:12px; background:rgba(255,255,255,.08); color:var(--text); font-weight:800; }
  .ftab-sp .ftab-badge { background:rgba(16,185,129,.18); color:var(--ok); }
  .ftab-draft .ftab-badge { background:rgba(251,191,36,.18); color:var(--warn); }
  .ftab-discarded .ftab-badge { background:rgba(244,63,94,.18); color:var(--bad); }
  .search-box-wrap { display:inline-flex; align-items:center; position:relative; min-width:240px; flex:0 1 300px; }
  .search-input { width:100%; background:var(--card); color:var(--text); border:1px solid var(--line); border-radius:10px;
                  padding:8px 32px 8px 12px; font-size:12.5px; outline:none; transition:border-color .15s ease; }
  .search-input:focus { border-color:var(--accent); }
  .search-clear-btn { position:absolute; right:10px; background:transparent; border:none; color:var(--muted);
                      cursor:pointer; font-size:13px; display:none; line-height:1; }
  .search-clear-btn:hover { color:var(--text); }
  .empty-filter-row td { text-align:center; padding:32px 16px; color:var(--muted); font-size:13.5px; }
  .ftab-hint { font-size:10.5px; font-weight:500; opacity:0.75; margin-left:2px; margin-right:2px; }
  .filter-controls-right { display:inline-flex; align-items:center; gap:8px; flex-wrap:wrap; }
  .filter-select { background:var(--card); color:var(--text); border:1px solid var(--line); border-radius:10px;
                   padding:7.5px 10px; font-size:12px; font-weight:600; cursor:pointer; outline:none; transition:border-color .15s ease; }
  .filter-select:hover, .filter-select:focus { border-color:var(--accent); }
  .filter-select option { background:#0f172a; color:#fff; }
"""

LIST_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bugs // QA Studio</title><style>""" + BASE_CSS + """</style></head>
<body><div class="wrap">
  <header>
    <div><h1>🐞 Bugs</h1><p>Team bug store <code>{{ bugs_dir }}</code> - <span id="headerTotalBugs">{{ bugs|length }}</span> bug(s). Read-only view, logging to SharePoint is a separate step.</p></div>
    <a class="back" href="/">← Back to App Runner</a>
  </header>

  <div class="filter-bar">
    <div class="filter-tabs">
      <button class="ftab active" data-filter="all" onclick="setBugFilter('all')" title="Total Bugs in Store">
        <span>📋</span> Total Bugs <span class="ftab-badge" id="countAll">0</span>
      </button>
      <button class="ftab ftab-sp" data-filter="logged" onclick="setBugFilter('logged')" title="Bugs which are already shared on SharePoint">
        <span>🔒</span> SharePoint <span class="ftab-hint">(Shared on SharePoint)</span> <span class="ftab-badge" id="countLogged">0</span>
      </button>
      <button class="ftab ftab-draft" data-filter="draft" onclick="setBugFilter('draft')" title="Bugs not locked on SharePoint">
        <span>📝</span> Draft <span class="ftab-hint">(Not Locked on SharePoint)</span> <span class="ftab-badge" id="countDraft">0</span>
      </button>
      <button class="ftab ftab-discarded" data-filter="discarded" onclick="setBugFilter('discarded')" title="Discarded bugs">
        <span>🗑️</span> Discard <span class="ftab-badge" id="countDiscarded">0</span>
      </button>
    </div>
    <div class="filter-controls-right">
      <select id="bugModuleSelect" class="filter-select" onchange="onModuleFilterChange()" title="Filter by Module">
        <option value="all">All Modules</option>
      </select>
      <select id="bugPrioritySelect" class="filter-select" onchange="onPriorityFilterChange()" title="Filter by Priority">
        <option value="all">All Priorities</option>
        <option value="high">High</option>
        <option value="medium">Medium</option>
        <option value="low">Low</option>
      </select>
      <div class="search-box-wrap">
        <input type="text" id="bugSearchInput" class="search-input" placeholder="Search ID, title, module..." oninput="onBugSearch()">
        <button class="search-clear-btn" id="searchClearBtn" onclick="clearBugSearch()" title="Clear search">✕</button>
      </div>
    </div>
  </div>

  <div class="card" style="padding:6px 6px;">
    {% if bugs %}
    <table id="bugsTable">
      <thead>
        <tr><th>ID</th><th>Status</th><th>Title</th><th class="hide-sm">Module</th><th class="hide-sm">Priority</th><th class="hide-sm">Created</th><th class="hide-sm">SharePoint</th></tr>
      </thead>
      <tbody>
      {% for b in bugs %}
      <tr class="row bug-row" data-status="{{ b.status }}" data-module="{{ b.module }}" data-priority="{{ b.priority or '' }}" onclick="location.href='/bugs/{{ b.bug_id }}'">
        <td><span class="pill">{{ b.bug_id }}</span></td>
        <td><span class="badge s-{{ b.status }}">{{ b.status }}</span></td>
        <td><a href="/bugs/{{ b.bug_id }}" style="color:var(--text);text-decoration:none;font-weight:600;">{{ b.title or b.test_name }}</a></td>
        <td class="hide-sm muted">{{ b.module }}</td>
        <td class="hide-sm">{{ b.priority or '-' }}</td>
        <td class="hide-sm muted">{{ (b.created_at or '')[:16].replace('T', ' ') }}</td>
        <td class="hide-sm">{% if b.sharepoint_url %}<a href="{{ b.sharepoint_url }}" target="_blank" onclick="event.stopPropagation()">#{{ b.sharepoint_item_id }}</a>
          {% elif b.status == 'draft' %}<div style="display:flex;gap:6px;align-items:center;"><button class="spbtn" onclick="event.stopPropagation();spLog('{{ b.bug_id }}')">📤 Log to SharePoint</button><button class="discardbtn" onclick="event.stopPropagation();spDiscard('{{ b.bug_id }}')" title="Discard if not real">🗑️ Discard</button></div>
          {% elif b.status == 'discarded' %}<div style="display:flex;gap:6px;align-items:center;"><span class="muted" style="color:var(--bad);font-weight:600;">discarded</span><button class="restorebtn" onclick="event.stopPropagation();spRestore('{{ b.bug_id }}')" title="Restore to draft">↩ Restore</button></div>
          {% else %}<div style="display:flex;gap:6px;align-items:center;"><span class="muted">{{ 'draft it first' if b.status == 'raw' else 'not logged' }}</span><button class="discardbtn" onclick="event.stopPropagation();spDiscard('{{ b.bug_id }}')" title="Discard if not real">🗑️ Discard</button></div>{% endif %}</td>
      </tr>
      {% endfor %}
      <tr id="emptyFilterRow" class="empty-filter-row" style="display:none;"><td colspan="7">No bugs matching the selected filter.</td></tr>
      </tbody>
    </table>
    {% else %}<p class="muted" style="padding:12px;">No bugs found.</p>{% endif %}
  </div>
</div>""" + LOG_UI_JS + """
<script>
let currentBugFilter = 'all';
let currentModuleFilter = 'all';
let currentPriorityFilter = 'all';
let bugSearchText = '';

function updateBugFilterCounts() {
  const rows = document.querySelectorAll('tr.bug-row');
  let counts = { all: 0, logged: 0, draft: 0, discarded: 0 };
  rows.forEach(r => {
    counts.all++;
    const s = r.getAttribute('data-status') || '';
    if (s === 'logged') counts.logged++;
    else if (s === 'discarded') counts.discarded++;
    else counts.draft++;
  });
  const cAll = document.getElementById('countAll'); if (cAll) cAll.innerText = counts.all;
  const cLogged = document.getElementById('countLogged'); if (cLogged) cLogged.innerText = counts.logged;
  const cDraft = document.getElementById('countDraft'); if (cDraft) cDraft.innerText = counts.draft;
  const cDiscarded = document.getElementById('countDiscarded'); if (cDiscarded) cDiscarded.innerText = counts.discarded;
}

function populateFilterDropdowns() {
  const rows = document.querySelectorAll('tr.bug-row');
  const modules = new Set();
  rows.forEach(r => {
    const m = r.getAttribute('data-module');
    if (m && m.trim()) modules.add(m.trim());
  });
  const mSelect = document.getElementById('bugModuleSelect');
  if (mSelect) {
    const sorted = Array.from(modules).sort();
    sorted.forEach(m => {
      const opt = document.createElement('option');
      opt.value = m;
      opt.textContent = m;
      mSelect.appendChild(opt);
    });
  }
}

function applyBugFilters() {
  const rows = document.querySelectorAll('tr.bug-row');
  let visibleCount = 0;
  const q = bugSearchText.toLowerCase().trim();
  rows.forEach(r => {
    const s = r.getAttribute('data-status') || '';
    const m = r.getAttribute('data-module') || '';
    const p = (r.getAttribute('data-priority') || '').toLowerCase();
    const text = (r.textContent || '').toLowerCase();
    
    let statusMatch = false;
    if (currentBugFilter === 'all') statusMatch = true;
    else if (currentBugFilter === 'logged') statusMatch = (s === 'logged');
    else if (currentBugFilter === 'discarded') statusMatch = (s === 'discarded');
    else if (currentBugFilter === 'draft') statusMatch = (s === 'draft' || s === 'raw');
    
    let moduleMatch = (currentModuleFilter === 'all' || m === currentModuleFilter);
    let priorityMatch = (currentPriorityFilter === 'all' || p === currentPriorityFilter);
    const searchMatch = !q || text.includes(q);
    
    if (statusMatch && moduleMatch && priorityMatch && searchMatch) {
      r.style.display = '';
      visibleCount++;
    } else {
      r.style.display = 'none';
    }
  });
  
  const emptyRow = document.getElementById('emptyFilterRow');
  if (emptyRow) {
    emptyRow.style.display = (visibleCount === 0) ? '' : 'none';
  }
}

function setBugFilter(filterType) {
  currentBugFilter = filterType;
  document.querySelectorAll('.ftab').forEach(b => {
    b.classList.toggle('active', b.getAttribute('data-filter') === filterType);
  });
  applyBugFilters();
}

function onModuleFilterChange() {
  const select = document.getElementById('bugModuleSelect');
  currentModuleFilter = select ? select.value : 'all';
  applyBugFilters();
}

function onPriorityFilterChange() {
  const select = document.getElementById('bugPrioritySelect');
  currentPriorityFilter = select ? select.value.toLowerCase() : 'all';
  applyBugFilters();
}

function onBugSearch() {
  const input = document.getElementById('bugSearchInput');
  const clearBtn = document.getElementById('searchClearBtn');
  bugSearchText = input ? input.value : '';
  if (clearBtn) clearBtn.style.display = bugSearchText ? 'block' : 'none';
  applyBugFilters();
}

function clearBugSearch() {
  const input = document.getElementById('bugSearchInput');
  if (input) input.value = '';
  bugSearchText = '';
  const clearBtn = document.getElementById('searchClearBtn');
  if (clearBtn) clearBtn.style.display = 'none';
  applyBugFilters();
}

window.addEventListener('DOMContentLoaded', () => {
  populateFilterDropdowns();
  updateBugFilterCounts();
  const urlParams = new URLSearchParams(window.location.search);
  const fParam = urlParams.get('filter');
  if (fParam && ['all', 'logged', 'draft', 'discarded'].includes(fParam)) {
    setBugFilter(fParam);
  }
});
</script>
</body></html>
"""

DETAIL_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ entry.bug_id }} // Bugs</title><style>""" + BASE_CSS + """
  .grid2 { display:grid; grid-template-columns: 1fr 1fr; gap:16px; } @media (max-width:900px) { .grid2 { grid-template-columns:1fr; } }
  h2 { margin:0 0 10px; font-size:15px; color:var(--accent); text-transform:uppercase; letter-spacing:.4px; }
  .fields td:first-child { color:var(--muted); width:38%; font-weight:600; }
  ol, ul { margin:0; padding-left:20px; } li { margin-bottom:6px; }
  .actual { border-left:3px solid var(--bad); padding-left:12px; } .expected { border-left:3px solid var(--ok); padding-left:12px; }
  .shots { display:grid; grid-template-columns:repeat(auto-fill, minmax(180px, 1fr)); gap:14px; }
  .shots figure { margin:0; background:var(--sub); border:1px solid var(--line); border-radius:10px; padding:8px; }
  .shots img { width:100%; border-radius:6px; cursor:zoom-in; display:block; }
  .shots figcaption { font-size:11.5px; color:var(--muted); margin-top:6px; word-break:break-all; }
  .notes li { color:#fde68a; }
  h3.grp { margin:16px 0 10px; font-size:14px; color:#e2e8f0; }
  .shots.proof { grid-template-columns:repeat(auto-fill, minmax(260px, 1fr)); }
  .shots.proof figure { border-color:rgba(16,185,129,.6); box-shadow:0 0 0 1px rgba(16,185,129,.35); }
  .att { font-size:13px; }
  .api { border:1px solid var(--line); border-radius:10px; padding:12px; margin-bottom:12px; background:var(--sub); }
  .api code { word-break:break-all; color:#cbd5e1; }
  .api pre { max-height:320px; overflow:auto; margin:4px 0 0; background:#0b1220; }
  .lb { position:fixed; inset:0; background:rgba(0,0,0,.92); display:none; align-items:center; justify-content:center; z-index:9; }
  .lb img { max-width:95vw; max-height:95vh; }
  pre { white-space:pre-wrap; background:var(--sub); padding:12px; border-radius:8px; font-size:12.5px; }
</style></head>
<body><div class="wrap">
  <header>
    <div>
      <h1><span class="pill" style="font-size:14px;">{{ entry.bug_id }}</span> {{ bug.title or entry.title }}</h1>
      <p><span class="badge s-{{ entry.status }}">{{ entry.status }}</span>
         {% if entry.sharepoint_url %}&nbsp; Logged in SharePoint: <a href="{{ entry.sharepoint_url }}" target="_blank">#{{ entry.sharepoint_item_id }}</a>
         {% elif entry.status == 'draft' %}&nbsp; <button class="spbtn" onclick="spLog('{{ entry.bug_id }}')">📤 Log to SharePoint</button>&nbsp; <button class="discardbtn" onclick="spDiscard('{{ entry.bug_id }}')" title="Discard if not real">🗑️ Discard Bug</button>
         {% elif entry.status == 'discarded' %}&nbsp; <span class="muted" style="color:var(--bad);">Discarded (not in SharePoint)</span>&nbsp; <button class="restorebtn" onclick="spRestore('{{ entry.bug_id }}')" title="Restore to draft">↩ Restore Bug</button>
         {% else %}&nbsp; <span class="muted">Not logged to SharePoint yet</span>&nbsp; <button class="discardbtn" onclick="spDiscard('{{ entry.bug_id }}')" title="Discard if not real">🗑️ Discard Bug</button>{% endif %}</p>
    </div>
    <div style="display:flex;gap:16px;"><a class="back" href="/bugs">← All bugs</a><a class="back" href="/">App Runner</a></div>
  </header>

  {% if bug.summary %}<div class="card"><h2>Description</h2><div style="white-space:pre-wrap; line-height:1.6;">{{ bug.summary }}</div></div>{% endif %}

  <div class="grid2">
    <div class="card"><h2>Details</h2>
      <table class="fields">
        {% for label, val in fields %}{% if val %}<tr><td>{{ label }}</td><td>{{ val }}</td></tr>{% endif %}{% endfor %}
      </table>
    </div>
    <div class="card">
      {% if bug.precondition %}<h2>Precondition</h2><ul>{% for p in bug.precondition %}<li>{{ p }}</li>{% endfor %}</ul><br>{% endif %}
      {% if bug.test_data %}<h2>Test Data</h2><table class="fields">{% for k, v in bug.test_data.items() %}<tr><td>{{ k }}</td><td>{{ v }}</td></tr>{% endfor %}</table>{% endif %}
    </div>
  </div>

  {% if bug.steps %}<div class="card"><h2>Steps to Reproduce</h2><ol>{% for s in bug.steps %}<li>{{ s }}</li>{% endfor %}</ol></div>{% endif %}

  <div class="grid2">
    <div class="card actual"><h2 style="color:var(--bad)">Actual Result</h2>{{ bug.actual_result or 'Not captured' }}</div>
    <div class="card expected"><h2 style="color:var(--ok)">Expected Result</h2>{{ bug.expected_result or 'Not captured' }}</div>
  </div>

  {% if groups %}
  <div class="card"><h2>Screenshots ({{ images|length }})</h2>
    <p class="muted" style="margin:-4px 0 12px;font-size:12.5px;">Click to enlarge. 📎 = attached when logged to SharePoint.</p>
    {% for g in groups %}
    <h3 class="grp">{{ g.title }} <span class="muted">({{ g['items']|length }})</span></h3>
    <div class="shots{{ ' proof' if 'SMS' in g.title else '' }}">
      {% for it in g['items'] %}
      <figure><img src="/bugs/{{ entry.bug_id }}/file/{{ it.file }}" alt="{{ it.caption }}" loading="eager" onclick="zoom(this.src)">
        <figcaption>{% if it.attached %}<span class="att" title="Attached to SharePoint">📎</span> {% endif %}<b>{{ it.caption }}</b><br>{{ it.file }}</figcaption></figure>
      {% endfor %}
    </div>
    {% endfor %}
  </div>
  {% endif %}

  {% if api %}
  <div class="card"><h2>API evidence</h2>
    {% for a in api %}
    <div class="api">
      <div><span class="pill">{{ a.method }}</span> <code>{{ a.url }}</code> → <b style="color:{{ 'var(--ok)' if a.status and a.status|int < 400 else 'var(--bad)' }}">{{ a.status }}</b>{% if a.ms %} <span class="muted">({{ a.ms }} ms)</span>{% endif %}
        <span class="muted">· {{ a.file }}</span></div>
      <div class="grid2" style="margin-top:8px;">
        <div><div class="muted">Request body</div><pre>{{ a.request }}</pre></div>
        <div><div class="muted">Response body</div><pre>{{ a.response }}</pre></div>
      </div>
    </div>
    {% endfor %}
  </div>
  {% endif %}

  {% if bug._review_notes %}<div class="card"><h2 style="color:var(--warn)">Review before logging to SharePoint</h2>
    <ul class="notes">{% for n in bug._review_notes %}<li>{{ n }}</li>{% endfor %}</ul></div>{% endif %}

  {% if bug.comments %}<div class="card"><h2>Comments</h2><pre>{{ bug.comments }}</pre></div>{% endif %}
  <div class="card"><h2>Files</h2>
    {% for f in files %}<a href="/bugs/{{ entry.bug_id }}/file/{{ f }}" target="_blank">{{ f }}</a>{% if not loop.last %} &nbsp;·&nbsp; {% endif %}{% endfor %}
    <p class="muted" style="margin:8px 0 0;">Folder: {{ entry.folder }}</p>
  </div>
</div>
<div class="lb" id="lb" onclick="this.style.display='none'"><img id="lbimg" alt="screenshot"></div>
<script>function zoom(s){document.getElementById('lbimg').src=s;document.getElementById('lb').style.display='flex';}</script>
""" + LOG_UI_JS + """</body></html>
"""
