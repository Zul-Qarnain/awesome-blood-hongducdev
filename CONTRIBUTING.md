# Contributing to Awesome Blood

Thanks for helping. This list is curated by hand: fewer, better entries beat long ones.

## Adding a project

1. Open a pull request that edits **both** `README.md` and `README.vi.md` (or open an issue and a maintainer will add it).
2. Put the entry in the right section, in alphabetical order within that section.
3. Use exactly this shape, one line, description ending with a period:

   ```md
   - [project-name](https://github.com/OWNER/REPO) - What it does, in one neutral sentence.
   ```

## What gets in

- The project **contains real Blood code** (`.blood` files, not just a mention of Blood).
- The link works, the repository is public, and it has a README.
- The description is factual and short: what it is, not why it is amazing.
- One entry per project; no duplicates, no re-listed forks without a difference worth noting.

## What does not get in

- Dead links, empty repositories, or repositories with no license file.
- Marketing copy, superlatives, emoji-only descriptions, referral links, or affiliate links.
- Closed-source products, unless they are official Blood tooling.
- Self-promotion of something that does not exist yet (a landing page without code).

## Languages

The list ships in six languages and every file must stay in sync — same entries, same order:

| File | Language |
| --- | --- |
| `README.md` | English |
| `README.vi.md` | Tiếng Việt |
| `README.zh-CN.md` | 简体中文 |
| `README.ja.md` | 日本語 |
| `README.es.md` | Español |
| `README.pt-BR.md` | Português (Brasil) |

- English descriptions: sentence case, capital first letter, period at the end, no trailing exclamation mark.
- Other languages: natural phrasing, keep technical terms and product names as they are.
- Site and stats data live in `data/entries.json` and `data/i18n/<code>.json`; regenerate with `python3 scripts/build_site.py` and `python3 scripts/update_pulse.py`.
- Translating a missing language? Copy `data/i18n/en.json` to `data/i18n/<code>.json`, translate its `desc` and `chrome` values, add a row to the table above, and run the two scripts.

## Fixing or removing

Open a PR or an issue when an entry:

- moved to a new owner or repository,
- became archived or unmaintained,
- no longer works with the current Blood release.

Section order is intentional: official work first, then learning, editors, tools, libraries, apps, and the wider community.

## Maintenance bot

`scripts/blood_bot.py` keeps the list fresh. It needs `GITHUB_TOKEN` (or `GH_TOKEN`):

```sh
python3 scripts/blood_bot.py find-new   --days 7 --limit 15   # Blood projects not in the list yet
python3 scripts/blood_bot.py review-pr                        # review open PRs for duplicates
python3 scripts/blood_bot.py all --dry-run                    # show what would happen
```

- `find-new` reads the blood-watch tracker plus repos tagged `topic:blood-lang`, ignores anything already linked in any README, and reports the rest (also to Telegram when `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` are set).
- `review-pr` parses the entry lines added by each PR, flags duplicates, repos without `.blood` files and formatting problems, and leaves exactly one review comment per head commit.
- `review-issues` reads each open issue written with the "Suggest a project" form, checks the same rules, comments once, and adds the label `bot: ready` or `bot: needs changes`.
- State (already-reported projects, reviewed PR heads, reviewed issues) lives in `data/bot-state.json`, which is git-ignored.

## Editing the list itself

The README files and the site are generated, so do not hand-edit all six of them:

```sh
python3 tools/gen_readme.py      # entries_data.py + tools/i18n/*.json -> README*.md + data/i18n/*.json
python3 tools/export_entries.py  # entries_data.py -> data/entries.json (used by the site)
python3 scripts/update_pulse.py  # blood-watch stats + fresh-this-week tables
python3 scripts/build_site.py    # data/** -> docs/index.html (GitHub Pages)
```

`tools/entries_data.py` is the source of truth for entries (English + Vietnamese), `tools/i18n/<code>.json`
holds the chrome and descriptions of the other languages.

`tools/blood` carries the same generator written in Blood: inside that folder run
`blood build -o ../../.bin/awesome.exe`, then `awesome readme` writes the six README files and
`awesome stars` refreshes `data/repos.json` from the GitHub API.

### Running it from Hermes instead of GitHub Actions

The scheduled work runs on the self-hosted Hermes agent (no Actions minutes). On the VPS:

```sh
# one command that refreshes stats, commits, reviews PRs and reports new projects
hermes cron create "0 3 * * *" --name blood-daily --timezone Asia/Ho_Chi_Minh \
  --workdir /root/awesome-blood --script scripts/cron_daily.py --no-agent --deliver telegram
```

`scripts/cron_daily.py` pulls the repo, runs `scripts/update_pulse.py` (commit + push when something
changed), runs `scripts/blood_bot.py review-pr`, `blood_bot.py find-new`, and once a week
`blood_bot.py check-links`. Needs `GITHUB_TOKEN` in the environment and a git remote that can push.

A second job scans X for projects that have not reached blood-watch yet. It is an agent job
(`web_search` + `grep README.md`) and stays quiet unless it finds something:

```sh
hermes cron create "20 */6 * * *" --name awesome-blood-x --timezone Asia/Ho_Chi_Minh \
  --workdir /root/awesome-blood --deliver telegram --reasoning-effort low \
  "$(cat scripts/x-scan-prompt.md | sed -n '/^```text$/,/^```$/p' | sed '1d;$d')"
```

The prompt lives in [`scripts/x-scan-prompt.md`](scripts/x-scan-prompt.md). It answers `[SILENT]` when
there is nothing new, which makes Hermes skip the delivery.
