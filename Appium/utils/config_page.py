"""HTML for the runner's Config page (/config)."""

CONFIG_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>App Config // QA Studio</title>
<style>
  :root { --bg:#0b0f19; --card:#111827; --sub:#0f172a; --line:rgba(255,255,255,0.09); --text:#e2e8f0; --muted:#94a3b8;
          --accent:#38bdf8; --ok:#10b981; --bad:#f43f5e; --warn:#fbbf24; --android:#34d399; --ios:#a5b4fc; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--text); font:14px/1.5 "Segoe UI", system-ui, sans-serif; }
  .wrap { max-width:1200px; margin:0 auto; padding:24px 16px 120px; }
  header { display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; margin-bottom:18px; }
  h1 { margin:0; font-size:22px; } header p { margin:4px 0 0; color:var(--muted); }
  a.back { color:var(--accent); text-decoration:none; font-weight:700; }
  .flash { padding:12px 16px; border-radius:10px; margin-bottom:16px; font-weight:600; }
  .flash.ok { background:rgba(16,185,129,.12); border:1px solid rgba(16,185,129,.4); color:#6ee7b7; }
  .flash.bad { background:rgba(244,63,94,.12); border:1px solid rgba(244,63,94,.4); color:#fda4af; }
  .products { display:grid; grid-template-columns:repeat(auto-fit, minmax(520px, 1fr)); gap:16px; }
  @media (max-width:600px) { .products { grid-template-columns:1fr; } }
  .product { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:18px; }
  .product h2 { margin:0; font-size:19px; } .product .note { color:var(--muted); font-size:12.5px; margin:2px 0 12px; }
  .block { background:var(--sub); border:1px solid var(--line); border-radius:10px; padding:14px; margin-top:12px; }
  .block h3 { margin:0 0 10px; font-size:13px; letter-spacing:.4px; text-transform:uppercase; display:flex; align-items:center; gap:8px; }
  .block.android h3 { color:var(--android); } .block.ios h3 { color:var(--ios); } .block.cms h3 { color:var(--warn); }
  .grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(220px, 1fr)); gap:10px 14px; }
  label { display:block; font-size:12.5px; font-weight:700; color:#cbd5e1; margin-bottom:4px; }
  input { width:100%; background:#0b1222; color:var(--text); border:1px solid rgba(255,255,255,.18); border-radius:8px; padding:8px 10px; font:13px monospace; }
  input:focus { outline:2px solid var(--accent); border-color:transparent; }
  .field.err input { border-color:var(--bad); }
  .hint { font-size:11.5px; color:var(--muted); margin-top:3px; } .errtxt { font-size:11.5px; color:var(--bad); margin-top:3px; }
  .badge { font-size:11px; font-weight:800; padding:2px 8px; border-radius:20px; text-transform:none; letter-spacing:0; }
  .b-ok { background:rgba(16,185,129,.15); color:var(--ok); } .b-miss { background:rgba(251,191,36,.15); color:var(--warn); }
  .b-off { background:rgba(148,163,184,.15); color:var(--muted); }
  section.devices { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:18px; margin-top:16px; }
  section.devices h2 { margin:0 0 12px; font-size:16px; color:var(--accent); }
  .bar { position:fixed; left:0; right:0; bottom:0; background:rgba(11,15,25,.95); border-top:1px solid var(--line); padding:12px 16px; }
  .bar .in { max-width:1200px; margin:0 auto; display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; }
  button { background:var(--accent); color:#0b0f19; border:none; border-radius:8px; padding:10px 26px; font-weight:800; font-size:14px; cursor:pointer; }
  .muted { color:var(--muted); font-size:13px; }
</style>
</head>
<body>
<form class="wrap" method="post">
  <header>
    <div>
      <h1>⚙️ App Config</h1>
      <p>Products, their CMS and their Android / iOS apps. Saved to <code>.env</code>; the runner uses it immediately.</p>
    </div>
    <div style="display:flex;gap:16px;"><a class="back" href="/test-data" target="_blank">🧪 Test Data</a><a class="back" href="/">← Back to App Runner</a></div>
  </header>

  {% if saved %}<div class="flash ok">✔ Saved {{ saved|length }} setting(s). The client list and runs now use them.</div>{% endif %}
  {% if errors %}<div class="flash bad">✖ Nothing was saved - fix the {{ errors|length }} highlighted field(s).</div>{% endif %}
  {% if running %}<div class="flash bad">⚠ A test run is in progress - app settings change for the next run.</div>{% endif %}

  <div class="products">
  {% for prod, p in products.items() %}
    <div class="product">
      <h2>{{ p.label }}</h2>
      <div class="note">{{ p.note }}</div>
      {% for title, fields in product_fields(prod) %}
      {% set kind = 'cms' if 'CMS' in title else ('android' if 'Android' in title else 'ios') %}
      <div class="block {{ kind }}">
        <h3>{{ '🌐' if kind == 'cms' else ('🤖' if kind == 'android' else '') }} {{ title }}
          {% if kind == 'android' %}{% set st = installed.get(values[prod ~ '_ANDROID_PACKAGE']) %}
            <span class="badge {{ 'b-off' if st is none else ('b-ok' if st else 'b-miss') }}">{{ 'no device' if st is none else ('installed on phone' if st else 'not installed on phone') }}</span>
          {% elif kind == 'ios' %}
            <span class="badge {{ 'b-ok' if ipa_ok[prod] else 'b-miss' }}">{{ 'IPA found' if ipa_ok[prod] else 'no IPA yet' }}</span>
          {% endif %}
        </h3>
        <div class="grid">
          {% for key, label, pattern, hint in fields %}
          <div class="field {% if key in errors %}err{% endif %}">
            <label for="{{ key }}">{{ label }}</label>
            {% if hint == 'secret' %}
            <input type="password" id="{{ key }}" name="{{ key }}" value="" placeholder="{{ '•••••• saved - blank keeps it' if values[key] else 'not set' }}" autocomplete="new-password">
            {% else %}
            <input type="text" id="{{ key }}" name="{{ key }}" value="{{ values[key] }}" autocomplete="off" spellcheck="false">
            {% endif %}
            {% if key in errors %}<div class="errtxt">{{ errors[key] }}</div>
            {% elif hint and hint not in ('secret', 'path') %}<div class="hint">{{ hint }}</div>{% endif %}
          </div>
          {% endfor %}
        </div>
      </div>
      {% endfor %}
    </div>
  {% endfor %}
  </div>

  <section class="devices">
    <h2>📱 Devices & servers (shared)</h2>
    <div class="grid">
      {% for key, label, pattern, hint in device_fields %}
      <div class="field {% if key in errors %}err{% endif %}">
        <label for="{{ key }}">{{ label }}</label>
        <input type="text" id="{{ key }}" name="{{ key }}" value="{{ values[key] }}" autocomplete="off" spellcheck="false">
        {% if key in errors %}<div class="errtxt">{{ errors[key] }}</div>{% elif hint %}<div class="hint">{{ hint }}</div>{% endif %}
      </div>
      {% endfor %}
    </div>
  </section>

  <div class="bar"><div class="in">
    <span class="muted">Test accounts, stations, rates and QR images are on the 🧪 Test Data page (per app).</span>
    <button type="submit">💾 Submit &amp; Save</button>
  </div></div>
</form>
</body>
</html>
"""
