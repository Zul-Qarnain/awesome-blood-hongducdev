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

# Raw string: the inline JavaScript contains regular expressions with backslashes.
HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awesome Blood — __COUNT__ hand-picked Blood projects</title>
<meta name="description" content="A hand-picked, multilingual list of Blood programming language projects: official tools, learning material, editors, libraries, apps, games and AI agents.">
<meta name="theme-color" content="#0b0b0c">
<link rel="icon" href="assets/banner.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/geist-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/geist-mono-latin.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:title" content="Awesome Blood">
<meta property="og:description" content="__COUNT__ hand-picked Blood projects, in six languages.">
<meta property="og:url" content="https://hongducdev.github.io/awesome-blood/">
<meta property="og:type" content="website">
<style>
@font-face{font-family:"Geist";font-style:normal;font-display:swap;font-weight:100 900;src:url("assets/fonts/geist-sans-latin.woff2") format("woff2");unicode-range:U+20-7E, U+A0-AC, U+AE-FF, U+131, U+152-153, U+2BC, U+2C6, U+2DA, U+2DC, U+300-301, U+303-304, U+308-309, U+323, U+2013-2014, U+2018-201A, U+201C-201E, U+2022, U+2026, U+2032-2033, U+2039-203A, U+2044, U+20AC, U+2122, U+2191, U+2193, U+2212}
@font-face{font-family:"Geist";font-style:normal;font-display:swap;font-weight:100 900;src:url("assets/fonts/geist-sans-extra.woff2") format("woff2");unicode-range:U+100-113, U+116-12B, U+12E-130, U+132-137, U+139-13E, U+141-148, U+14A-14D, U+150-151, U+154-17E, U+18F, U+192, U+1A0-1A1, U+1AF-1B0, U+1CD-1CE, U+1E4-1E9, U+218-21B, U+237, U+259, U+2B9, U+2C7-2C8, U+2D8-2D9, U+2DB, U+2DD, U+302, U+306-307, U+30A-30C, U+312, U+31B, U+326-328, U+335-338, U+39B, U+3A9, U+3BB-3BC, U+3C0, U+3C9, U+462-463, U+46A-46B, U+472-475, U+492-493, U+496-497, U+49A-49B, U+4A2-4A3, U+4AE-4AF, U+4B2-4B3, U+4B6-4B7, U+4BA-4BB, U+4C0, U+4CF, U+4D8-4D9, U+4E2-4E3, U+4E8-4E9, U+4EE-4EF, U+E3F, U+1E20-1E21, U+1E80-1E85, U+1E9E, U+1EA0-1EF9, U+2020-2021, U+2028-2029, U+2030, U+2070, U+2074-2079, U+2080-2089, U+20AA, U+20B1, U+20B4, U+20B9, U+20BD, U+2117, U+2153-2155, U+215B-215E, U+2190, U+2192, U+2194-2199, U+219D, U+21A9-21AA, U+21B0-21B1, U+21B3-21B5, U+21E4-21E5, U+21E7, U+2202, U+2206, U+220F, U+2211, U+221A, U+221E, U+222B, U+2236, U+2248, U+2260, U+2264-2265, U+2460-2468, U+24EA, U+24FF, U+25B2-25B3, U+25B6-25B7, U+25BC-25BD, U+25C0-25C1, U+25CA-25CC, U+25CF, U+2639-263A, U+2776-277E, U+3003, U+301C, U+A78B-A78C, U+F8FF, U+FB01-FB02}
@font-face{font-family:"Geist Mono";font-style:normal;font-display:swap;font-weight:100 900;src:url("assets/fonts/geist-mono-vietnamese.woff2") format("woff2");unicode-range:U+20, U+A0, U+102-103, U+110-111, U+128-129, U+168-169, U+1A0-1A1, U+1AF-1B0, U+300-301, U+303-304, U+306, U+308-309, U+31B, U+323, U+1EA0-1EF9}
@font-face{font-family:"Geist Mono";font-style:normal;font-display:swap;font-weight:100 900;src:url("assets/fonts/geist-mono-latin.woff2") format("woff2");unicode-range:U+20-7E, U+A0-AC, U+AE-FF, U+131, U+152-153, U+2BC, U+2C6, U+2DA, U+2DC, U+300-304, U+308-309, U+323, U+1EA0-1EA1, U+1EA4-1EAD, U+1EB8-1EB9, U+1EBE-1EC7, U+1ECC-1ECD, U+1ED0-1ED9, U+2013-2014, U+2018-201A, U+201C-201E, U+2022, U+2026, U+2032-2033, U+2039-203A, U+2044, U+20AC, U+2122, U+2191, U+2193, U+2212}
@font-face{font-family:"Geist Mono";font-style:normal;font-display:swap;font-weight:100 900;src:url("assets/fonts/geist-mono-extra.woff2") format("woff2");unicode-range:U+2D8-2D9, U+2DB, U+307, U+30A-30C, U+312, U+326-328, U+335-338, U+39B, U+3A9, U+3BB-3BC, U+3C0, U+E3F, U+2021, U+2028-2029, U+2030, U+2070, U+2074-2079, U+2080-2089, U+2107, U+2117, U+2153-2155, U+215B-215E, U+2190, U+2192, U+2194-2199, U+219D, U+21A9-21AA, U+21B0-21B1, U+21B3-21B5, U+21E4-21E5, U+21E7, U+2202, U+2206, U+220F, U+2211, U+221A, U+221E, U+222B, U+2236, U+2248, U+2260, U+2264-2265, U+2326-2327, U+232B, U+23CE, U+240B-240C, U+2423, U+2460-2468, U+24EA, U+24FF, U+25B2-25B3, U+25B6-25B7, U+25BC-25BD, U+25C0-25C1, U+25CA-25CC, U+25CF, U+2776-277E, U+3003, U+301C, U+F8FF}

