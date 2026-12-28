# -*- coding: utf-8 -*-
"""Sinh README.md cho 6 ngôn ngữ từ entries_data.py + i18n/*.json và ghi data/i18n/<code>.json.

    python3 tools/gen_readme.py
"""
import importlib.util
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
I18N = os.path.join(HERE, "i18n")

spec = importlib.util.spec_from_file_location("data", os.path.join(HERE, "entries_data.py"))
data = importlib.util.module_from_spec(spec); spec.loader.exec_module(data)

LANGS = [
    ("en", "README.md", "English"),
    ("vi", "README.vi.md", "Tiếng Việt"),
    ("zh-CN", "README.zh-CN.md", "简体中文"),
    ("ja", "README.ja.md", "日本語"),
    ("es", "README.es.md", "Español"),
    ("pt-BR", "README.pt-BR.md", "Português (Brasil)"),
]

SECTION_KEYS = [k for k, *_ in data.SECTIONS]
N_ENTRIES = sum(len(items) for *_x, items in data.SECTIONS)

FEATURED = [
    ("anomalyco/blood", {
        "en": "the compiler, std and first-party packages",
        "vi": "compiler, std và các package first-party",
        "zh-CN": "编译器、标准库与第一方包",
        "ja": "コンパイラ、標準ライブラリ、ファーストパーティのパッケージ",
        "es": "el compilador, la std y los paquetes propios",
        "pt-BR": "o compilador, a std e os pacotes próprios",
    }),
    ("context-dot-dev/blood-browser", {
        "en": "a headless browser written from scratch in Blood",
        "vi": "trình duyệt headless viết từ đầu bằng Blood",
        "zh-CN": "用 Blood 从零写的 headless 浏览器",
        "ja": "Blood でゼロから書いたヘッドレスブラウザ",
        "es": "un navegador headless escrito desde cero en Blood",
        "pt-BR": "um navegador headless escrito do zero em Blood",
    }),
    ("anomalyco/bloodshot", {
        "en": "a code-first film studio",
        "vi": "studio làm phim theo kiểu code-first",
        "zh-CN": "code-first 的电影工作室",
        "ja": "コードファーストの映画スタジオ",
        "es": "un estudio de cine code-first",
        "pt-BR": "um estúdio de cinema code-first",
    }),
    ("erkamyaman/blood-native", {
        "en": "native iOS/Android apps with Expo",
        "vi": "app iOS/Android native với Expo",
        "zh-CN": "用 Expo 写原生 iOS/Android 应用",
        "ja": "Expo で作るネイティブ iOS/Android アプリ",
        "es": "apps nativas de iOS/Android con Expo",
        "pt-BR": "apps nativos de iOS/Android com Expo",
    }),
    ("cyriltovena/leech", {
        "en": "a native macOS disk explorer built on Metal",
        "vi": "trình duyệt ổ đĩa macOS native trên Metal",
        "zh-CN": "基于 Metal 的原生 macOS 磁盘浏览器",
        "ja": "Metal で作ったネイティブ macOS ディスクエクスプローラ",
        "es": "un explorador de disco nativo de macOS sobre Metal",
        "pt-BR": "um explorador de disco nativo de macOS sobre Metal",
    }),
    ("orhun/batatui", {
        "en": "Ratatui rewritten for Blood",
        "vi": "Ratatui viết lại cho Blood",
        "zh-CN": "为 Blood 重写的 Ratatui",
        "ja": "Blood 向けに書き直された Ratatui",
        "es": "Ratatui reescrito para Blood",
        "pt-BR": "Ratatui reescrito para Blood",
    }),
    ("0xkernveil/BloodDB", {
        "en": "versioned, branchable data store for agents",
        "vi": "data store có version, có branch cho agent",
        "zh-CN": "面向 agent 的版本化、可分支数据存储",
        "ja": "エージェント向けのバージョン管理・ブランチ対応データストア",
        "es": "almacén de datos versionado y con ramas para agentes",
        "pt-BR": "armazenamento versionado e com branches para agentes",
    }),
    ("vixhal-baraiya/microgpt-blood", {
        "en": "train and run a GPT with no dependencies",
        "vi": "train và chạy GPT không cần dependency",
        "zh-CN": "零依赖训练并运行 GPT",
        "ja": "依存なしで GPT を学習・実行",
        "es": "entrenar y ejecutar un GPT sin dependencias",
        "pt-BR": "treinar e rodar um GPT sem dependências",
    }),
]

