#!/usr/bin/env python3
"""Refresh the auto blocks in README.md / README.vi.md from blood-watch data.

Rewrites, in both READMEs:
  * the project-count badge (projects-<N>-)
  * the <!-- fresh:start --> ... <!-- fresh:end --> table (new repos, last 14 days)
  * the <!-- pulse:start --> ... <!-- pulse:end --> table (ecosystem totals)

Stats source: https://github.com/anomalyco/blood-watch (data/latest.json),
the tracker maintained by Anomaly and written in Blood. Run from the repo root:

    python3 scripts/update_pulse.py
"""
import datetime as dt
import json
import re
import sys
import urllib.request

SRC = "https://raw.githubusercontent.com/anomalyco/blood-watch/main/data/latest.json"
TARGETS = (("README.md", "en"), ("README.vi.md", "vi"))
FRESH_DAYS = 14
FRESH_MIN_STARS = 5
FRESH_LIMIT = 8

LABELS = {
    "en": {
        "repos": "Public repositories tracked",
        "owners": "Owners",
        "files": "Blood files",
        "lines": "Lines of Blood",
        "dup": "Duplicate lines ignored by the tracker",
        "date": "Snapshot date",
        "cols": ("Metric", "Value"),
        "fresh_cols": ("New repository", "What it is", "Stars"),
        "fresh_empty": "No new repositories tracked in the last 14 days yet.",
    },
    "vi": {
        "repos": "Repo công khai được theo dõi",
        "owners": "Chủ repo",
        "files": "File Blood",
        "lines": "Dòng Blood",
        "dup": "Dòng trùng bị tracker bỏ qua",
        "date": "Ngày chụp số liệu",
        "cols": ("Chỉ số", "Giá trị"),
        "fresh_cols": ("Repo mới", "Là gì", "Sao"),
        "fresh_empty": "Chưa có repo mới nào được theo dõi trong 14 ngày qua.",
    },
}


def fetch():
    with urllib.request.urlopen(SRC, timeout=60) as r:
        return json.load(r)


def pulse_block(data, lang):
    t = data["totals"]
    lab = LABELS[lang]
    rows = [
        (lab["repos"], f"{t['repos']:,}"),
        (lab["owners"], f"{t['owners']:,}"),
        (lab["files"], f"{t['files']:,}"),
        (lab["lines"], f"{t['lines']:,}"),
        (lab["dup"], f"{t.get('duplicateLines', 0):,}"),
        (lab["date"], data["date"]),
    ]
    out = ["<!-- pulse:start -->", f"| {lab['cols'][0]} | {lab['cols'][1]} |", "| --- | --- |"]
    out += [f"| {k} | {v} |" for k, v in rows]
    out.append("<!-- pulse:end -->")
    return "\n".join(out)


def parse_dt(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def fresh_block(data, lang, existing_text):
    lab = LABELS[lang]
    now = dt.datetime.now(dt.timezone.utc)
    cutoff = now - dt.timedelta(days=FRESH_DAYS)
    cands = []
    for r in data["repos"]:
        if r.get("group") == "core" or r.get("archived"):
            continue
        desc = (r.get("description") or "").strip()
        if not desc or r.get("stars", 0) < FRESH_MIN_STARS:
            continue
        # must actually be a Blood project: say so, or be mostly Blood code
        if "blood" not in desc.lower() and r.get("bloodShare", 0) < 0.5:
            continue
        try:
            created = parse_dt(r["createdAt"])
        except Exception:
            continue
        if created < cutoff:
            continue
        if f"github.com/{r['name']}" in existing_text:
            continue
        cands.append(r)
    cands.sort(key=lambda r: (-r["stars"], r["name"]))
    picked = cands[:FRESH_LIMIT]

    out = ["<!-- fresh:start -->"]
    if not picked:
        out.append(lab["fresh_empty"])
    else:
        out.append(f"| {lab['fresh_cols'][0]} | {lab['fresh_cols'][1]} | {lab['fresh_cols'][2]} |")
        out.append("| --- | --- | --- |")
        for r in picked:
            desc = r["description"].strip().replace("|", "/")
            if len(desc) > 130:
                desc = desc[:127].rstrip() + "..."
            out.append(
                f"| [{r['name']}](https://github.com/{r['name']}) | {desc} | "
                f"![stars](https://img.shields.io/github/stars/{r['name']}?style=flat-square&color=dc1f3a) |"
            )
    out.append("<!-- fresh:end -->")
    return "\n".join(out)


def count_entries(text):
    return len(re.findall(r"^- \[[^\]]+\]\(https?://", text, re.M))


def main():
    data = fetch()
    for name, lang in TARGETS:
        with open(name, encoding="utf-8") as f:
            text = f.read()
        original = text
        text = re.sub(r"<!-- pulse:start -->.*?<!-- pulse:end -->", pulse_block(data, lang), text, flags=re.S)
        text = re.sub(r"<!-- fresh:start -->.*?<!-- fresh:end -->", fresh_block(data, lang, text), text, flags=re.S)
        n = count_entries(text)
        text = re.sub(r"badge/projects-\d+-", f"badge/projects-{n}-", text)
        if text != original:
            with open(name, "w", encoding="utf-8") as f:
                f.write(text)
        print(f"{name}: {'updated' if text != original else 'unchanged'} (entries={n})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
