<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->
# EvezArt GitHub Audit — Public Repos Only
## Scraped 2026-10-27 via unauthenticated HTML scrape

**Caveats:**
- Only public repos visible (36 private repos need `gh` auth)
- Approximate count: ~90 public repos identified across 3 pages; org states 184 public / 36 private / 220 total
- No `gh` CLI installed; no GitHub token active in `/opt/data/.env`
- Repo health/CI/build status not inspected

## High-priority actions
1. **Activate GitHub token** — uncomment `GITHUB_TOKEN` in `/opt/data/.env` and install `gh` to unlock private repo audit and bulk maintenance
2. **Stale repos** — Repos last updated May–Jun 2026 and not touched since: `evez-bot`, `evez-code-review`, `evez-game`, `evez-liminal`, `evez-neural-nexus`, `evez-neurologic-monitor`, `evez-observatory`, `evez-openclaw-android`, `evez-meme-bus`, `evez-math-surpasser`
3. **Forks** — `evez-codex` (fork of openai/codex), `ai-system-prompts` (fork). Consider syncing or archiving.
4. **CI/CD** — No Actions/build status visible from scrape; add GitHub Actions to core EVEZ-OS repos (`evez-os`, `evez-gateway`, `evez-health-aggregator`, `evez-event-spine`)

## Recently active (Oct 2026)
- evez-credit-api (4 hours ago)
- evez-autonomous-ledger (6 hours ago)
- clawbreak (2 days ago)
- evez-net (2 weeks ago)
- agentvault (2 weeks ago)
- evez-atlas, evez-lineage, evez-omega-trade-protocol (last month)

## Repo list
See attached CSV: `/opt/data/evident/output/evezart_repo_audit.csv`

## Quick commands (run after adding GH token)
```bash
# list all repos with metadata
gh repo list EvezArt --limit 200 --json name,isArchived,isPrivate,updatedAt,primaryLanguage,stargazerCount,openIssues

# bulk archive stale repos
gh repo list EvezArt --limit 200 --json name,updatedAt --jq '.[] | select(.updatedAt < "2026-07-01") | .name' | xargs -I{} gh repo archive EvezArt/{}
```