FRONT = {
    "en": ["How this list is different", "What is Blood", "Start here", "Notable right now"],
    "vi": ["List này khác gì", "Blood là gì", "Bắt đầu từ đây", "Đáng chú ý lúc này"],
    "zh-CN": ["这份清单有什么不同", "Blood 是什么", "从这里开始", "现在值得关注"],
    "ja": ["このリストの違い", "Blood とは", "はじめに", "いま注目のプロジェクト"],
    "es": ["En qué se diferencia esta lista", "Qué es Blood", "Empieza aquí", "Destacados ahora"],
    "pt-BR": ["O que esta lista tem de diferente", "O que é Blood", "Comece por aqui", "Destaques agora"],
}
BACK = {
    "en": ["Fresh this week", "Ecosystem pulse", "Contributing", "Footnotes"],
    "vi": ["Mới trong tuần", "Nhịp hệ sinh thái", "Đóng góp", "Chú thích"],
    "zh-CN": ["本周新增", "生态脉搏", "参与贡献", "备注"],
    "ja": ["今週の新着", "エコシステムの鼓動", "コントリビュート", "注記"],
    "es": ["Novedades de la semana", "Pulso del ecosistema", "Contribuir", "Notas"],
    "pt-BR": ["Novidades da semana", "Pulso do ecossistema", "Contribuindo", "Notas"],
}


def slug(text):
    t = text.lower()
    t = "".join(ch for ch in t if ch.isalnum() or ch in " -_")
    return t.replace(" ", "-")


INSTALL = """```sh
curl -fsSLO https://github.com/anomalyco/blood/raw/HEAD/tools/install/install.sh &&
  sh install.sh
export PATH="$HOME/.blood/bin:$PATH"

blood new hello && cd hello
blood test
blood run
```"""

FRESH_PH = """<!-- fresh:start -->
<!-- Rewritten by scripts/update_pulse.py from blood-watch data. Do not edit by hand. -->
<!-- fresh:end -->"""
PULSE_PH = """<!-- pulse:start -->
<!-- Rewritten by scripts/update_pulse.py from blood-watch data. Do not edit by hand. -->
<!-- pulse:end -->"""

CHROME = {}

