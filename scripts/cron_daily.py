#!/usr/bin/env python3
"""One run for the Hermes cron on the VPS: refresh stats, review PRs, find new projects.

Replaces the old GitHub Actions workflows (self-hosted, no Actions minutes):

  * scripts/update_pulse.py   -> refresh README stats + fresh list, commit and push if changed
  * scripts/blood_bot.py      -> review open PRs, find new Blood projects (Telegram report if configured)
  * weekly (Monday)           -> check every link in every README

Environment: GITHUB_TOKEN (or GH_TOKEN); optional TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID.

    python3 scripts/cron_daily.py [--all-links]
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable or "python3"


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)


def git(*args: str) -> subprocess.CompletedProcess:
    return run(["git", *args])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all-links", action="store_true", help="run the link check regardless of weekday")
    args = ap.parse_args()

    git("pull", "--ff-only", "--quiet")

    # 1) stats
    r = run([PY, "scripts/update_pulse.py"])
    print(r.stdout.strip() or r.stderr.strip())
    if git("diff", "--quiet").returncode != 0:
        git("add", *[f for f in os.listdir(ROOT) if f.startswith("README") and f.endswith(".md")])
        c = git("commit", "-m", "🔧 chore(stats): refresh the ecosystem pulse and fresh list")
        print(c.stdout.strip()[:200] or c.stderr.strip()[:200])
        p = git("push", "--quiet")
        print("push:", p.returncode, p.stderr.strip()[:200])

    # 2) bot jobs
    now = dt.datetime.now()
    weekly_links = now.weekday() == 0 and now.hour < 8   # one link sweep on monday morning
    job = "check-links" if (args.all_links or weekly_links) else "review-pr"
    r = run([PY, "scripts/blood_bot.py", job])
    print(r.stdout.strip() or r.stderr.strip())
    r = run([PY, "scripts/blood_bot.py", "find-new"])
    print(r.stdout.strip() or r.stderr.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
