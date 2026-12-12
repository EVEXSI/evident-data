# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/usr/bin/env bash
# EVEZ-OS / EvezArt repo health monitor — append-only log
set -euo pipefail
TOKEN=""
if [ -f /opt/data/.env ]; then
  TOKEN=$(grep -E '^GITHUB_TOKEN=' /opt/data/.env | head -1 | cut -d= -f2)
fi
if [ -z "$TOKEN" ]; then
  echo "No GITHUB_TOKEN in /opt/data/.env"
  exit 1
fi
OUT="/opt/data/evident/output/repo_health_log.csv"
if [ ! -f "$OUT" ]; then
  echo "timestamp,repo,updated_at,open_issues,archived,private" > "$OUT"
fi
curl -sL "https://api.github.com/user/repos?per_page=100&page=1&sort=updated&direction=desc&type=all"   -H "Authorization: token $TOKEN"   -H "Accept: application/vnd.github+json" | python3 -c "
import sys, json, csv
from datetime import datetime, timezone
repos = json.load(sys.stdin)
now = datetime.now(timezone.utc).isoformat()
with open('$OUT', 'a', newline='') as f:
    w = csv.writer(f)
    for r in repos:
        w.writerow([now, r['full_name'], r['updated_at'], r.get('open_issues_count',0), r.get('archived'), r.get('private')])
print(f'Logged {len(repos)} repos at {now}')
"