CHROME["en"] = {
    "native": "English",
    "switcher_note": "Read this in:",
    "tagline": "**A hand-picked list of everything worth knowing in the [Blood](https://blood-lang.org) ecosystem** — official tools, learning material, editors, libraries, apps, games and AI agents.",
    "warning": "**Blood is early pre-alpha.** The language changes between releases with no backward-compatibility promise, the cryptography is unaudited, and the ownership checker has [known gaps](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md). Treat every project below as experimental.",
    "different_title": "How this list is different",
    "different_items": [
        "**Hand-picked, not scraped** — every entry was read before it was added; no auto-collected bulk dumps.",
        "**Verified** — each entry has real Blood code, a working link and a license; CI re-checks every link on each push.",
        "**Bilingual** — English and Vietnamese stay in sync, entry for entry.",
        "**Alive** — the ecosystem table and the fresh-this-week list are regenerated by a script from blood-watch data.",
    ],
    "what_title": "What is Blood",
    "what_para": "Blood is a general-purpose programming language from [Anomaly](https://anoma.ly) that compiles to native code and WebAssembly. It is memory-safe with compile-time ownership checks and **no garbage collector**, has **typed effects** so tests can swap out services, does **incremental checking** and testing, ships **compile-time `@derive`** code generation, and bundles its own libraries for native UI, SQL, HTTP, JSON and more. It went public in December 2026 and passed 14,000 stars in its first two weeks.",
    "what_bullets": [
        "General-purpose, from <a href=\"https://anoma.ly\" target=\"_blank\" rel=\"noopener\">Anomaly</a>; compiles to native code and WebAssembly.",
        "<b>Memory-safe</b> with compile-time ownership checks and <b>no garbage collector</b>.",
        "<b>Typed effects</b>, so tests can swap out services; incremental <code>blood check</code> and <code>blood test</code>.",
        "Compile-time <code>@derive</code> for JSON, CLI and HTTP; ships libraries for native UI, SQL, HTTP and more.",
    ],
    "start_title": "Start here",
    "start_after": "Then read the [guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md), run `blood guide` and `blood guide std`, and set up your [editor](https://github.com/anomalyco/blood/blob/dev/editors/README.md). Working with a coding agent? Give it [skills/blood/SKILL.md](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) or [blood-lang.org/llms.txt](https://blood-lang.org/llms.txt) first.",
    "notable_title": "Notable right now",
    "notable_note": "Star counts are live badges, so they age well.",
    "contents_title": "Contents",
    "back_to_contents": "**[⬆ Back to contents](#contents)**",
    "fresh_title": "Fresh this week",
    "fresh_note": "New public Blood repositories from the last 14 days, ranked by stars, excluding anything already listed above.",
    "pulse_title": "Ecosystem pulse",
    "pulse_note": "Numbers from [blood-watch](https://github.com/anomalyco/blood-watch), the tracker Anomaly runs in Blood itself. Live dashboard: [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev).",
    "pulse_labels": {"repos": "Public repositories tracked", "owners": "Owners", "files": "Blood files", "lines": "Lines of Blood",
                      "dup": "Duplicate lines ignored by the tracker", "date": "Snapshot date", "cols": ["Metric", "Value"],
                      "fresh_cols": ["New repository", "What it is", "Stars"], "fresh_empty": "No new repositories tracked in the last 14 days yet."},
    "contrib_title": "Contributing",
    "contrib_text": "Pull requests are welcome — read CONTRIBUTING.md first. Keep the bar high: real Blood code, a working link, one line, no marketing. Missing something? Open an issue or edit both README files.",
    "footnotes_title": "Footnotes",
    "footnotes_items": [
        "Every entry links to a public repository (or an official page) and was checked when it was added; CI re-checks links.",
        "Descriptions are written by hand. Star badges, the fresh list and the ecosystem table are refreshed automatically.",
        "Blood is [MIT licensed](https://github.com/anomalyco/blood/blob/dev/LICENSE). This list is [CC0-1.0](LICENSE).",
        "Written for humans and agents alike: hand this file to a coding agent and it can set up a Blood project.",
    ],
    "sections": {
        "Official": "Official (Anomaly)", "learning": "Learning", "editors": "Editors and IDEs", "tools": "Developer tools",
        "libraries": "Libraries", "db": "Databases and storage", "net": "Networking and infrastructure", "desktop": "Desktop apps",
        "mobile": "Mobile apps", "web": "Web apps and browsers", "games": "Games, graphics and media", "ai": "AI and agents",
        "bench": "Benchmarks and performance", "packaging": "Packaging and distributions", "community": "Community and trackers", "other": "Other awesome lists",
    },
    "site": {"browse": "Browse {n} projects", "projects": "projects", "cats": "categories", "official": "official repos", "langs": "languages",
             "search": "Search projects, languages, tools…", "all": "All", "empty": "No projects match that search.",
             "footnote": "Built by hand. Stats and the new-this-week list are refreshed from blood-watch data. Content CC0-1.0, Blood is MIT.",
             "title": "Awesome Blood — {n} hand-picked Blood projects"},
}

