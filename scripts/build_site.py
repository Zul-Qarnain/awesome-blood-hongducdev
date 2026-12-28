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
# The hero shows only the download-and-install command, on one line.
INSTALL_LINE = " ".join(line.strip() for line in INSTALL.splitlines()[:2])

# Raw string: the inline JavaScript contains regular expressions with backslashes.
HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awesome Blood — __COUNT__ hand-picked Blood projects</title>
<meta name="description" content="A hand-picked, multilingual list of Blood programming language projects: official tools, learning material, editors, libraries, apps, games and AI agents.">
<meta name="theme-color" content="#070707">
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
@font-face{font-family:"Geist Serif";font-style:normal;font-display:swap;font-weight:400;src:url("assets/fonts/geist-serif-vietnamese.woff2") format("woff2");unicode-range:U+20, U+A0, U+102-103, U+110-111, U+128-129, U+168-169, U+1A0-1A1, U+1AF-1B0, U+300-301, U+303-304, U+306, U+308-309, U+31B, U+323, U+329, U+1EA0-1EF9, U+20AB}
@font-face{font-family:"Geist Serif";font-style:normal;font-display:swap;font-weight:400;src:url("assets/fonts/geist-serif-latin.woff2") format("woff2");unicode-range:U+20-7E, U+A0-A3, U+A5-AB, U+AE-B0, U+B4, U+B6-B8, U+BA-BB, U+BF-FF, U+131, U+152-153, U+2C6, U+2DA, U+2DC, U+300-304, U+308-309, U+323, U+329, U+1EA0-1EA1, U+1EA4-1EAD, U+1EB8-1EB9, U+1EBE-1EC7, U+1ECC-1ECD, U+1ED0-1ED9, U+2013-2014, U+2018-201A, U+201C-201E, U+2022, U+2026, U+2039-203A, U+2044, U+20AC, U+2122, U+2191, U+2193, U+2212}
@font-face{font-family:"Geist Pixel";font-style:normal;font-display:swap;font-weight:400;src:url("assets/fonts/geist-pixel-latin.woff2") format("woff2");unicode-range:U+20-7E, U+A0-AC, U+AE-FF, U+131, U+152-153, U+2BB, U+2C6, U+2DA, U+2DC, U+300-301, U+303-304, U+308, U+2013-2014, U+2018-201A, U+201C-201E, U+2022, U+2026, U+2032-2033, U+2039-203A, U+2044, U+20AC, U+2122, U+2191, U+2193, U+2212}
@font-face{font-family:"Geist Pixel";font-style:normal;font-display:swap;font-weight:400;src:url("assets/fonts/geist-pixel-extra.woff2") format("woff2");unicode-range:U+2D8-2D9, U+2DB, U+302, U+306-307, U+30A-30C, U+312, U+326-328, U+39B, U+3A9, U+3BB-3BC, U+3C0, U+1EBC-1EBD, U+2021, U+2028-2029, U+2030, U+2116-2117, U+2120, U+2190, U+2192, U+2194-2199, U+21A9-21AA, U+21B0-21B1, U+21B4-21B5, U+21E4-21E5, U+21E7, U+2202, U+2206, U+220F, U+2211, U+221A, U+221E, U+222B, U+2248, U+2260, U+2264-2265, U+25B2, U+25CA, U+301C, U+F8FF, U+FB01-FB02}

:root{
  color-scheme:dark;
  --bg:#070707; --panel:#111; --panel-2:#161616; --line:#1e1e1e; --line-2:#2a2a2c;
  --fg:#ececea; --text:#c9c9c8; --muted:#8a8a8f; --dim:#4a4a4a;
  --accent:#f21f45; --accent-2:#ff4d5a; --on-accent:#080808;
  /* Hand-drawn marker stroke: an uneven filled outline, stretched to the width of its label. */
  --marker:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 6' preserveAspectRatio='none'%3E%3Cpath fill='%23f21f45' d='M0 2.4 6 1.5 13 2 22 1.1 31 2.1 38 1.4 47 .5 55 1.3 63 .7 74 1.9 83 1.2 91 2.2 100 1.6 99.3 4.1 92 5 84 4.1 73 5.2 64 4 56 4.4 45 3.8 35 5.3 26 4.5 17 5.6 8 4.6 .6 5.1Z'/%3E%3C/svg%3E");
  --sans:"Geist",system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;
  --mono:"Geist Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
  --serif:"Geist Serif",Georgia,"Times New Roman",serif;
  --pixel:"Geist Pixel","Geist Mono",ui-monospace,monospace;
  /* Motion: one decelerating curve for everything, two durations. */
  --ease:cubic-bezier(.22,.61,.36,1);
  --ease-out:cubic-bezier(.16,1,.3,1);
  --fast:.14s; --med:.24s;
}

