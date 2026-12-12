# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/usr/bin/env python3
"""
Bulk-archive stale EvezArt repos.
Usage:
  python3 stale_archiver.py --dry-run   # preview only
  python3 stale_archiver.py --execute   # actually archive
Requires GITHUB_TOKEN env var or reads from /opt/data/.env if present.
"""
from __future__ import annotations
import os, sys, json, urllib.request, time
from pathlib import Path
from datetime import datetime, timezone

TOKEN = os.environ.get("GITHUB_TOKEN", "")
if not TOKEN:
    env_path = Path("/opt/data/.env")
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            if line.startswith("GITHUB_TOKEN="):
                TOKEN = line.split("=", 1)[1].strip()
                break

if not TOKEN:
    print("ERROR: No GITHUB_TOKEN found. Set env or add to /opt/data/.env")
    sys.exit(1)

HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github+json",
    "User-Agent": "Hermes-Agent",
    "Content-Type": "application/json"
}

def gh_get(path):
    req = urllib.request.Request(f"https://api.github.com{path}", headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read())

def gh_patch(path, body):
    data = json.dumps(body).encode()
    req = urllib.request.Request(f"https://api.github.com{path}", data=data, headers=HEADERS, method="PATCH")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read())

def main():
    dry_run = "--dry-run" in sys.argv
    execute = "--execute" in sys.argv
    if not dry_run and not execute:
        print("Usage: stale_archiver.py --dry-run | --execute")
        sys.exit(1)

    print("Fetching all repos...")
    repos = []
    page = 1
    while True:
        url = f"https://api.github.com/user/repos?per_page=100&page={page}&sort=updated&direction=desc&type=all"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.loads(r.read())
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
        time.sleep(0.3)

    cutoff = "2026-07-01"
    active_public = [r for r in repos if not r.get("archived") and r.get("visibility") == "public"]
    stale = [r for r in active_public if (r.get("pushed_at") or "0000") < cutoff]
    stale.sort(key=lambda r: r["updated_at"])

    print(f"\nStale repos (not updated since {cutoff}): {len(stale)}")
    for r in stale:
        print(f"  {r['name']} | {r['updated_at'][:10]} | {r.get('language','')} | {(r.get('description') or '')[:60]}")

    if execute:
        print("\nArchiving...")
        for r in stale:
            try:
                gh_patch(f"/repos/{r['full_name']}", {"archived": True})
                print(f"  ✓ Archived {r['name']}")
            except Exception as e:
                print(f"  ✗ Failed {r['name']}: {e}")
            time.sleep(0.3)
    else:
        print("\nDRY RUN — re-run with --execute to archive")

if __name__ == "__main__":
    main()