CHROME["vi"] = {
    "native": "Tiếng Việt",
    "switcher_note": "Đọc bằng:",
    "tagline": "**Danh sách chọn lọc mọi thứ đáng biết trong hệ sinh thái [Blood](https://blood-lang.org)** — công cụ chính thức, tài liệu học, editor, thư viện, app, game và AI agent.",
    "warning": "**Blood còn ở giai đoạn tiền-alpha rất sớm.** Ngôn ngữ thay đổi phá vỡ tương thích giữa các bản, phần mật mã chưa được kiểm toán, và ownership checker còn [lỗ hổng đã biết](https://github.com/anomalyco/blood/blob/dev/.github/SECURITY.md). Hãy coi mọi project dưới đây là thử nghiệm.",
    "different_title": "List này khác gì",
    "different_items": [
        "**Chọn tay, không crawl** — mỗi mục đều được đọc trước khi thêm; không có bãi rác gom tự động.",
        "**Có kiểm chứng** — mỗi mục có code Blood thật, link còn sống và có giấy phép; CI kiểm lại toàn bộ link mỗi lần push.",
        "**Song ngữ** — tiếng Anh và tiếng Việt khớp nhau từng mục.",
        "**Cập nhật liên tục** — bảng hệ sinh thái và danh sách \"mới trong tuần\" được sinh lại bằng script từ dữ liệu blood-watch.",
    ],
    "what_title": "Blood là gì",
    "what_para": "Blood là ngôn ngữ lập trình đa dụng của [Anomaly](https://anoma.ly), biên dịch ra mã máy native và WebAssembly. An toàn bộ nhớ nhờ kiểm tra ownership lúc compile, **không có garbage collector**; có **typed effects** để test thay được service; **check và test tăng dần**; **`@derive`** sinh code lúc compile; và mang sẵn thư viện cho UI native, SQL, HTTP, JSON... Công khai từ tháng 12/2026 và vượt 14.000 sao trong hai tuần đầu.",
    "what_bullets": [
        "Ngôn ngữ đa dụng của <a href=\"https://anoma.ly\" target=\"_blank\" rel=\"noopener\">Anomaly</a>, biên dịch ra mã máy native và WebAssembly.",
        "<b>An toàn bộ nhớ</b> nhờ kiểm tra ownership lúc compile, <b>không có garbage collector</b>.",
        "<b>Typed effects</b> để test thay được service; <code>blood check</code> và <code>blood test</code> chạy tăng dần.",
        "<code>@derive</code> lúc compile cho JSON, CLI, HTTP; kèm thư viện UI native, SQL, HTTP và hơn nữa.",
    ],
    "start_title": "Bắt đầu từ đây",
    "start_after": "Sau đó đọc [guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md), chạy `blood guide` và `blood guide std`, rồi cài [editor](https://github.com/anomalyco/blood/blob/dev/editors/README.md). Làm việc với coding agent? Đưa nó [skills/blood/SKILL.md](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) hoặc [blood-lang.org/llms.txt](https://blood-lang.org/llms.txt) trước.",
    "notable_title": "Đáng chú ý lúc này",
    "notable_note": "Số sao là badge động nên không bị cũ.",
    "contents_title": "Mục lục",
    "back_to_contents": "**[⬆ Về mục lục](#mục-lục)**",
    "fresh_title": "Mới trong tuần",
    "fresh_note": "Các repo Blood công khai mới trong 14 ngày qua, xếp theo số sao, bỏ những mục đã có ở trên.",
    "pulse_title": "Nhịp hệ sinh thái",
    "pulse_note": "Số liệu từ [blood-watch](https://github.com/anomalyco/blood-watch), tracker mà chính Anomaly viết bằng Blood. Dashboard trực tiếp: [blood-watch.kit-langton.workers.dev](https://blood-watch.kit-langton.workers.dev).",
    "pulse_labels": {"repos": "Repo công khai được theo dõi", "owners": "Chủ repo", "files": "File Blood", "lines": "Dòng Blood",
                      "dup": "Dòng trùng bị tracker bỏ qua", "date": "Ngày chụp số liệu", "cols": ["Chỉ số", "Giá trị"],
                      "fresh_cols": ["Repo mới", "Là gì", "Sao"], "fresh_empty": "Chưa có repo mới nào được theo dõi trong 14 ngày qua."},
    "contrib_title": "Đóng góp",
    "contrib_text": "Hoan nghênh pull request — đọc CONTRIBUTING.md trước. Giữ chuẩn cao: code Blood thật, link còn sống, một dòng, không quảng cáo. Thiếu gì thì mở issue hoặc sửa cả hai file README.",
    "footnotes_title": "Chú thích",
    "footnotes_items": [
        "Mỗi mục là một repository công khai (hoặc trang chính thức), đã được kiểm khi thêm vào; CI kiểm lại link.",
        "Mô tả do người viết tay. Badge sao, danh sách mới và bảng hệ sinh thái được cập nhật tự động.",
        "Blood theo giấy phép [MIT](https://github.com/anomalyco/blood/blob/dev/LICENSE). List này theo [CC0-1.0](LICENSE).",
        "Viết cho cả người và agent: đưa file này cho coding agent là nó dựng được project Blood.",
    ],
    "sections": {
        "Official": "Chính thức (Anomaly)", "learning": "Học Blood", "editors": "Editor và IDE", "tools": "Công cụ cho dev",
        "libraries": "Thư viện", "db": "Cơ sở dữ liệu và lưu trữ", "net": "Mạng và hạ tầng", "desktop": "App desktop",
        "mobile": "App mobile", "web": "App web và trình duyệt", "games": "Game, đồ hoạ và media", "ai": "AI và agent",
        "bench": "Benchmark và hiệu năng", "packaging": "Đóng gói và phân phối", "community": "Cộng đồng và tracker", "other": "Các list awesome khác",
    },
    "site": {"browse": "Xem {n} project", "projects": "project", "cats": "nhóm", "official": "repo chính thức", "langs": "ngôn ngữ",
             "search": "Tìm project, ngôn ngữ, công cụ…", "all": "Tất cả", "empty": "Không có project nào khớp.",
             "footnote": "Làm bằng tay. Số liệu và danh sách mới trong tuần lấy từ dữ liệu blood-watch. Nội dung CC0-1.0, Blood theo MIT.",
             "title": "Awesome Blood — {n} project Blood chọn lọc"},
}

