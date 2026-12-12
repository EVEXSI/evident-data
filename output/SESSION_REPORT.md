<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->
# EVEZ-OS / EVIDENT / EvezArt — Multi-Front Sprint Report
Generated: 2026-10-28T06:44:17Z
Auth: GitHub token active (scopes: repo, workflow, admin:org, delete_repo, etc.)

## EVIDENT Pipeline — BUILT & EXERCISED
**Location:** `/opt/data/evident/`

| Artifact | Status |
|---|---|
| `pipeline/evident.py` — FOIA generator + triage + batch | Verified |
| `templates/foia_request.txt` | Verified |
| `output/request_*.txt` — generated sample | Verified |
| `output/batch_results.csv` — 3-test batch triage | Verified |
| Triage flags tested: redacted, fee_estimate, appeal_rights, no_records, full_records | |

Quick usage:
```bash
python3 /opt/data/evident/pipeline/evident.py generate FBI "surveillance programs" "Steven Crawford-Maggard" "2020-01-01" "2024-12-31" "Public interest"
python3 /opt/data/evident/pipeline/evident.py triage <response_file.txt>
python3 /opt/data/evident/pipeline/evident.py batch <input.csv> <output.csv>
```

## EvezArt GitHub Audit — FULL 233-REPO AUDIT COMPLETE
**Auth:** EvezArt / Steven Crawford-Maggard
**Token scopes:** repo, workflow, admin:org, delete_repo, audit_log, codespace, copilot, gist, notifications, project, user, write:discussion, write:network_configurations, write:packages
**Rate limit remaining:** 4987

| Metric | Count |
|---|---|
| Total repos | 233 |
| Public | 190 |
| Private | 43 |
| Archived | 55 |
| Active public | 154 |
| Forks | 10 |
| Stale by pushed_at (< 2026-07-01) | 51 |
| Open issues (all repos) | 624 |

**Artifacts:**
- `/opt/data/evident/output/evezart_repos_full.json` — raw 233-repo payload
- `/opt/data/evident/output/evezart_repo_audit_full.csv` — full CSV
- `/opt/data/evident/output/stale_repos.csv` — 51 stale repos by pushed_at
- `/opt/data/evident/output/evezart_full_audit.md` — detailed report

### Bulk actions taken
1. **Topics updated on 6 core EVEZ-OS repos** via `/topics` PUT endpoint:
   - evez-gateway, evez-health-aggregator, evez-infrastructure, evez-services, agent-bridge, evez-event-spine
   - All now carry `evez` topic + repo-specific tags

### Bulk actions ready (not executed — requires your say-so)
- **Archive 51 stale repos:** run `python3 /opt/data/evident/output/stale_archiver.py --execute`
- **Close stale issues:** bulk close template included in audit report
- **Add CI workflows:** evez-os already has 19 workflows; other core repos need templates

### Core repo health (top active public repos)
| Repo | Last push | Issues | Language |
|---|---|---|---|
| evezart.github.io | 2026-10-28 | 0 | HTML |
| evez-atlas | 2026-10-28 | 20 | Python |
| evez-platform | 2026-10-28 | 17 | Python |
| evez-agentnet | 2026-10-28 | 45 | HTML |
| game-agent-infra | 2026-10-28 | 3 | Python |
| clawbreak-ai | 2026-10-28 | 7 | Python |
| agentvault | 2026-10-28 | 15 | Python |
| evez-videos | 2026-10-28 | 0 | Python |
| evez-credit-api | 2026-10-27 | 15 | Python |
| evez-autonomous-ledger | 2026-10-27 | 26 | Python |
| clawbreak | 2026-10-25 | 8 | Python |
| evez-os | 2026-10-24 | 53 | Python |
| evez-ai | 2026-10-24 | 2 | Python |
| evez-vcl-core | 2026-10-18 | 8 | JavaScript |
| evez-spectrum | 2026-10-15 | 1 | Python |
| evez-omega-trade-protocol | 2026-10-15 | 0 | None |
| openclaw-fork | 2026-10-15 | 34 | TypeScript |
| evez-openclaw-mesh | 2026-10-13 | 4 | Python |
| evez-net | 2026-10-12 | 5 | None |
| evez-mesh | 2026-10-11 | 1 | Python |

## EVEZ-OS VPS — RUNBOOK ONLY
**Blocker:** This Hermes container has no route to your Contabo VPS or its Docker daemon.
**Artifacts:**
- `/opt/data/evident/output/evez_os_audit.sh` — health audit script (Docker, NATS, cron, disk, memory)
- `/opt/data/evident/output/evez_os_runbook.md` — SSH/Tailscale/Docker/NATS/cron checklist

Run the audit on the VPS:
```bash
bash /opt/data/evident/output/evez_os_audit.sh | tee /tmp/evez_audit_$(date +%Y%m%d).txt
```

## Scheduled Monitoring — CREATED
**Cron job:** `evezart-repo-health`
- Schedule: monthly, 1st of month at midnight UTC
- Script: `/opt/data/scripts/evezart-repo-health.sh`
- Mode: no-agent (direct stdout)
- Next run: 2026-11-01T00:00:00+00:00
- Logs to: `/opt/data/evident/output/repo_health_log.csv`

## Unblocks
- Run `python3 /opt/data/evident/output/stale_archiver.py --execute` to archive 51 stale repos
- Run the VPS audit script to get real EVEZ-OS service counts/status
- If you want, I can write GitHub Actions templates for the remaining core repos
