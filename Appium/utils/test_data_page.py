"""HTML for the runner's Test Data page (rendered by runner_app.py at /test-data)."""

TEST_DATA_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Test Data // QA Studio</title>
<style>
  :root { --bg:#0b0f19; --card:#111827; --line:rgba(255,255,255,0.09); --text:#e2e8f0; --muted:#94a3b8;
          --accent:#38bdf8; --ok:#10b981; --bad:#f43f5e; --warn:#fbbf24; }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--text); font:14px/1.5 "Segoe UI", system-ui, sans-serif; }
  .wrap { max-width:1100px; margin:0 auto; padding:24px 16px 120px; }
  header { display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:18px; }
  h1 { margin:0; font-size:22px; letter-spacing:.3px; }
  header p { margin:4px 0 0; color:var(--muted); }
  a.back { color:var(--accent); text-decoration:none; font-weight:700; }
  .flash { padding:12px 16px; border-radius:10px; margin-bottom:16px; font-weight:600; }
  .flash.ok { background:rgba(16,185,129,.12); border:1px solid rgba(16,185,129,.4); color:#6ee7b7; }
  .flash.bad { background:rgba(244,63,94,.12); border:1px solid rgba(244,63,94,.4); color:#fda4af; }
  section { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:18px; margin-bottom:16px; }
  section h2 { margin:0; font-size:16px; color:var(--accent); }
  section .desc { margin:4px 0 14px; color:var(--muted); font-size:13px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(240px, 1fr)); gap:12px 16px; }
  label { display:block; font-size:12.5px; font-weight:700; color:#cbd5e1; margin-bottom:4px; }
  input[type=text], input[type=password] { width:100%; background:#0f172a; color:var(--text); border:1px solid rgba(255,255,255,.18);
          border-radius:8px; padding:8px 10px; font:13.5px monospace; }
  input:focus { outline:2px solid var(--accent); border-color:transparent; }
  .field.err input { border-color:var(--bad); }
  .hint { font-size:11.5px; color:var(--muted); margin-top:3px; }
  .errtxt { font-size:11.5px; color:var(--bad); margin-top:3px; }
  .qr { display:grid; grid-template-columns:repeat(auto-fill, minmax(200px, 1fr)); gap:14px; }
  .qrcard { border:1px solid var(--line); border-radius:10px; padding:12px; background:#0f172a; }
  .qrcard img { width:100%; aspect-ratio:1; object-fit:contain; background:#fff; border-radius:6px; margin:6px 0; }
  .qrcard .none { width:100%; aspect-ratio:1; display:grid; place-items:center; color:var(--muted); border:1px dashed rgba(255,255,255,.2);
          border-radius:6px; margin:6px 0; font-size:12px; }
  .badge { font-size:11px; font-weight:800; padding:2px 8px; border-radius:20px; }
  .badge.ok { background:rgba(16,185,129,.15); color:var(--ok); } .badge.miss { background:rgba(251,191,36,.15); color:var(--warn); }
  .bar { position:fixed; left:0; right:0; bottom:0; background:rgba(11,15,25,.95); border-top:1px solid var(--line); padding:12px 16px; }
  .bar .in { max-width:1100px; margin:0 auto; display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; }
  button { background:var(--accent); color:#0b0f19; border:none; border-radius:8px; padding:10px 26px; font-weight:800; font-size:14px; cursor:pointer; }
  .count { color:var(--muted); font-size:13px; }
</style>
</head>
<body>
<form class="wrap" method="post" enctype="multipart/form-data">
  <header>
    <div>
      <h1>🧪 Test Data</h1>
      <p>Saved to <code>.env</code> and used by the test cases immediately - no restart needed. Blank fields block only the cases that need them.</p>
    </div>
    <a class="back" href="/">← Back to App Runner</a>
  </header>

  <section style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;">
    <strong style="color:var(--accent)">App / client:</strong>
    {% for key, label, prefix in clients %}
      <a href="/test-data?client={{ key }}" style="padding:7px 14px;border-radius:8px;text-decoration:none;font-weight:700;
         {% if key == client %}background:var(--accent);color:#0b0f19{% else %}border:1px solid var(--line);color:var(--text){% endif %}">{{ label }}</a>
    {% endfor %}
    <span class="hint">Each app keeps its own data ({% for key, label, prefix in clients %}{{ prefix }}*{% if not loop.last %} / {% endif %}{% endfor %} in .env).</span>
    <input type="hidden" name="client" value="{{ client }}">
  </section>

  {% if saved %}<div class="flash ok">✔ Saved {{ saved|length }} value(s){% if qr_saved %} and {{ qr_saved|length }} QR image(s){% endif %}. Tests will use them on the next run.</div>{% endif %}
  {% if errors %}<div class="flash bad">✖ Nothing was saved - fix the {{ errors|length }} highlighted field(s).</div>{% endif %}
  {% if running %}<div class="flash bad">⚠ A test run is in progress - saving now changes data for the remaining tests.</div>{% endif %}

  {% for title, desc, fields in sections %}
  <section>
    <h2>{{ title }}</h2>
    {% if desc %}<p class="desc">{{ desc }}</p>{% else %}<p class="desc"></p>{% endif %}
    <div class="grid">
      {% for key, label, pattern, hint in fields %}
      <div class="field {% if key in errors %}err{% endif %}">
        <label for="{{ key }}">{{ label }}</label>
        {% if hint == 'secret' %}
        <input type="password" id="{{ key }}" name="{{ key }}" value="" placeholder="{{ '•••••• (saved - leave blank to keep)' if values[key] else 'not set' }}" autocomplete="new-password">
        {% else %}
        <input type="text" id="{{ key }}" name="{{ key }}" value="{{ values[key] }}" autocomplete="off" spellcheck="false">
        {% endif %}
        {% if key in errors %}<div class="errtxt">{{ errors[key] }}</div>
        {% elif hint and hint != 'secret' %}<div class="hint">{{ hint }}</div>{% endif %}
        <div class="hint" style="opacity:.6">{{ stored_key(key) }}</div>
      </div>
      {% endfor %}
    </div>
  </section>
  {% endfor %}

  <section>
    <h2>QR images (Phase 4 scan-from-gallery)</h2>
    <p class="desc">Stored in <code>{{ qr_dir }}</code> as &lt;name&gt;.png. Before each scan test the runner copies the right one into the phone's gallery album.</p>
    <div class="qr">
      {% for name, label in qr_images %}
      <div class="qrcard">
        <label>{{ label }} <span class="badge {{ 'ok' if qr_status[name] else 'miss' }}">{{ 'saved' if qr_status[name] else 'missing' }}</span></label>
        {% if qr_status[name] %}<img src="/test-data/qr/{{ name }}?client={{ client }}&v={{ stamp }}" alt="{{ label }} QR">{% else %}<div class="none">no image</div>{% endif %}
        <input type="file" name="qr_{{ name }}" accept="image/*">
        <div class="hint" style="opacity:.6">{{ name }}.png</div>
      </div>
      {% endfor %}
    </div>
  </section>

  <div class="bar"><div class="in">
    <span class="count">{{ filled }} of {{ total }} fields filled · {{ qr_count }} of {{ qr_images|length }} QR images</span>
    <button type="submit">💾 Submit &amp; Save</button>
  </div></div>
</form>
</body>
</html>
"""