# nạp chrome của các ngôn ngữ khác từ i18n/<code>.json
DESCS = {}
for code, _f, _n in LANGS:
    if code in CHROME:
        continue
    with open(os.path.join(I18N, f"{code}.json"), encoding="utf-8") as f:
        blob = json.load(f)
    CHROME[code] = blob["chrome"]
    DESCS[code] = blob["desc"]


def switcher(code):
    parts = []
    for c, fname, native in LANGS:
        label = f"**{native}**" if c == code else f"[{native}]({fname})"
        parts.append(label)
    return CHROME[code]["switcher_note"] + " " + " · ".join(parts)


def hero(code):
    ch = CHROME[code]
    toc_anchor = slug(ch["contents_title"])
    return f"""<div align="center">

<img src="assets/banner.svg" alt="Awesome Blood — a hand-picked list for the Blood programming language" width="100%">

# Awesome Blood [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![Projects](https://img.shields.io/badge/projects-{N_ENTRIES}-dc1f3a?style=flat-square)](#{toc_anchor})
[![Blood version](https://img.shields.io/badge/Blood-0.0.x-dc1f3a?style=flat-square)](https://github.com/anomalyco/blood/releases)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey?style=flat-square)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/hongducdev/awesome-blood?style=flat-square)](https://github.com/hongducdev/awesome-blood/commits/main)
[![Stars](https://img.shields.io/github/stars/hongducdev/awesome-blood?style=flat-square&color=dc1f3a)](https://github.com/hongducdev/awesome-blood)

{ch["tagline"]}

{switcher(code)}

</div>

> [!WARNING]
> {ch["warning"]}
"""


