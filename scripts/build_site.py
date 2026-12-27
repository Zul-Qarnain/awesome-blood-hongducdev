#!/usr/bin/env python3
"""Build the GitHub Pages landing page (docs/index.html) from data/entries.json.

Run from the repository root:

    python3 scripts/build_site.py
"""
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "entries.json")
DOCS = os.path.join(ROOT, "docs")
OUT = os.path.join(DOCS, "index.html")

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
<meta name="description" content="A hand-picked, bilingual (English / Tiếng Việt) list of Blood programming language projects: official tools, learning material, editors, libraries, apps, games and AI agents.">
<link rel="icon" href="assets/banner.svg" type="image/svg+xml">
<meta property="og:title" content="Awesome Blood">
<meta property="og:description" content="__COUNT__ hand-picked Blood projects, in English and Vietnamese.">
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
.lang{display:inline-flex;border:1px solid var(--line2);border-radius:999px;overflow:hidden;background:var(--bg2)}
.lang button{font-family:var(--mono);font-size:.78rem;padding:8px 12px;background:transparent;border:0;color:var(--muted);cursor:pointer}
.lang button:hover{color:#fff}
.lang button[aria-pressed="true"]{background:var(--accent);color:#fff}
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
      <div class="lang" role="group" aria-label="Language">
        <button type="button" data-lang="en" aria-pressed="true">EN</button>
        <button type="button" data-lang="vi" aria-pressed="false">VI</button>
      </div>
    </div>
  </div>
</header>

<main class="wrap">
  <div class="stats">
    <div class="stat"><b>__COUNT__</b><span id="s-projects">projects</span></div>
    <div class="stat"><b>__SECTIONS__</b><span id="s-cats">categories</span></div>
    <div class="stat"><b>__OFFICIAL__</b><span id="s-official">official repos</span></div>
    <div class="stat"><b>2</b><span id="s-langs">languages</span></div>
  </div>

  <div class="grid2" style="margin-top:16px">
    <div class="panel prose">
      <h2 id="t-what">What is Blood</h2>
      <div id="p-what">
        <ul>
          <li>General-purpose, from <a href="https://anoma.ly" target="_blank" rel="noopener">Anomaly</a>; compiles to native code and WebAssembly.</li>
          <li><b>Memory-safe</b> with compile-time ownership checks and <b>no garbage collector</b>.</li>
          <li><b>Typed effects</b>, so tests can swap out services; incremental <code>blood check</code> and <code>blood test</code>.</li>
          <li>Compile-time <code>@derive</code> for JSON, CLI and HTTP; ships libraries for native UI, SQL, HTTP and more.</li>
        </ul>
      </div>
      <p><a href="https://github.com/anomalyco/blood" target="_blank" rel="noopener">anomalyco/blood ↗</a> · <a href="https://blood-watch.kit-langton.workers.dev" target="_blank" rel="noopener">ecosystem tracker ↗</a></p>
      <div class="warn" id="p-warn">Blood is early pre-alpha: expect breaking changes between releases, and treat every project listed here as experimental.</div>
    </div>
    <div class="panel">
      <h2 id="t-start">Start here</h2>
      <div class="codehead"><span>terminal</span><button class="copy" id="copybtn" type="button">copy</button></div>
      <pre><code>__INSTALL__</code></pre>
      <p style="font-size:.83rem;color:var(--muted);margin:12px 0 0" id="p-agent">Working with a coding agent? Hand it <a href="https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md" target="_blank" rel="noopener">skills/blood/SKILL.md</a> or <a href="https://blood-lang.org/llms.txt" target="_blank" rel="noopener">llms.txt</a> first.</p>
    </div>
  </div>

  <div id="list"></div>
  <div class="empty" id="empty">No projects match that search.</div>
</main>

<footer>
  <div class="wrap">
    <div class="links">
      <a href="https://github.com/hongducdev/awesome-blood" target="_blank" rel="noopener">GitHub repo</a>
      <a href="https://github.com/hongducdev/awesome-blood/blob/main/README.vi.md" target="_blank" rel="noopener">README tiếng Việt</a>
      <a href="https://github.com/hongducdev/awesome-blood/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Contributing</a>
      <a href="https://github.com/hongducdev/awesome-blood/issues/new/choose" target="_blank" rel="noopener">Suggest a project</a>
      <a href="https://awesome.re" target="_blank" rel="noopener">awesome.re</a>
    </div>
    <div id="footnote">Built by hand. Stats and the new-this-week list are refreshed from blood-watch data. Content CC0-1.0, Blood is MIT.</div>
  </div>
</footer>

<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const WHAT = {
  en: '<ul>' +
    '<li>General-purpose, from <a href="https://anoma.ly" target="_blank" rel="noopener">Anomaly</a>; compiles to native code and WebAssembly.</li>' +
    '<li><b>Memory-safe</b> with compile-time ownership checks and <b>no garbage collector</b>.</li>' +
    '<li><b>Typed effects</b>, so tests can swap out services; incremental <code>blood check</code> and <code>blood test</code>.</li>' +
    '<li>Compile-time <code>@derive</code> for JSON, CLI and HTTP; ships libraries for native UI, SQL, HTTP and more.</li>' +
    '</ul>',
  vi: '<ul>' +
    '<li>Ngôn ngữ đa dụng của <a href="https://anoma.ly" target="_blank" rel="noopener">Anomaly</a>, biên dịch ra mã máy native và WebAssembly.</li>' +
    '<li><b>An toàn bộ nhớ</b> nhờ kiểm tra ownership lúc compile, <b>không có garbage collector</b>.</li>' +
    '<li><b>Typed effects</b> để test thay được service; <code>blood check</code> và <code>blood test</code> chạy tăng dần.</li>' +
    '<li><code>@derive</code> lúc compile cho JSON, CLI, HTTP; kèm thư viện UI native, SQL, HTTP và hơn nữa.</li>' +
    '</ul>'
};
const T = {
  en: {
    browse:'Browse ' + DATA.entries.length + ' projects', projects:'projects', cats:'categories', official:'official repos', langs:'languages',
    what:'What is Blood', warn:'Blood is early pre-alpha: expect breaking changes between releases, and treat every project listed here as experimental.',
    start:'Start here', agent:'Working with a coding agent? Hand it <a href="https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md" target="_blank" rel="noopener">skills/blood/SKILL.md</a> or <a href="https://blood-lang.org/llms.txt" target="_blank" rel="noopener">llms.txt</a> first.',
    search:'Search projects, languages, tools…', all:'All', empty:'No projects match that search.',
    footnote:'Built by hand. Stats and the new-this-week list are refreshed from blood-watch data. Content CC0-1.0, Blood is MIT.',
    title:'Awesome Blood — ' + DATA.entries.length + ' hand-picked Blood projects'
  },
  vi: {
    browse:'Xem ' + DATA.entries.length + ' project', projects:'project', cats:'nhóm', official:'repo chính thức', langs:'ngôn ngữ',
    what:'Blood là gì', warn:'Blood còn ở tiền-alpha rất sớm: ngôn ngữ phá vỡ tương thích giữa các bản, mọi project ở đây đều là thử nghiệm.',
    start:'Bắt đầu từ đây', agent:'Làm việc với coding agent? Đưa nó <a href="https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md" target="_blank" rel="noopener">skills/blood/SKILL.md</a> hoặc <a href="https://blood-lang.org/llms.txt" target="_blank" rel="noopener">llms.txt</a> trước.',
    search:'Tìm project, ngôn ngữ, công cụ…', all:'Tất cả', empty:'Không có project nào khớp.',
    footnote:'Làm bằng tay. Số liệu và danh sách mới trong tuần lấy từ dữ liệu blood-watch. Nội dung CC0-1.0, Blood theo MIT.',
    title:'Awesome Blood — ' + DATA.entries.length + ' project Blood chọn lọc'
  }
};

let lang = localStorage.getItem('ab-lang') || 'en';
let query = '';
let sectionFilter = 'all';

function host(url){ try { return new URL(url).host.replace('www.',''); } catch(e){ return url; } }
function escapeHtml(s){ return s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }

function render(){
  const t = T[lang];
  document.documentElement.lang = (lang === 'vi') ? 'vi' : 'en';
  document.title = t.title;
  document.querySelectorAll('.lang button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));
  document.querySelector('.btn.primary').textContent = t.browse;
  document.getElementById('s-projects').textContent = t.projects;
  document.getElementById('s-cats').textContent = t.cats;
  document.getElementById('s-official').textContent = t.official;
  document.getElementById('s-langs').textContent = t.langs;
  document.getElementById('t-what').textContent = t.what;
  document.getElementById('t-start').textContent = t.start;
  document.getElementById('p-what').innerHTML = WHAT[lang];
  document.getElementById('p-warn').textContent = t.warn;
  document.getElementById('p-agent').innerHTML = t.agent;
  document.getElementById('empty').textContent = t.empty;
  document.getElementById('footnote').textContent = t.footnote;

  const listEl = document.getElementById('list');
  const q = query.trim().toLowerCase();
  const matches = e => {
    if (sectionFilter !== 'all' && e.section !== sectionFilter) return false;
    if (!q) return true;
    return (e.name + ' ' + e.en + ' ' + e.vi + ' ' + e.url).toLowerCase().includes(q);
  };
  const visible = DATA.entries.filter(matches);

  let html = '<div class="searchbar">' +
    '<label class="input"><span aria-hidden="true">⌕</span>' +
    '<input id="q" type="search" value="' + escapeHtml(query) + '" placeholder="' + escapeHtml(t.search) + '" autocomplete="off" spellcheck="false">' +
    '<kbd>/</kbd></label>' +
    '<span id="count" aria-live="polite">' + visible.length + ' / ' + DATA.entries.length + '</span></div>' +
    '<div class="chips">' + ['all'].concat(DATA.sections.map(s => s.key)).map(k => {
      const sec = DATA.sections.find(s => s.key === k);
      const label = k === 'all' ? t.all : sec[lang];
      return '<button class="chip" type="button" data-key="' + k + '" aria-pressed="' + (sectionFilter === k) + '">' +
        escapeHtml(label) + (sec ? ' ' + sec.count : '') + '</button>';
    }).join('') + '</div>';

  for (const s of DATA.sections){
    const items = visible.filter(e => e.section === s.key);
    if (!items.length) continue;
    html += '<section class="group" id="sec-' + s.key + '"><h3>' + escapeHtml(s[lang]) + ' <span class="n">' + items.length + '</span></h3><div class="items">';
    for (const e of items){
      html += '<a class="item" href="' + e.url + '" target="_blank" rel="noopener">' +
        '<div class="t"><span class="name">' + escapeHtml(e.name) + '</span><span class="host">' + escapeHtml(host(e.url)) + '</span><span class="arrow">↗</span></div>' +
        '<div class="d">' + escapeHtml(e[lang]) + '</div></a>';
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

document.querySelectorAll('.lang button').forEach(b => b.addEventListener('click', () => {
  lang = b.dataset.lang; localStorage.setItem('ab-lang', lang); render();
}));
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


def main():
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)

    os.makedirs(os.path.join(DOCS, "assets"), exist_ok=True)
    banner = os.path.join(ROOT, "assets", "banner.svg")
    if os.path.exists(banner):
        shutil.copyfile(banner, os.path.join(DOCS, "assets", "banner.svg"))

    official = len([e for e in data["entries"] if e["section"] == "Official"])
    html = (HTML
            .replace("__COUNT__", str(len(data["entries"])))
            .replace("__SECTIONS__", str(len(data["sections"])))
            .replace("__OFFICIAL__", str(official))
            .replace("__BROWSE__", f"Browse {len(data['entries'])} projects")
            .replace("__INSTALL__", INSTALL)
            .replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print(f"wrote {OUT} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
