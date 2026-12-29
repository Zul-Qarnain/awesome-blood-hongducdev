#!/usr/bin/env python3
"""Daily refresh on the author's machine, driven by the Hermes cron.

    python scripts/daily_local.py [--no-push]

The Blood CLI (`.bin/awesome.exe`) fetches stars and licences and rewrites the six README files;
the python scripts that still own the site then catch up. Everything is committed and pushed when
it changed. Prints one line per step so a cron run leaves a short trace.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(cmd, env=None):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env=env)


def main() -> int:
    no_push = "--no-push" in sys.argv
    exe = os.path.join(ROOT, ".bin", "awesome.exe")
    if not os.path.exists(exe):
        print("missing .bin/awesome.exe — build tools/blood first: blood build -o .bin/awesome.exe")
        return 1

    run(["git", "pull", "--ff-only", "--quiet"])

    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    token = run(["gh", "auth", "token"]).stdout.strip()
    if token:
        env["GITHUB_TOKEN"] = token

    steps = [
        ([sys.executable, "tools/export_entries.py"], "entries"),  # the CLI reads data/entries.json
        ([exe, "stars"], "stars"),
        ([exe, "readme"], "readme"),
        ([sys.executable, "scripts/update_pulse.py"], "pulse"),
        ([sys.executable, "scripts/build_site.py"], "site"),
    ]

    report = []
    failed = False
    for cmd, name in steps:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env=env)
        line = (r.stdout or r.stderr).strip().splitlines()
        tail = line[-1][:200] if line else ""
        if r.returncode != 0:
            failed = True
            report.append(f"- {name}: FAILED {tail}")
        else:
            report.append(f"- {name}: {tail}")

    changed = run(["git", "diff", "--quiet"]).returncode != 0 or run(["git", "diff", "--cached", "--quiet"]).returncode != 0
    if changed:
        run(["git", "add", "-A"])
        run(["git", "commit", "-m", "🔧 chore(stats): refresh stars, licences and the readme tables"], )
        sha = run(["git", "rev-parse", "--short", "HEAD"]).stdout.strip()
        if no_push:
            report.append(f"- committed {sha}, push skipped")
        else:
            p = run(["git", "push", "--quiet"], env=env)
            report.append(f"- committed {sha} · push rc={p.returncode}")
    else:
        report.append("- nothing changed")

    print("\n".join(report))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
