# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/usr/bin/env bash
set -euo pipefail
echo "=== EVEZ-OS Health Audit ==="
echo "Date: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "Host: $(hostname)"
echo "Uptime: $(uptime -p 2>/dev/null || echo 'n/a')"
echo

echo "--- Docker ---"
docker --version 2>/dev/null || echo "docker not available"
echo "Containers: $(docker ps -q 2>/dev/null | wc -l) running / $(docker ps -aq 2>/dev/null | wc -l) total"
echo

echo "--- Docker Compose ---"
if [ -f /opt/data/docker-compose.yml ]; then
    echo "Found /opt/data/docker-compose.yml"
    docker compose -f /opt/data/docker-compose.yml ps 2>/dev/null || echo "compose ps failed"
else
    echo "No /opt/data/docker-compose.yml found"
    ls -la /opt/data/compose* 2>/dev/null || true
fi
echo

echo "--- NATS ---"
systemctl is-active nats 2>/dev/null || echo "nats systemd unit not found/active"
ps aux | grep -i nats | grep -v grep || echo "no nats process"
echo

echo "--- Tailscale ---"
tailscale status 2>/dev/null || echo "tailscale not available"
echo

echo "--- Disk ---"
df -h /opt/data / 2>/dev/null
echo

echo "--- Memory ---"
free -h 2>/dev/null || echo "free not available"
echo

echo "--- 21 EVEZ services snapshot ---"
for svc in $(docker ps --format '{{.Names}}' 2>/dev/null | grep -i evez || true); do
    echo "$svc: $(docker inspect -f '{{.State.Status}} {{.State.Health.Status}}' $svc 2>/dev/null || echo 'unknown')"
done
echo

echo "--- Cron jobs ---"
crontab -l 2>/dev/null | grep -i evez || echo "no evez cron entries in root crontab"
for user in $(cut -d: -f1 /etc/passwd); do
    count=$(crontab -u "$user" -l 2>/dev/null | grep -i evez | wc -l)
    if [ "$count" -gt 0 ]; then
        echo "$user: $count evez cron entries"
    fi
done
echo

echo "--- Recent logs ---"
journalctl -u nats --since "24h ago" --no-pager 2>/dev/null | tail -20 || true
echo
echo "=== Audit complete ==="
