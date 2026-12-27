#!/usr/bin/env python3
"""Build the GitHub Pages landing page (docs/index.html) from data/entries.json + data/i18n/*.json.

    python3 scripts/build_site.py
"""
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "entries.json")
I18N_DIR = os.path.join(ROOT, "data", "i18n")
DOCS = os.path.join(ROOT, "docs")
OUT = os.path.join(DOCS, "index.html")

LANG_ORDER = ["en", "vi", "zh-CN", "ja", "es", "pt-BR"]

INSTALL = """curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &amp;&amp;
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"

blood new hello &amp;&amp; cd hello
blood test
blood run"""

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awesome Blood — __COUNT__ hand-picked Blood projects</title>
<meta name="description" content="A hand-picked, multilingual list of Blood programming language projects: official tools, learning material, editors, libraries, apps, games and AI agents.">
<link rel="icon" href="assets/banner.svg" type="image/svg+xml">
<meta property="og:title" content="Awesome Blood">
<meta property="og:description" content="__COUNT__ hand-picked Blood projects, in six languages.">
<meta property="og:url" content="https://hongducdev.github.io/awesome-blood/">
<meta property="og:type" content="website">
<style>
:root{
  --bg:#0b0b0c; --bg2:#111114; --card:#131317; --line:#232329; --line2:#33333d;
  --fg:#e9e9ee; --muted:#aaaab6; --accent:#ff4054; --accent-btn:#d81f36; --accent2:#ff6b7a;
  --mono:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
  --sans:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:var(--bg);color:var(--fg);font-family:var(--sans);line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.hero{border-bottom:1px solid var(--line);background:
  radial-gradient(700px 300px at 8% 0%, rgba(255,64,84,.18), transparent 70%), var(--bg)}
.hero-inner{padding:16px 0 14px}
.crumbs{display:flex;align-items:center;gap:12px;margin:0 0 12px}
.crumbs span{font-family:var(--mono);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:#c0c0cc}
.banner{display:block;max-height:236px;width:auto;max-width:100%;height:auto;margin:0 auto;border-radius:14px;border:1px solid var(--line)}
.hero-actions{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:14px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:9px 15px;border-radius:999px;border:1px solid var(--line2);
  background:var(--bg2);color:var(--fg);font-size:.9rem;font-weight:600;text-decoration:none;cursor:pointer;transition:.15s}
.btn:hover{border-color:var(--accent);color:#fff}
.btn.primary{background:var(--accent-btn);border-color:var(--accent-btn);color:#fff;font-weight:700}
.btn.primary:hover{background:#e63049;border-color:#e63049}
.btn.ghost{background:transparent}
.grow{flex:1}
select.lang{font-family:var(--mono);font-size:.8rem;padding:8px 10px;border-radius:999px;border:1px solid var(--line2);
  background:var(--bg2);color:var(--fg);cursor:pointer;outline:none}
select.lang:focus{border-color:var(--accent)}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0 0}
.stat{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.stat b{display:block;font-size:1.45rem;font-weight:800;letter-spacing:-.02em}
.stat span{font-size:.76rem;color:var(--muted);font-family:var(--mono);text-transform:uppercase;letter-spacing:.06em}
main{padding:20px 0 40px}
.grid2{display:grid;grid-template-columns:1.05fr .95fr;gap:16px;align-items:start}
.panel{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
h2{font-size:1rem;margin:0 0 10px;letter-spacing:-.01em}
.prose p{margin:0 0 10px;color:#cfcfd8;font-size:.92rem}
.prose ul{margin:0 0 10px;padding-left:18px;color:#cfcfd8;font-size:.92rem}
.prose li{margin:0 0 4px}
kbd,code{font-family:var(--mono)}
.prose code,pre code{font-size:.85rem}
.prose code{background:#1a1a20;border:1px solid var(--line);border-radius:6px;padding:1px 5px;color:#ffd9de}
.codehead{display:flex;align-items:center;gap:10px;padding:8px 12px;border:1px solid var(--line);border-bottom:0;border-radius:12px 12px 0 0;background:#0e0e11}
.codehead span{font-family:var(--mono);font-size:.74rem;color:#c6c6d2;letter-spacing:.08em;text-transform:uppercase}
.codehead .copy{margin-left:auto;font-family:var(--mono);font-size:.72rem;padding:4px 9px;border-radius:8px;border:1px solid var(--line2);background:#17171b;color:#c6c6d2;cursor:pointer}
.codehead .copy:hover{color:#fff;border-color:var(--accent)}
pre{margin:0;background:#0e0e11;border:1px solid var(--line);border-radius:0 0 12px 12px;padding:12px 14px;overflow:auto}
.searchbar{display:flex;gap:10px;align-items:center;margin:24px 0 12px;flex-wrap:wrap}
.input{flex:1;min-width:220px;display:flex;align-items:center;gap:10px;background:var(--card);border:1px solid var(--line);
  border-radius:12px;padding:10px 14px}
.input:focus-within{border-color:var(--accent);box-shadow:0 0 0 3px rgba(255,64,84,.14)}
.input input{flex:1;background:transparent;border:0;outline:0;color:var(--fg);font-size:.95rem;font-family:var(--sans)}
.input kbd{font-size:.7rem;color:var(--muted);border:1px solid var(--line2);border-radius:6px;padding:2px 6px}
#count{font-family:var(--mono);font-size:.8rem;color:var(--muted);white-space:nowrap}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}
.chip{font-family:var(--mono);font-size:.76rem;padding:5px 10px;border-radius:999px;border:1px solid var(--line2);
  background:transparent;color:var(--muted);cursor:pointer;transition:.15s}
.chip:hover{color:#fff;border-color:var(--accent)}
.chip[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}
section.group{margin:0 0 26px}
section.group h3{display:flex;align-items:center;gap:10px;font-size:.8rem;font-family:var(--mono);text-transform:uppercase;
  letter-spacing:.1em;color:var(--muted);margin:0 0 10px;font-weight:700}
section.group h3 .n{color:var(--accent2);letter-spacing:0}
.items{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.item{display:block;text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;transition:.15s}
.item:hover{border-color:var(--accent);transform:translateY(-1px)}
.item .t{display:flex;align-items:baseline;gap:8px}
.item .name{font-weight:700;font-size:.95rem;color:#fff}
.item .arrow{margin-left:auto;color:var(--muted);font-size:.85rem}
.item:hover .arrow{color:var(--accent)}
.item .d{font-size:.85rem;color:#b9b9c4;margin-top:3px}
.host{font-family:var(--mono);font-size:.7rem;color:var(--muted)}
.empty{display:none;color:var(--muted);padding:26px 0;font-family:var(--mono);font-size:.85rem}
footer{border-top:1px solid var(--line);padding:22px 0 36px;color:var(--muted);font-size:.85rem}
footer .links{display:flex;flex-wrap:wrap;gap:16px;margin-bottom:10px}
footer a{text-decoration:none;border-bottom:1px dotted var(--line2)}
footer a:hover{color:#fff;border-color:var(--accent)}
.warn{border:1px solid #4a1a20;background:#1b0d10;border-radius:12px;padding:12px 14px;font-size:.85rem;color:#ffb3bd;margin:14px 0 0}
@media (max-width:860px){
  .grid2{grid-template-columns:1fr}
  .stats{grid-template-columns:repeat(2,1fr)}
  .items{grid-template-columns:1fr}
  .banner{max-height:170px}
}
</style>
</head>
<body>
<header class="hero">
  <div class="wrap hero-inner">
    <div class="crumbs"><span>hongducdev / awesome-blood</span></div>
    <img class="banner" src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language">
    <div class="hero-actions">
      <a class="btn primary" href="#list">__BROWSE__</a>
      <a class="btn" href="https://github.com/hongducdev/awesome-blood" target="_blank" rel="noopener">GitHub repo ↗</a>
      <a class="btn ghost" href="https://blood-lang.org" target="_blank" rel="noopener">blood-lang.org ↗</a>
      <span class="grow"></span>
      <select class="lang" id="lang" aria-label="Language">__LANG_OPTIONS__</select>
    </div>
  </div>
</header>

<main class="wrap">
  <div class="stats">
    <div class="stat"><b>__COUNT__</b><span id="s-projects">projects</span></div>
    <div class="stat"><b>__SECTIONS__</b><span id="s-cats">categories</span></div>
    <div class="stat"><b>__OFFICIAL__</b><span id="s-official">official repos</span></div>
    <div class="stat"><b>__LANGS__</b><span id="s-langs">languages</span></div>
  </div>

  <div class="grid2" style="margin-top:16px">
    <div class="panel prose">
      <h2 id="t-what">What is Blood</h2>
      <div id="p-what"></div>
      <p><a href="https://github.com/anomalyco/blood" target="_blank" rel="noopener">anomalyco/blood ↗</a> · <a href="https://blood-watch.kit-langton.workers.dev" target="_blank" rel="noopener">ecosystem tracker ↗</a></p>
      <div class="warn" id="p-warn"></div>
    </div>
    <div class="panel">
      <h2 id="t-start">Start here</h2>
      <div class="codehead"><span>terminal</span><button class="copy" id="copybtn" type="button">copy</button></div>
      <pre><code>__INSTALL__</code></pre>
      <p style="font-size:.83rem;color:var(--muted);margin:12px 0 0" id="p-agent"></p>
    </div>
  </div>

  <div id="list"></div>
  <div class="empty" id="empty">No projects match that search.</div>
</main>

<footer>
  <div class="wrap">
    <div class="links">
      <a href="https://github.com/hongducdev/awesome-blood" target="_blank" rel="noopener">GitHub repo</a>
      <a href="https://github.com/hongducdev/awesome-blood/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Contributing</a>
      <a href="https://github.com/hongducdev/awesome-blood/issues/new/choose" target="_blank" rel="noopener">Suggest a project</a>
      <a href="https://awesome.re" target="_blank" rel="noopener">awesome.re</a>
    </div>
    <div id="footnote"></div>
  </div>
</footer>

<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const LANGS = DATA.langs;
const BY_CODE = Object.fromEntries(LANGS.map(l => [l.code, l]));
let lang = localStorage.getItem('ab-lang') || 'en';
if (!BY_CODE[lang]) lang = 'en';
let query = '';
let sectionFilter = 'all';

function host(url){ try { return new URL(url).host.replace('www.',''); } catch(e){ return url; } }
function escapeHtml(s){ return s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
function T(){ return BY_CODE[lang].site; }

function render(){
  const t = T(), ch = BY_CODE[lang].chrome;
  document.documentElement.lang = lang;
  document.title = t.title.replace('{n}', DATA.entries.length);
  document.getElementById('lang').value = lang;
  document.querySelector('.btn.primary').textContent = t.browse.replace('{n}', DATA.entries.length);
  document.getElementById('s-projects').textContent = t.projects;
  document.getElementById('s-cats').textContent = t.cats;
  document.getElementById('s-official').textContent = t.official;
  document.getElementById('s-langs').textContent = t.langs;
  document.getElementById('t-what').textContent = ch.what_title;
  document.getElementById('t-start').textContent = ch.start_title;
  document.getElementById('p-what').innerHTML = '<ul>' + ch.what_bullets.map(b => '<li>' + b + '</li>').join('') + '</ul>';
  document.getElementById('p-warn').textContent = ch.warning;
  document.getElementById('p-agent').innerHTML = ch.start_after;
  document.getElementById('empty').textContent = t.empty;
  document.getElementById('footnote').textContent = t.footnote;
  document.querySelector('.codehead span').textContent = 'terminal';

  const listEl = document.getElementById('list');
  const q = query.trim().toLowerCase();
  const matches = e => {
    if (sectionFilter !== 'all' && e.section !== sectionFilter) return false;
    if (!q) return true;
    const hay = [e.name, e.url, e.d[lang] || '', e.d.en || ''].join(' ').toLowerCase();
    return hay.includes(q);
  };
  const visible = DATA.entries.filter(matches);

  let html = '<div class="searchbar">' +
    '<label class="input"><span aria-hidden="true">⌕</span>' +
    '<input id="q" type="search" value="' + escapeHtml(query) + '" placeholder="' + escapeHtml(t.search) + '" autocomplete="off" spellcheck="false">' +
    '<kbd>/</kbd></label>' +
    '<span id="count" aria-live="polite">' + visible.length + ' / ' + DATA.entries.length + '</span></div>' +
    '<div class="chips">' + ['all'].concat(DATA.sections.map(s => s.key)).map(k => {
      const sec = DATA.sections.find(s => s.key === k);
      const label = k === 'all' ? t.all : (sec.names[lang] || sec.names.en);
      return '<button class="chip" type="button" data-key="' + k + '" aria-pressed="' + (sectionFilter === k) + '">' +
        escapeHtml(label) + (sec ? ' ' + sec.count : '') + '</button>';
    }).join('') + '</div>';

  for (const s of DATA.sections){
    const items = visible.filter(e => e.section === s.key);
    if (!items.length) continue;
    html += '<section class="group" id="sec-' + s.key + '"><h3>' + escapeHtml(s.names[lang] || s.names.en) +
      ' <span class="n">' + items.length + '</span></h3><div class="items">';
    for (const e of items){
      html += '<a class="item" href="' + e.url + '" target="_blank" rel="noopener">' +
        '<div class="t"><span class="name">' + escapeHtml(e.name) + '</span><span class="host">' + escapeHtml(host(e.url)) + '</span><span class="arrow">↗</span></div>' +
        '<div class="d">' + escapeHtml(e.d[lang] || e.d.en || '') + '</div></a>';
    }
    html += '</div></section>';
  }
  listEl.innerHTML = html;
  document.getElementById('empty').style.display = visible.length ? 'none' : 'block';

  const qEl = document.getElementById('q');
  qEl.addEventListener('input', () => {
    query = qEl.value; const pos = qEl.selectionStart; render();
    const n = document.getElementById('q'); n.focus(); n.setSelectionRange(pos, pos);
  });
  listEl.querySelectorAll('.chip').forEach(c => c.addEventListener('click', () => { sectionFilter = c.dataset.key; render(); }));
}

document.getElementById('lang').addEventListener('change', (ev) => { lang = ev.target.value; localStorage.setItem('ab-lang', lang); render(); });
document.getElementById('copybtn').addEventListener('click', async (ev) => {
  const text = document.querySelector('.codehead').nextElementSibling.innerText;
  try { await navigator.clipboard.writeText(text); ev.target.textContent = 'copied'; } catch(e){ ev.target.textContent = 'failed'; }
  setTimeout(() => { ev.target.textContent = 'copy'; }, 1400);
});
document.addEventListener('keydown', (e) => {
  if (e.key === '/' && document.activeElement.id !== 'q'){ const q = document.getElementById('q'); if (q){ e.preventDefault(); q.focus(); } }
});
render();
</script>
</body>
</html>
"""


def load_langs(entries):
    langs = []
    for code in LANG_ORDER:
        path = os.path.join(I18N_DIR, f"{code}.json")
        if not os.path.exists(path):
            continue
        blob = json.load(open(path, encoding="utf-8"))
        langs.append({"code": code, "native": blob.get("native", code), "chrome": blob["chrome"], "desc": blob["desc"]})
    return langs


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    langs = load_langs(data["entries"])
    codes = [l["code"] for l in langs]

    sections = []
    for s in data["sections"]:
        names = {l["code"]: l["chrome"]["sections"].get(s["key"], s["en"]) for l in langs}
        sections.append({"key": s["key"], "count": s["count"], "names": names})
    entries = []
    for e in data["entries"]:
        d = {"en": e["en"], "vi": e["vi"]}
        for l in langs:
            if l["code"] in ("en", "vi"):
                continue
            d[l["code"]] = l["desc"].get(e["url"]) or e["en"]
        entries.append({"name": e["name"], "url": e["url"], "section": e["section"], "d": d})

    payload = {
        "sections": sections,
        "entries": entries,
        "langs": [{"code": l["code"], "native": l["native"], "chrome": l["chrome"], "site": l["chrome"]["site"]} for l in langs],
    }

    os.makedirs(os.path.join(DOCS, "assets"), exist_ok=True)
    banner = os.path.join(ROOT, "assets", "banner.svg")
    if os.path.exists(banner):
        shutil.copyfile(banner, os.path.join(DOCS, "assets", "banner.svg"))

    official = len([e for e in entries if e["section"] == "Official"])
    options = "".join(f'<option value="{l["code"]}">{l["native"]}</option>' for l in langs)
    html = (HTML
            .replace("__COUNT__", str(len(entries)))
            .replace("__SECTIONS__", str(len(sections)))
            .replace("__OFFICIAL__", str(official))
            .replace("__LANGS__", str(len(langs)))
            .replace("__BROWSE__", f"Browse {len(entries)} projects")
            .replace("__LANG_OPTIONS__", options)
            .replace("__INSTALL__", INSTALL)
            .replace("__DATA__", json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print(f"wrote {OUT} ({len(html):,} bytes, {len(langs)} languages, {len(entries)} entries)")


if __name__ == "__main__":
    main()