/* Base */
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:2rem}
body{margin:0;background:var(--bg);color:var(--text);font:400 .875rem/1.6 var(--mono)}
h1,h2,h3,p,ul,dl,dd,pre{margin:0;padding:0}
ul{list-style:none}
a{color:var(--accent);text-decoration:none}
a:hover{color:var(--accent-2);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.25em}
b{color:var(--fg);font-weight:600}
code,kbd,pre{font-family:var(--mono);font-size:inherit}
code{color:var(--fg)}
button,input,select{font:inherit;color:inherit;border-radius:0}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
[hidden]{display:none !important}
.wrap{max-width:80rem;margin:0 auto;padding:0 1rem}
.skip{position:absolute;left:1rem;top:-6rem;z-index:3;padding:.6rem 1rem;background:var(--accent);color:var(--on-accent)}
.skip:focus{top:.5rem;color:var(--on-accent)}
.label{color:var(--fg);font:600 .9375rem/1.4 var(--mono);letter-spacing:.12em;text-transform:uppercase;overflow-wrap:break-word}
.marked{display:inline-block;padding-bottom:.55rem;background:var(--marker) 0 100%/100% 5px no-repeat}

/* Utility row */
.top{display:flex;flex-wrap:wrap;align-items:center;column-gap:1.25rem;padding-top:.75rem;color:var(--muted);font-size:.8125rem}
.brand{margin-right:auto}
.top nav{order:3;width:100%;display:flex;flex-wrap:wrap;column-gap:1.25rem;text-transform:lowercase}
.top nav a{display:inline-flex;align-items:center;min-height:2.5rem;color:inherit}
.top nav a:hover,.lang-btn:hover,.lang-btn[aria-expanded="true"]{color:var(--fg)}
/* Language picker: a button and a listbox, so the popup keeps our colours instead of the OS ones. */
.lang{position:relative}
.lang-btn{display:inline-flex;align-items:center;gap:.5rem;min-height:2.5rem;padding:0;border:0;background:transparent;color:inherit;font:inherit;cursor:pointer}
.lang-btn svg{flex:none;width:.6875rem;height:.6875rem;transition:transform var(--med) var(--ease)}
.lang-btn[aria-expanded="true"] svg{transform:rotate(180deg)}
.lang-menu{position:absolute;right:0;top:100%;z-index:6;min-width:11.5rem;margin:0;padding:.25rem 0;border:1px solid var(--line);border-radius:2px;background:var(--panel)}
.lang-menu li{display:flex;align-items:center;min-height:2.25rem;padding:0 .875rem;color:var(--text);font-size:.8125rem;white-space:nowrap;cursor:pointer}
.lang-menu li:hover,.lang-menu li:focus{outline:0;background:var(--panel-2);color:var(--fg)}
.lang-menu li[aria-selected="true"]{color:var(--accent);box-shadow:inset 2px 0 0 var(--accent)}