:root{
  color-scheme:dark;
  --bg:#0b0b0c; --line:#26262a; --line-strong:#6e6e76;
  --fg:#efeff1; --text:#c9c9ce; --muted:#9a9aa2;
  --accent:#ff4054;
  --radius:2px;
  --bar:4.25rem;
  --sans:"Geist",system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;
  --mono:"Geist Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
}

/* Base */
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:calc(var(--bar) + 1rem)}
body{margin:0;background:var(--bg);color:var(--text);font:400 1rem/1.5 var(--sans)}
h1,h2,h3,p,ul,dl,dd,pre{margin:0;padding:0}
ul{list-style:none}
h1,h2,h3{color:var(--fg);font-weight:700;overflow-wrap:break-word}
a{color:var(--fg);text-decoration-color:var(--line-strong);text-decoration-thickness:1px;text-underline-offset:.2em}
a:hover{text-decoration-color:var(--accent)}
b{color:var(--fg);font-weight:700}
code,kbd{font-family:var(--mono);font-size:.9em}
button,input,select{font:inherit;color:inherit;border-radius:var(--radius)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
[hidden]{display:none !important}
.wrap{max-width:79rem;margin:0 auto;padding:0 1rem}
.skip{position:absolute;left:1rem;top:-6rem;z-index:3;padding:.6rem 1rem;background:var(--fg);color:var(--bg)}
.skip:focus{top:.5rem}

/* Masthead */
.top{display:flex;flex-wrap:wrap;align-items:center;column-gap:1rem;padding:.375rem 0;font:.8125rem/1.4 var(--mono)}
.brand{margin-right:auto;color:var(--muted)}
.top nav{order:3;width:100%;display:flex;flex-wrap:wrap;column-gap:1.25rem}
.top nav a{display:inline-flex;align-items:center;min-height:2.5rem;color:var(--text);text-decoration-color:transparent}
.top nav a:hover{color:var(--fg);text-decoration-color:var(--accent)}
#lang{height:2.5rem;max-width:6.5rem;padding:0 .5rem;border:1px solid var(--line-strong);background:var(--bg);cursor:pointer}
#lang:hover{border-color:var(--fg)}

/* The banner is cropped to its mark, wordmark and subtitle; narrow screens crop closer. */
.plate{position:relative;aspect-ratio:952/188;overflow:hidden;border:1px solid var(--line);border-radius:var(--radius)}
.plate img{position:absolute;width:126.05%;height:auto;left:-6.72%;top:-26.6%}

/* Statement and figures */
.intro{display:grid;gap:1.5rem;padding:1.5rem 0 2rem}
h1{max-width:21em;font-size:1.75rem;line-height:1.14;letter-spacing:-.022em;text-wrap:balance}
h1 a{text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:.12em}
h1 a:hover{color:var(--accent)}
.scope{max-width:42em;margin-top:.875rem}
.figures{display:grid;grid-template-columns:1fr 1fr;column-gap:1.5rem;border-bottom:1px solid var(--line)}
.figures div{display:flex;align-items:baseline;justify-content:space-between;gap:.75rem;padding:.5rem 0;border-top:1px solid var(--line)}
.figures dt{color:var(--muted);font:.8125rem/1.3 var(--mono)}
.figures dd{color:var(--fg);font-size:1.25rem;font-weight:700;line-height:1.3;font-variant-numeric:tabular-nums}

/* Search */
.finder-title{font-size:1rem;line-height:1.4}
.bar{position:sticky;top:0;z-index:2;padding:.5rem 0;background:var(--bg)}
.field{display:flex;align-items:center;gap:.75rem;height:3.25rem;padding-right:1rem;border:1px solid var(--line-strong);border-radius:var(--radius)}
.field:focus-within{border-color:var(--accent);outline:1px solid var(--accent)}
#q{flex:1;min-width:0;height:100%;padding:0 0 0 1rem;border:0;outline:0;background:transparent;color:var(--fg);font-size:1.0625rem;appearance:none}
#q::placeholder{color:var(--muted);opacity:1}
.field kbd{display:none;padding:0 .45rem;border:1px solid var(--line-strong);border-radius:var(--radius);color:var(--muted);font-size:.8125rem}
#count{color:var(--muted);font:.8125rem/1 var(--mono);font-variant-numeric:tabular-nums;white-space:nowrap}

/* Categories: wrapped chips on small screens, a table of contents on wide ones */
.chips{display:flex;flex-wrap:wrap;gap:.5rem;padding:.5rem 0 1.5rem}
.chip{display:inline-flex;align-items:center;gap:.6rem;min-height:2.5rem;padding:.25rem .75rem;border:1px solid var(--line);background:transparent;font-size:.875rem;line-height:1.3;text-align:left;cursor:pointer}
.chip .n{color:var(--muted);font:.75rem/1 var(--mono);font-variant-numeric:tabular-nums}
.chip:hover{border-color:var(--line-strong);color:var(--fg)}
.chip[aria-pressed="true"]{border-color:var(--accent);color:var(--accent);font-weight:700}
.chip[aria-pressed="true"] .n{color:inherit}

/* Entries */
.note{max-width:52em;padding-bottom:2rem;font-size:.875rem}
.group{margin-bottom:3rem}
.group h3{display:flex;align-items:baseline;justify-content:space-between;gap:1rem;padding:.625rem 0 .75rem;border-top:1px solid var(--line-strong);font-size:1.25rem;line-height:1.3;letter-spacing:-.01em}
.group h3 .n{color:var(--muted);font:400 .8125rem/1 var(--mono);letter-spacing:0;white-space:nowrap}
.item{position:relative;display:grid;gap:.375rem;padding:.75rem 1.75rem .8125rem 0;border-top:1px solid var(--line);color:var(--text);text-decoration:none}
.name{display:block;color:var(--fg);font-weight:700;line-height:1.375;overflow-wrap:anywhere;text-decoration:underline transparent 1px;text-underline-offset:.2em}
.host{display:block;overflow:hidden;color:var(--muted);font:.75rem/1.5 var(--mono);text-overflow:ellipsis;white-space:nowrap}
.desc{font-size:.9375rem;line-height:1.47;overflow-wrap:break-word}
.arrow{position:absolute;right:.125rem;top:.75rem;color:var(--muted);line-height:1.375}
.item:hover,.item:focus-visible{border-top-color:var(--accent)}
.item:hover .name,.item:focus-visible .name{text-decoration-color:var(--accent)}
.item:hover .desc{color:var(--fg)}
.item:hover .arrow,.item:focus-visible .arrow{color:var(--accent)}
#empty{padding:1.25rem 0 4rem;border-top:1px solid var(--line-strong);color:var(--fg)}

/* Reference: what Blood is, how to install it */
.reference{display:grid;gap:3rem;padding:2rem 0 3.5rem;border-top:1px solid var(--line-strong)}
.reference > section{min-width:0}
.reference h2{margin-bottom:1rem;font-size:1.5rem;line-height:1.25;letter-spacing:-.015em}
.facts li{padding:.75rem 0;border-top:1px solid var(--line)}
.sources{display:flex;flex-wrap:wrap;column-gap:1.5rem;padding-top:.25rem;border-top:1px solid var(--line);font:.8125rem/1.4 var(--mono)}
.sources a{display:inline-flex;align-items:center;min-height:2.5rem}
.snippet{border:1px solid var(--line);border-radius:var(--radius)}
.snippet-head{display:flex;align-items:center;justify-content:space-between;padding-left:1rem;border-bottom:1px solid var(--line);color:var(--muted);font:.8125rem/1.4 var(--mono)}
#copybtn{min-height:2.5rem;padding:0 1rem;border:0;border-left:1px solid var(--line);background:transparent;color:var(--fg);cursor:pointer}
#copybtn:hover{color:var(--accent)}
pre{overflow-x:auto;padding:1rem;color:var(--fg);font-size:.875rem;line-height:1.65;tab-size:2}
.after{max-width:46em;margin-top:1rem;font-size:.9375rem;overflow-wrap:break-word}

/* Colophon */
.colophon{padding:1rem 0 2.5rem;border-top:1px solid var(--line);color:var(--muted);font-size:.875rem}
.colophon nav{display:flex;flex-wrap:wrap;column-gap:1.5rem;margin-bottom:.5rem}
.colophon nav a{display:inline-flex;align-items:center;min-height:2.5rem;color:var(--text)}
.colophon nav a:hover{color:var(--fg)}

:lang(ja) h1,:lang(zh-CN) h1{line-height:1.3;letter-spacing:0}

@media (min-width:40rem){
  .item{grid-template-columns:minmax(0,15rem) minmax(0,1fr);column-gap:2rem;padding-right:2.5rem}
  .figures{grid-template-columns:repeat(4,1fr)}
  h1{font-size:2.25rem}
  .field kbd{display:block}
  .top{column-gap:1.5rem}
  #lang{max-width:none}
}
@media (min-width:62rem){
  .wrap{padding:0 2rem}
  .top nav{order:0;width:auto}
  .plate{aspect-ratio:1200/182}
  .plate img{width:100%;left:0;top:-30.77%}
  .intro{grid-template-columns:minmax(0,1fr) 17rem;gap:4rem;padding:2rem 0 2.25rem}
  .figures{grid-template-columns:1fr;align-self:start}
  h1{font-size:2.625rem}
  .index{display:grid;grid-template-columns:15rem minmax(0,1fr);column-gap:3rem;padding-top:1rem}
  .chips{position:sticky;top:calc(var(--bar) + 1rem);align-self:start;flex-direction:column;flex-wrap:nowrap;gap:0;max-height:calc(100vh - var(--bar) - 2rem);overflow-y:auto;padding:0;border-bottom:1px solid var(--line)}
  .chip{justify-content:space-between;flex:none;min-height:2rem;padding:.25rem .5rem .25rem 0;border:0;border-top:1px solid var(--line);border-radius:0}
  .chip:hover{border-color:var(--line)}
  .chip[aria-pressed="true"]{border-color:var(--line)}
  .chip:focus-visible{outline-offset:-2px}
  .reference{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:4rem}
}
@media (min-width:62rem) and (pointer:coarse){
  .chip{min-height:2.5rem}
}
@media (prefers-reduced-motion:no-preference){
  .item,.arrow,.name,.desc,.chip{transition:color .12s,border-color .12s,text-decoration-color .12s}
}
</style>
</head>
<body>
<a class="skip" id="skip" href="#list">__BROWSE__</a>

<header class="wrap">
  <div class="top">
    <span class="brand">hongducdev / awesome-blood</span>
    <nav id="nav-top" aria-label="Contents">
      <a id="n-what" href="#what">What is Blood</a>
      <a id="n-start" href="#start">Start here</a>
      <a href="https://blood-lang.org" target="_blank" rel="noopener">blood-lang.org</a>
      <a href="https://github.com/hongducdev/awesome-blood" target="_blank" rel="noopener">GitHub</a>
    </nav>
    <select id="lang" aria-label="Language">__LANG_OPTIONS__</select>
  </div>

  <div class="plate"><img src="assets/banner.svg" width="1200" height="360" alt="Awesome Blood"></div>

  <div class="intro">
    <div>
      <h1 id="statement">A hand-picked list of everything worth knowing in the Blood ecosystem</h1>
      <p class="scope" id="scope"></p>
    </div>
    <dl class="figures">
      <div><dt id="s-projects">projects</dt><dd>__COUNT__</dd></div>
      <div><dt id="s-cats">categories</dt><dd>__SECTIONS__</dd></div>
      <div><dt id="s-official">official repos</dt><dd>__OFFICIAL__</dd></div>
      <div><dt id="s-langs">languages</dt><dd>__LANGS__</dd></div>
    </dl>
  </div>
</header>

<main class="wrap">
  <div class="finder">
    <h2 class="finder-title"><label for="q" id="t-browse">__BROWSE__</label></h2>
    <div class="bar" id="bar">
      <div class="field">
        <input id="q" type="search" autocomplete="off" autocapitalize="off" spellcheck="false" aria-keyshortcuts="/" aria-controls="list">
        <kbd aria-hidden="true">/</kbd>
        <span id="count" role="status" aria-live="polite">__COUNT__ / __COUNT__</span>
      </div>
    </div>
    <div class="index">
      <div class="chips" id="chips" role="group" aria-label="categories"></div>
      <div id="list" tabindex="-1">
        <p class="note" id="p-warn"></p>
        <div id="groups"></div>
        <p id="empty" hidden></p>
      </div>
    </div>
  </div>

  <div class="reference">
    <section id="what" aria-labelledby="t-what">
      <h2 id="t-what">What is Blood</h2>
      <ul class="facts" id="p-what" role="list"></ul>
      <p class="sources">
        <a href="https://github.com/anomalyco/blood" target="_blank" rel="noopener">anomalyco/blood</a>
        <a id="l-tracker" href="https://blood-watch.kit-langton.workers.dev" target="_blank" rel="noopener">ecosystem tracker</a>
      </p>
    </section>
    <section id="start" aria-labelledby="t-start">
      <h2 id="t-start">Start here</h2>
      <div class="snippet">
        <div class="snippet-head"><span>terminal</span><button id="copybtn" type="button" aria-live="polite">Copy</button></div>
        <pre tabindex="0" role="region" aria-labelledby="t-start"><code id="install">__INSTALL__</code></pre>
      </div>
      <p class="after" id="p-agent"></p>
    </section>
  </div>
</main>

<footer class="wrap">
  <div class="colophon">
    <nav aria-label="Awesome Blood">
      <a id="l-repo" href="https://github.com/hongducdev/awesome-blood" target="_blank" rel="noopener">GitHub repo</a>
      <a id="l-contrib" href="https://github.com/hongducdev/awesome-blood/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Contributing</a>
      <a id="l-suggest" href="https://github.com/hongducdev/awesome-blood/issues/new/choose" target="_blank" rel="noopener">Suggest a project</a>
      <a href="https://awesome.re" target="_blank" rel="noopener">awesome.re</a>
    </nav>
    <p id="footnote"></p>
    <p class="typeface">Set in <a href="https://vercel.com/font" target="_blank" rel="noopener">Geist</a> by Vercel, SIL Open Font License.</p>
  </div>
</footer>

<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const BY_CODE = Object.fromEntries(DATA.langs.map(l => [l.code, l]));
const TOTAL = DATA.entries.length;

// Neutral interface labels that the i18n files do not carry.
const LABELS = {
  'en':    { copy: 'Copy', copied: 'Copied', failed: 'Failed', repo: 'GitHub repo', suggest: 'Suggest a project', tracker: 'ecosystem tracker' },
  'vi':    { copy: 'Sao chép', copied: 'Đã chép', failed: 'Lỗi', repo: 'Repo GitHub', suggest: 'Đề xuất project', tracker: 'tracker hệ sinh thái' },
  'zh-CN': { copy: '复制', copied: '已复制', failed: '失败', repo: 'GitHub 仓库', suggest: '推荐项目', tracker: '生态追踪' },
  'ja':    { copy: 'コピー', copied: 'コピー済み', failed: '失敗', repo: 'GitHub リポジトリ', suggest: 'プロジェクトを提案', tracker: 'エコシステムトラッカー' },
  'es':    { copy: 'Copiar', copied: 'Copiado', failed: 'Error', repo: 'Repo en GitHub', suggest: 'Sugerir un proyecto', tracker: 'tracker del ecosistema' },
  'pt-BR': { copy: 'Copiar', copied: 'Copiado', failed: 'Erro', repo: 'Repositório no GitHub', suggest: 'Sugerir um projeto', tracker: 'tracker do ecossistema' }
};

const $ = id => document.getElementById(id);

// Storage can be blocked (private mode, some file:// setups); the page still works without it.
function loadLang(){
  let saved = null;
  try { saved = localStorage.getItem('ab-lang'); } catch (e) {}
  return BY_CODE[saved] ? saved : 'en';
}
function saveLang(){
  try { localStorage.setItem('ab-lang', lang); } catch (e) {}
}

let lang = loadLang();
let section = 'all';
let groups = [];   // [{ key, el, countEl, rows: [{ el, text }] }], rebuilt when the language changes

function labels(){ return LABELS[lang] || LABELS.en; }

function escapeHtml(s){
  return s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
}
function inlineCode(s){
  return escapeHtml(s).replace(/`([^`]+)`/g, '<code>$1</code>');
}
// The i18n strings use a small Markdown subset: `code`, **bold** and [links](url).
function inlineMarkdown(s){
  return inlineCode(s)
    .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
    .replace(/\[([^\]]+)\]\((https?:[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
}

// Host name, plus owner/repo for GitHub links, where the host alone says little.
function host(url){
  try {
    const u = new URL(url);
    const name = u.host.replace(/^www\./, '');
    const path = u.pathname.split('/').filter(Boolean).slice(0, 2);
    return name === 'github.com' ? [name].concat(path).join('/') : name;
  } catch (e) { return url; }
}

function renderText(){
  const chrome = BY_CODE[lang].chrome, site = BY_CODE[lang].site, ui = labels();
  const browse = site.browse.replace('{n}', TOTAL);
  const text = {
    'skip': browse, 't-browse': browse,
    's-projects': site.projects, 's-cats': site.cats, 's-official': site.official, 's-langs': site.langs,
    't-what': chrome.what_title, 'n-what': chrome.what_title,
    't-start': chrome.start_title, 'n-start': chrome.start_title,
    'empty': site.empty, 'footnote': site.footnote, 'copybtn': ui.copy,
    'l-repo': ui.repo, 'l-contrib': chrome.contrib_title, 'l-suggest': ui.suggest, 'l-tracker': ui.tracker
  };
  for (const id in text) $(id).textContent = text[id];

  document.documentElement.lang = lang;
  document.title = site.title.replace('{n}', TOTAL);
  $('lang').value = lang;
  $('lang').setAttribute('aria-label', site.langs);
  $('chips').setAttribute('aria-label', site.cats);
  $('nav-top').setAttribute('aria-label', chrome.contents_title);
  $('q').placeholder = site.search;

  // The tagline is "**statement** — scope": the bold part is the headline, the rest its subline.
  const parts = chrome.tagline.match(/^\*\*(.+?)\*\*(.*)$/) || ['', chrome.tagline, ''];
  const scope = parts[2].replace(/^[\s—–:：-]+/, '');
  $('statement').innerHTML = inlineMarkdown(parts[1]);
  $('scope').innerHTML = inlineMarkdown(scope.charAt(0).toUpperCase() + scope.slice(1));

  $('p-warn').innerHTML = inlineMarkdown(chrome.warning);
  $('p-agent').innerHTML = inlineMarkdown(chrome.start_after);
  $('p-what').innerHTML = chrome.what_bullets.map(b => '<li>' + b + '</li>').join('');
}

function sectionName(s){ return s.names[lang] || s.names.en; }

function renderChips(){
  const all = { key: 'all', label: BY_CODE[lang].site.all, count: TOTAL };
  const rest = DATA.sections.map(s => ({ key: s.key, label: sectionName(s), count: s.count }));
  $('chips').innerHTML = [all].concat(rest).map(c =>
    '<button class="chip" type="button" data-key="' + escapeHtml(c.key) + '" aria-pressed="' + (c.key === section) + '">' +
    '<span>' + escapeHtml(c.label) + '</span> <span class="n">' + c.count + '</span></button>'
  ).join('');
}

function renderList(){
  const describe = e => e.d[lang] || e.d.en || '';
  const bySection = DATA.sections.map(s => ({ s: s, entries: DATA.entries.filter(e => e.section === s.key) }));

  $('groups').innerHTML = bySection.map(({ s, entries }) =>
    '<section class="group" aria-labelledby="sec-' + s.key + '">' +
    '<h3><span id="sec-' + s.key + '">' + escapeHtml(sectionName(s)) + '</span> <span class="n"></span></h3>' +
    '<ul role="list">' + entries.map(e =>
      '<li><a class="item" href="' + escapeHtml(e.url) + '" target="_blank" rel="noopener">' +
      '<span><span class="name">' + escapeHtml(e.name) + '</span> <span class="host">' + escapeHtml(host(e.url)) + '</span></span> ' +
      '<span class="desc">' + inlineCode(describe(e)) + '</span>' +
      '<span class="arrow" aria-hidden="true">↗&#xFE0E;</span></a></li>'
    ).join('') + '</ul></section>'
  ).join('');

  const sectionEls = $('groups').children;
  groups = bySection.map(({ s, entries }, i) => {
    const rowEls = sectionEls[i].querySelectorAll('li');
    return {
      key: s.key,
      el: sectionEls[i],
      countEl: sectionEls[i].querySelector('.n'),
      rows: entries.map((e, j) => ({ el: rowEls[j], text: [e.name, e.url, describe(e)].join(' ').toLowerCase() }))
    };
  });
}

// Filtering only toggles visibility, so the search field keeps its focus, caret and IME state.
function applyFilter(){
  const q = $('q').value.trim().toLowerCase();
  let visible = 0;
  for (const g of groups){
    const inSection = section === 'all' || section === g.key;
    let shown = 0;
    for (const row of g.rows){
      const match = inSection && (!q || row.text.includes(q));
      row.el.hidden = !match;
      if (match) shown++;
    }
    g.el.hidden = shown === 0;
    g.countEl.textContent = shown === g.rows.length ? shown : shown + ' / ' + g.rows.length;
    visible += shown;
  }
  $('count').textContent = visible + ' / ' + TOTAL;
  $('empty').hidden = visible > 0;
  $('chips').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c.dataset.key === section));
}

// Bring the results under the sticky search bar when they start above it or sit below the fold.
function revealResults(){
  const top = $('list').getBoundingClientRect().top;
  const edge = $('bar').offsetHeight + 16;
  const height = window.visualViewport ? window.visualViewport.height : window.innerHeight;
  if (top < edge - 1 || top > height - 200) window.scrollBy(0, top - edge);
}

function render(){
  renderText();
  renderChips();
  renderList();
  applyFilter();
}

async function copyText(text){
  try { await navigator.clipboard.writeText(text); return true; } catch (e) {}
  // Fallback for contexts where the Clipboard API is unavailable.
  const area = document.createElement('textarea');
  area.value = text;
  area.style.position = 'fixed';
  area.style.opacity = '0';
  document.body.appendChild(area);
  area.select();
  let ok = false;
  try { ok = document.execCommand('copy'); } catch (e) {}
  area.remove();
  $('copybtn').focus();
  return ok;
}

$('lang').addEventListener('change', ev => { lang = ev.target.value; saveLang(); render(); });
$('q').addEventListener('input', () => { applyFilter(); if ($('q').value.trim()) revealResults(); });
$('chips').addEventListener('click', ev => {
  const chip = ev.target.closest('.chip');
  if (!chip) return;
  section = chip.dataset.key;
  applyFilter();
  revealResults();
});

let copyTimer = 0;
$('copybtn').addEventListener('click', async () => {
  const ok = await copyText($('install').textContent);
  $('copybtn').textContent = ok ? labels().copied : labels().failed;
  clearTimeout(copyTimer);
  copyTimer = setTimeout(() => { $('copybtn').textContent = labels().copy; }, 1600);
});

document.addEventListener('keydown', ev => {
  if (ev.key !== '/' || ev.ctrlKey || ev.metaKey || ev.altKey) return;
  if (/^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement.tagName)) return;
  ev.preventDefault();
  $('q').focus();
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
    font_src = os.path.join(ROOT, "assets", "fonts")
    font_dst = os.path.join(DOCS, "assets", "fonts")
    os.makedirs(font_dst, exist_ok=True)
    for name in sorted(os.listdir(font_src)):
        if name.endswith((".woff2", ".txt")):
            shutil.copyfile(os.path.join(font_src, name), os.path.join(font_dst, name))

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
