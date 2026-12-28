#!/usr/bin/env python3
"""Write data/entries.json (name, url, section, en + vi description) from entries_data.py.

    python3 tools/export_entries.py
"""
import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def main():
    spec = importlib.util.spec_from_file_location("entries_data", os.path.join(HERE, "entries_data.py"))
    data = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(data)

    entries, sections = [], []
    for key, en, vi, items in data.SECTIONS:
        sections.append({"key": key, "en": en, "vi": vi, "count": len(items)})
        for name, url, d_en, d_vi in items:
            entries.append({"name": name, "url": url, "en": d_en, "vi": d_vi, "section": key})

    out = {
        "project": "awesome-blood",
        "repo": "https://github.com/hongducdev/awesome-blood",
        "sections": sections,
        "entries": entries,
    }
    path = os.path.join(ROOT, "data", "entries.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"wrote {path} ({len(entries)} entries, {len(sections)} sections)")


if __name__ == "__main__":
    main()