def toc(code):
    ch = CHROME[code]
    lines = [f"- [{h}](#{slug(h)})" for h in FRONT[code]]
    for key in SECTION_KEYS:
        label = ch["sections"][key]
        lines.append(f"- [{label}](#{slug(label)}) ({len(dict((k, v) for k, _, _, v in data.SECTIONS)[key])})")
    lines += [f"- [{h}](#{slug(h)})" for h in BACK[code]]
    return f"## {ch['contents_title']}\n\n" + "\n".join(lines) + "\n"


def intro(code):
    ch = CHROME[code]
    out = [f"## {ch['different_title']}", ""] + [f"- {i}" for i in ch["different_items"]] + [""]
    out += [f"## {ch['what_title']}", "", ch["what_para"], ""]
    out += [f"## {ch['start_title']}", "", INSTALL, "", ch["start_after"], ""]
    out += [f"## {ch['notable_title']}", "", ch["notable_note"], "",
            "| Project | | Stars |", "| --- | --- | --- |"]
    for repo, blurbs in FEATURED:
        out.append(f"| [{repo}](https://github.com/{repo}) | {blurbs[code]} | ![stars](https://img.shields.io/github/stars/{repo}?style=flat-square&color=dc1f3a) |")
    out.append("")
    return "\n".join(out)


def desc_for(code, name, url, d_en, d_vi):
    if code == "en":
        return d_en
    if code == "vi":
        return d_vi
    return DESCS[code].get(url) or d_en


def sections(code):
    ch = CHROME[code]
    out = []
    for key, _en, _vi, items in data.SECTIONS:
        out.append(f"## {ch['sections'][key]}")
        out.append("")
        for name, url, d_en, d_vi in items:
            out.append(f"- [{name}]({url}) - {desc_for(code, name, url, d_en, d_vi)}")
        out.append("")
        out.append(ch["back_to_contents"])
        out.append("")
    return "\n".join(out)


def tail(code):
    ch = CHROME[code]
    out = [f"## {ch['fresh_title']}", "", ch["fresh_note"], "", FRESH_PH, ""]
    out += [f"## {ch['pulse_title']}", "", ch["pulse_note"], "", PULSE_PH, ""]
    out += [f"## {ch['contrib_title']}", "", ch["contrib_text"], ""]
    out += [f"## {ch['footnotes_title']}", ""] + [f"- {i}" for i in ch["footnotes_items"]] + [""]
    return "\n".join(out)


def main():
    os.makedirs(os.path.join(REPO, "data", "i18n"), exist_ok=True)
    for code, fname, _native in LANGS:
        text = hero(code) + "\n" + toc(code) + "\n" + intro(code) + "\n" + sections(code) + "\n" + tail(code)
        with open(os.path.join(REPO, fname), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"{fname}: {len(text):,} chars")

    # ghi data/i18n/<code>.json cho site + update_pulse
    en_desc = {url: d_en for _k, _e, _v, items in data.SECTIONS for _n, url, d_en, _d_vi in items}
    vi_desc = {url: d_vi for _k, _e, _v, items in data.SECTIONS for _n, url, _d_en, d_vi in items}
    for code in CHROME:
        desc = DESCS.get(code) or (en_desc if code == "en" else vi_desc)
        # bù các entry còn thiếu bằng bản tiếng Anh
        for url, d_en in en_desc.items():
            desc.setdefault(url, d_en)
        blob = {"native": CHROME[code]["native"], "chrome": CHROME[code], "desc": desc}
        out = os.path.join(REPO, "data", "i18n", f"{code}.json")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            json.dump(blob, f, ensure_ascii=False, indent=1)
        print("wrote", out)
    print("entries:", N_ENTRIES)


if __name__ == "__main__":
    main()