/* Hero */
.hero{padding:3rem 0 7.5rem}
h1{color:var(--accent);font:900 clamp(2.75rem,8.5vw,5.5rem)/.9 var(--sans);letter-spacing:-.02em;text-transform:uppercase}
.drop{display:inline-block;width:auto;height:.76em;margin-right:.14em;vertical-align:-.02em}
.lede{max-width:27em;margin-top:2rem;color:var(--fg);font:400 1.375rem/1.3 var(--serif);text-wrap:balance}
.scope{max-width:46em;margin-top:1.5rem;color:var(--fg);font-size:1rem;line-height:1.75}
mark{display:inline-block;padding:2px 6px;border-radius:2px;background:var(--accent);color:var(--on-accent);font-weight:500;line-height:1.3;text-transform:uppercase;clip-path:polygon(0 7%,17% 0,41% 6%,64% 0,86% 5%,100% 0,99.2% 52%,100% 95%,79% 100%,53% 94%,28% 100%,9% 95%,0 100%,.8% 47%)}
.warning{max-width:58em;margin-top:1.5rem;color:var(--muted);font-size:.875rem}
.warning b{color:var(--accent);font-weight:400}
.warning a{color:inherit;text-decoration:underline;text-decoration-color:var(--dim);text-underline-offset:.25em}
.warning a:hover{color:var(--fg)}
.quick{max-width:62rem;margin-top:2rem}
.quick .label{font-size:.8125rem;font-weight:500}
.command{display:flex;align-items:center;gap:1rem;min-height:3.5rem;margin-top:.875rem;padding:.5rem 1.25rem;border-radius:2px;background:var(--panel)}
.command code{flex:1;min-width:0;padding:.5rem 0;font-size:.8125rem;overflow-wrap:anywhere}
.copy{flex:none;min-width:2.5rem;min-height:2.5rem;padding:0;border:0;background:transparent;color:var(--muted);font-size:.8125rem;text-transform:lowercase;cursor:pointer}
.copy:hover{color:var(--fg)}
.cta{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1.5rem;margin-top:1.25rem}
.cta a{display:inline-flex;align-items:center;min-height:2.75rem}
.cta .star{padding:0 1.125rem;border-radius:2px;background:#141414;color:var(--fg);font:500 .9375rem/1.3 var(--sans)}
.cta .star:hover{background:var(--line);text-decoration:none}
.star svg{flex:none;width:1.125rem;height:1.125rem;margin-right:.625rem}
.star .n{margin-left:1rem;padding-left:1rem;border-left:1px solid var(--line-2);color:var(--muted);white-space:nowrap}
.star .n span:first-child{font-family:var(--pixel)}

/* Browse: narrow heading and filters, wide search and table */
.browse{display:grid;grid-template-columns:minmax(0,1fr);gap:1rem}
.figures{display:flex;flex-wrap:wrap;gap:.125rem 1.25rem;margin-top:.75rem;color:var(--muted);font-size:.8125rem}
.figures div{display:flex;flex-direction:row-reverse;justify-content:flex-end;align-items:baseline;gap:.5em}
.figures dd{color:var(--fg);font:400 1rem/1.5 var(--pixel)}
.chips{display:flex;flex-wrap:wrap;gap:.25rem 1.5rem;margin-top:1rem}
.chip{display:flex;flex:none;align-items:center;gap:.625rem;min-height:2.75rem;padding:0;border:0;background:transparent;color:var(--muted);font-size:.8125rem;line-height:1.35;text-align:left;cursor:pointer}
.chip:focus-visible{outline-offset:-2px}
.chip .t{padding:.3rem 0 .45rem;background:var(--marker) 0 100%/0 5px no-repeat}
.chip .n{font-family:var(--pixel)}
.chip .fill{display:none}
.chip:hover,.chip[aria-pressed="true"]{color:var(--fg)}
.chip[aria-pressed="true"] .t{background-size:100% 5px}
.chip[aria-pressed="true"] .n{color:var(--accent)}

.results{min-width:0}
.bar{position:sticky;top:0;z-index:2;padding:.5rem 0;background:var(--bg)}
.field{display:flex;align-items:center;gap:1rem;height:3.5rem;padding-right:1.25rem;border-radius:2px;background:var(--panel)}
.field:focus-within{outline:2px solid var(--accent);background:var(--panel-2)}
#q{flex:1;min-width:0;height:100%;padding:0 0 0 1.25rem;border:0;outline:0;background:transparent;color:var(--fg);font-size:1rem;appearance:none}
#q::placeholder{color:var(--muted);opacity:1}
.field kbd{display:none;padding:0 .5rem;border:1px solid var(--line-2);border-radius:2px;background:var(--panel-2);color:var(--muted);font-size:.8125rem}
#count{color:var(--fg);font:400 .9375rem/1 var(--pixel);white-space:nowrap}

.group{padding-top:1.75rem}
.group h3{display:flex;align-items:baseline;justify-content:space-between;gap:1rem;padding-bottom:.75rem;font-size:.875rem}
.group h3 .n{color:var(--muted);font:400 .9375rem/1 var(--pixel);letter-spacing:0;white-space:nowrap}
.group ul{margin-bottom:1.75rem}
.item{position:relative;display:grid;gap:.25rem;padding:.75rem 2rem .75rem 0;border-top:1px solid var(--line);color:var(--muted)}
.item:hover{color:var(--text);text-decoration:none}
.name{display:block;color:var(--fg);font:600 .9375rem/1.4 var(--sans);overflow-wrap:anywhere}
.host{display:block;overflow:hidden;color:var(--muted);font-size:.75rem;text-overflow:ellipsis;white-space:nowrap}
.desc{font-size:.8125rem;overflow-wrap:break-word}
.desc code{color:var(--text)}
.arrow{position:absolute;right:.25rem;top:.75rem;color:var(--dim);line-height:1.4}
.item:hover,.item:focus-visible{border-top-color:var(--accent)}
.item:hover .arrow,.item:focus-visible .arrow{color:var(--accent)}
.item:focus-visible{outline-offset:-2px}
#empty{padding:2rem 0 4rem;color:var(--fg)}

/* Reference: what Blood is, how to install it */
.reference{display:grid;grid-template-columns:minmax(0,1fr);gap:4rem;padding:7.5rem 0 6rem}
.facts{margin-top:1.25rem}
.facts li{padding:.75rem 0;border-top:1px solid var(--line)}
.sources{display:flex;flex-wrap:wrap;column-gap:1.5rem;padding-top:.25rem;border-top:1px solid var(--line)}
.sources a{display:inline-flex;align-items:center;min-height:2.5rem}
.snippet{position:relative;margin-top:1.25rem;border-radius:2px;background:var(--panel)}
.snippet .copy{position:absolute;right:1.25rem;bottom:.5rem}
pre{overflow-x:auto;padding:1.25rem 1.25rem 3rem;font-size:.8125rem;line-height:1.75;tab-size:2}
.after{margin-top:1.25rem;color:var(--muted);overflow-wrap:break-word}

/* Colophon */
.colophon{padding:1rem 0 3rem;border-top:1px solid var(--line);color:var(--muted);font-size:.8125rem}
.colophon a{color:inherit}
.colophon a:hover{color:var(--fg)}
.colophon nav{display:flex;flex-wrap:wrap;column-gap:1.5rem;text-transform:lowercase}
.colophon nav a{display:inline-flex;align-items:center;min-height:2.5rem}
.footnote{max-width:44em;margin:1rem 0 .75rem;color:var(--text);font:400 1rem/1.5 var(--serif)}
.typeface a{text-decoration:underline;text-decoration-color:var(--dim);text-underline-offset:.25em}

:lang(ja) .label,:lang(zh-CN) .label{letter-spacing:.06em}

@media (min-width:40rem){
  .field kbd{display:block}
  .item{grid-template-columns:minmax(0,15rem) minmax(0,1fr);column-gap:2rem;padding-right:2.5rem}
}
@media (min-width:62rem){
  .wrap{padding:0 3rem}
  body{font-size:.9375rem}
  .top{padding-top:.875rem}
  .top nav{order:0;width:auto}
  .hero{padding:4.5rem 0 10rem}
  .lede{font-size:1.625rem}
  .scope{font-size:1.1rem}
  .warning{font-size:.9rem}
  .browse{grid-template-columns:15.5rem minmax(0,1fr);gap:4rem}
  .side{position:sticky;top:0;align-self:start;display:flex;flex-direction:column;max-height:100vh;padding:1.25rem 0}
  .chips{flex-direction:column;gap:0;min-height:0;overflow:hidden auto}
  .chip{min-height:2rem}
  .chip .t{flex:0 1 auto}
  .chip .fill{display:block;flex:1;height:.625rem;opacity:0;background:repeating-linear-gradient(45deg,var(--dim) 0 1px,transparent 1px 4px)}
  .chip:hover .fill{opacity:1}
  .chip[aria-pressed="true"] .fill{opacity:1;background:repeating-linear-gradient(45deg,var(--accent) 0 2px,transparent 2px 4px)}
  .reference{grid-template-columns:minmax(0,5fr) minmax(0,6fr);padding:10rem 0 7.5rem}
}
@media (min-width:62rem) and (pointer:coarse){
  .chip{min-height:2.5rem}
}
@media (prefers-reduced-motion:no-preference){
  html{scroll-behavior:smooth}
  a,button,select,.item,.field,.star,.copy,.skip,.chip .t,.chip .fill,.arrow{
    transition-duration:var(--med);transition-timing-function:var(--ease)
  }
  a,button,select,.star,.copy{transition-property:color,background-color,border-color,outline-color}
  .item{transition-property:border-color,color}
  .field{transition-property:background-color}
  .skip{transition-property:top}
  .arrow{transition-property:color,transform;transition-duration:var(--fast)}
  .item:hover .arrow,.item:focus-visible .arrow{transform:translate(2px,-2px)}
  /* The marker stroke draws itself from left to right when a filter becomes active. */
  .chip .t{transition-property:background-size;transition-duration:var(--med);transition-timing-function:var(--ease-out)}
  .chip .fill{transition-property:opacity}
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
    <div class="lang">
      <button class="lang-btn" id="lang-btn" type="button" aria-haspopup="listbox" aria-expanded="false" aria-controls="lang-menu" aria-label="Language"><span id="lang-name">English</span><svg viewBox="0 0 12 8" width="11" height="7" aria-hidden="true"><path d="M1 1.5 6 6.5 11 1.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
      <ul class="lang-menu" id="lang-menu" role="listbox" aria-label="Language" hidden></ul>
    </div>
  </div>

  <div class="hero">
    <h1><svg class="drop" viewBox="0 0 100 144" width="34" height="48" aria-hidden="true"><path d="M50 0C50 0 96 58 96 98a46 46 0 1 1-92 0C4 58 50 0 50 0Z" fill="var(--accent)"/></svg>Awesome Blood</h1>
    <p class="lede" id="statement"></p>
    <p class="scope" id="scope"></p>
    <p class="warning" id="p-warn"></p>

    <div class="quick">
      <p class="label marked" id="t-quick">Quick start</p>
      <div class="command" role="group" aria-labelledby="t-quick">
        <code id="install">__INSTALL_LINE__</code>
        <button class="copy" id="copybtn" type="button" data-copy="install" aria-live="polite">copy</button>
      </div>
    </div>

    <div class="cta">
      <a class="star" href="https://github.com/hongducdev/awesome-blood" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.5l3.1 7 7.4.8-5.5 5 1.6 7.4L12 17.9l-6.6 3.8L7 14.3l-5.5-5 7.4-.8z" fill="var(--accent)"/></svg><span id="l-star">Star on GitHub</span> <span class="n"><span>__COUNT__</span> <span id="l-star-unit">projects</span></span></a>
      <a href="https://github.com/hongducdev/awesome-blood/issues/new/choose" target="_blank" rel="noopener"><span id="l-suggest-top">Suggest a project</span><span aria-hidden="true">&nbsp;↗&#xFE0E;</span></a>
      <a href="https://awesome.re" target="_blank" rel="noopener">awesome.re<span aria-hidden="true">&nbsp;↗&#xFE0E;</span></a>
    </div>
  </div>
</header>

<main class="wrap">
  <div class="browse">
    <div class="side">
      <h2 class="label"><label for="q" id="t-browse">__BROWSE__</label></h2>
      <dl class="figures">
        <div><dt id="s-projects">projects</dt><dd>__COUNT__</dd></div>
        <div><dt id="s-cats">categories</dt><dd>__SECTIONS__</dd></div>
        <div><dt id="s-official">official repos</dt><dd>__OFFICIAL__</dd></div>
        <div><dt id="s-langs">languages</dt><dd>__LANGS__</dd></div>
      </dl>
      <div class="chips" id="chips" role="group" aria-label="categories"></div>
    </div>
    <div class="results">
      <div class="bar" id="bar">
        <div class="field">
          <input id="q" type="search" autocomplete="off" autocapitalize="off" spellcheck="false" aria-keyshortcuts="/" aria-controls="list">
          <kbd aria-hidden="true">/</kbd>
          <span id="count" role="status" aria-live="polite">__COUNT__ / __COUNT__</span>
        </div>
      </div>
      <div id="list" tabindex="-1">
        <div id="groups"></div>
        <p id="empty" hidden></p>
      </div>
    </div>
  </div>

  <div class="reference">
    <section id="what" aria-labelledby="t-what">
      <h2 class="label" id="t-what">What is Blood</h2>
      <ul class="facts" id="p-what" role="list"></ul>
      <p class="sources">
        <a href="https://github.com/anomalyco/blood" target="_blank" rel="noopener">anomalyco/blood</a>
        <a id="l-tracker" href="https://blood-watch.kit-langton.workers.dev" target="_blank" rel="noopener">ecosystem tracker</a>
      </p>
    </section>
    <section id="start" aria-labelledby="t-start">
      <h2 class="label" id="t-start">Start here</h2>
      <div class="snippet">
        <pre tabindex="0" role="region" aria-labelledby="t-start"><code id="setup">__INSTALL__</code></pre>
        <button class="copy" type="button" data-copy="setup" aria-live="polite">copy</button>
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
    <p class="footnote" id="footnote"></p>
    <p class="typeface">Set in <a href="https://vercel.com/font" target="_blank" rel="noopener">Geist Sans, Geist Mono, Geist Serif and Geist Pixel</a> by Vercel, SIL Open Font License.</p>
  </div>
</footer>

<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const BY_CODE = Object.fromEntries(DATA.langs.map(l => [l.code, l]));
const TOTAL = DATA.entries.length;

// Neutral interface labels that the i18n files do not carry.
const LABELS = {
  'en':    { quick: 'Quick start', star: 'Star on GitHub', copy: 'Copy', copied: 'Copied', failed: 'Failed', repo: 'GitHub repo', suggest: 'Suggest a project', tracker: 'ecosystem tracker' },
  'vi':    { quick: 'Cài nhanh', star: 'Gắn sao trên GitHub', copy: 'Sao chép', copied: 'Đã chép', failed: 'Lỗi', repo: 'Repo GitHub', suggest: 'Đề xuất project', tracker: 'tracker hệ sinh thái' },
  'zh-CN': { quick: '快速开始', star: '在 GitHub 上加星', copy: '复制', copied: '已复制', failed: '失败', repo: 'GitHub 仓库', suggest: '推荐项目', tracker: '生态追踪' },
  'ja':    { quick: 'クイックスタート', star: 'GitHub でスターする', copy: 'コピー', copied: 'コピー済み', failed: '失敗', repo: 'GitHub リポジトリ', suggest: 'プロジェクトを提案', tracker: 'エコシステムトラッカー' },
  'es':    { quick: 'Inicio rápido', star: 'Dar estrella en GitHub', copy: 'Copiar', copied: 'Copiado', failed: 'Error', repo: 'Repo en GitHub', suggest: 'Sugerir un proyecto', tracker: 'tracker del ecosistema' },
  'pt-BR': { quick: 'Início rápido', star: 'Dar estrela no GitHub', copy: 'Copiar', copied: 'Copiado', failed: 'Erro', repo: 'Repositório no GitHub', suggest: 'Sugerir um projeto', tracker: 'tracker do ecossistema' }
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

// Language picker: our own listbox instead of the native select popup.
const langBtn = $('lang-btn'), langMenu = $('lang-menu');
langMenu.innerHTML = DATA.langs.map(l =>
  '<li role="option" tabindex="-1" aria-selected="false" data-code="' + l.code + '">' + escapeHtml(l.native) + '</li>').join('');

function syncLang(){
  const cur = BY_CODE[lang];
  $('lang-name').textContent = cur.native;
  langBtn.setAttribute('aria-label', cur.site.langs);
  langMenu.setAttribute('aria-label', cur.site.langs);
  langMenu.querySelectorAll('li').forEach(li => li.setAttribute('aria-selected', li.dataset.code === lang ? 'true' : 'false'));
}
function langOpen(open){
  langMenu.hidden = !open;
  langBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  if (open) (langMenu.querySelector('[aria-selected="true"]') || langMenu.firstElementChild).focus();
}
function setLang(code){
  if (BY_CODE[code] && code !== lang){
    lang = code;
    saveLang();
    render();
    swapFade(document.querySelector('.hero'));
    swapFade($('list'));
  }
  langOpen(false);
  langBtn.focus();
}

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

// "a, b, c and d." becomes highlighter tags with plain separators; text without commas is left alone.
function highlightList(s){
  const parts = s.split(/([,，、]\s*)/);
  if (parts.length < 3) return inlineMarkdown(s);
  const [, last, stop] = parts.pop().match(/^(.*?)([.。]?)$/);
  const tail = last.split(/(\s+(?:and|và|y|e)\s+|\s*与\s*)/);
  // Splitting on a captured separator puts items at even positions and separators at odd ones.
  return parts.concat(tail).map((p, i) => i % 2 ? escapeHtml(p) : '<mark>' + inlineMarkdown(p) + '</mark>').join('') + stop;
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

// "★ 16.9k · MIT" for GitHub repositories we watch; nothing otherwise.
function fmtStars(n){
  return n >= 1000 ? (Math.floor(n / 100) / 10) + 'k' : String(n);
}
function meta(e){
  return e.stars ? ' · \u2605 ' + fmtStars(e.stars) + ' · ' + e.license : '';
}

function renderText(){
  const chrome = BY_CODE[lang].chrome, site = BY_CODE[lang].site, ui = labels();
  const browse = site.browse.replace('{n}', TOTAL);
  const text = {
    'skip': browse, 't-browse': browse,
    's-projects': site.projects, 's-cats': site.cats, 's-official': site.official, 's-langs': site.langs,
    't-what': chrome.what_title, 'n-what': chrome.what_title,
    't-start': chrome.start_title, 'n-start': chrome.start_title,
    'empty': site.empty, 'footnote': site.footnote,
    't-quick': ui.quick, 'l-star': ui.star, 'l-star-unit': site.projects, 'l-suggest-top': ui.suggest,
    'l-repo': ui.repo, 'l-contrib': chrome.contrib_title, 'l-suggest': ui.suggest, 'l-tracker': ui.tracker
  };
  for (const id in text) $(id).textContent = text[id];
  document.querySelectorAll('.copy').forEach(b => { b.textContent = ui.copy; });

  document.documentElement.lang = lang;
  document.title = site.title.replace('{n}', TOTAL);
  syncLang();
  $('chips').setAttribute('aria-label', site.cats);
  $('nav-top').setAttribute('aria-label', chrome.contents_title);
  $('q').placeholder = site.search;

  // The tagline is "**statement** — scope": the bold part is the lede, the rest the tagged descriptor.
  const parts = chrome.tagline.match(/^\*\*(.+?)\*\*(.*)$/) || ['', chrome.tagline, ''];
  const scope = parts[2].replace(/^[\s—–:：-]+/, '');
  $('statement').innerHTML = inlineMarkdown(parts[1]);
  $('scope').innerHTML = highlightList(scope);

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
    '<span class="t">' + escapeHtml(c.label) + '</span> <span class="fill"></span><span class="n">' + c.count + '</span></button>'
  ).join('');
}

function renderList(){
  const describe = e => e.d[lang] || e.d.en || '';
  const bySection = DATA.sections.map(s => ({ s: s, entries: DATA.entries.filter(e => e.section === s.key) }));

  $('groups').innerHTML = bySection.map(({ s, entries }) =>
    '<section class="group" aria-labelledby="sec-' + s.key + '">' +
    '<h3 class="label"><span id="sec-' + s.key + '">' + escapeHtml(sectionName(s)) + '</span> <span class="n"></span></h3>' +
    '<ul role="list">' + entries.map(e =>
      '<li><a class="item" href="' + escapeHtml(e.url) + '" target="_blank" rel="noopener">' +
      '<span><span class="name">' + escapeHtml(e.name) + '</span> <span class="host">' + escapeHtml(host(e.url) + meta(e)) + '</span></span> ' +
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
  const edge = $('bar').offsetHeight;
  const height = window.visualViewport ? window.visualViewport.height : window.innerHeight;
  if (top < edge - 1 || top > height - 200) window.scrollBy(0, top - edge);
}

function render(){
  renderText();
  renderChips();
  renderList();
  applyFilter();
}

// A short fade so a language switch or a filter change does not blink.
const calm = matchMedia('(prefers-reduced-motion: reduce)');
function swapFade(el, from){
  if (calm.matches || !el || !el.animate) return;
  el.animate([{opacity:from || .55},{opacity:1}], {duration:220, easing:'cubic-bezier(.22,.61,.36,1)'});
}

async function copyText(text, button){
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
  button.focus();
  return ok;
}

langBtn.addEventListener('click', () => langOpen(langMenu.hidden));
langBtn.addEventListener('keydown', ev => {
  if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp'){ ev.preventDefault(); langOpen(true); }
});
langMenu.addEventListener('click', ev => {
  const li = ev.target.closest('li');
  if (li) setLang(li.dataset.code);
});
langMenu.addEventListener('keydown', ev => {
  const items = [...langMenu.children];
  const i = items.indexOf(document.activeElement);
  if (ev.key === 'ArrowDown'){ ev.preventDefault(); items[(i + 1) % items.length].focus(); }
  else if (ev.key === 'ArrowUp'){ ev.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
  else if (ev.key === 'Home'){ ev.preventDefault(); items[0].focus(); }
  else if (ev.key === 'End'){ ev.preventDefault(); items[items.length - 1].focus(); }
  else if (ev.key === 'Enter' || ev.key === ' '){ ev.preventDefault(); if (document.activeElement.dataset.code) setLang(document.activeElement.dataset.code); }
  else if (ev.key === 'Escape'){ ev.preventDefault(); langOpen(false); langBtn.focus(); }
  else if (ev.key === 'Tab'){ langOpen(false); }
});
document.addEventListener('click', ev => {
  if (!langMenu.hidden && !ev.target.closest('.lang')) langOpen(false);
});
$('q').addEventListener('input', () => { applyFilter(); if ($('q').value.trim()) revealResults(); });
$('chips').addEventListener('click', ev => {
  const chip = ev.target.closest('.chip');
  if (!chip) return;
  section = chip.dataset.key;
  applyFilter();
  swapFade($('list'), .7);
  revealResults();
});

document.querySelectorAll('.copy').forEach(button => {
  let timer = 0;
  button.addEventListener('click', async () => {
    const ok = await copyText($(button.dataset.copy).textContent, button);
    button.textContent = ok ? labels().copied : labels().failed;
    clearTimeout(timer);
    timer = setTimeout(() => { button.textContent = labels().copy; }, 1600);
  });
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


def github_repo(url):
    """https://github.com/owner/repo... -> owner/repo (only for github links)."""
    prefix = "https://github.com/"
    if not url.startswith(prefix):
        return ""
    parts = url[len(prefix):].split("/")
    return "/".join(parts[:2]) if len(parts) >= 2 else ""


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
    repos = {}
    repos_path = os.path.join(ROOT, "data", "repos.json")
    if os.path.exists(repos_path):
        for row in json.load(open(repos_path, encoding="utf-8")).get("repos", []):
            repos[row["full"]] = row

    entries = []
    for e in data["entries"]:
        d = {"en": e["en"], "vi": e["vi"]}
        for l in langs:
            if l["code"] in ("en", "vi"):
                continue
            d[l["code"]] = l["desc"].get(e["url"]) or e["en"]
        repo = repos.get(github_repo(e["url"]))
        entries.append({"name": e["name"], "url": e["url"], "section": e["section"], "d": d,
                        "stars": repo["stars"] if repo else 0, "license": repo["license"] if repo else ""})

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
    html = (HTML
            .replace("__COUNT__", str(len(entries)))
            .replace("__SECTIONS__", str(len(sections)))
            .replace("__OFFICIAL__", str(official))
            .replace("__LANGS__", str(len(langs)))
            .replace("__BROWSE__", f"Browse {len(entries)} projects")
            .replace("__INSTALL__", INSTALL)
            .replace("__INSTALL_LINE__", INSTALL_LINE)
            .replace("__DATA__", json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print(f"wrote {OUT} ({len(html):,} bytes, {len(langs)} languages, {len(entries)} entries)")


if __name__ == "__main__":
    main()
