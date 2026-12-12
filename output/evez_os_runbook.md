<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->
# EVEZ-OS — VPS Connection & Health Runbook

## Prerequisites from this session
This Hermes container cannot reach your Contabo VPS or host Docker. Execute the
steps below directly on the VPS or via SSH.

## 1) SSH + Tailscale
```bash
# verify reachability
ssh -o StrictHostKeyChecking=accept-new root@<VPS_IP>
ping -c 3 <tailscale_ip>

# tailscale status
tailscale status
tailscale ping <other_node>
```

## 2) Docker services
```bash
# list all 21 services
docker ps --format 'table {{.Names}}	{{.Status}}	{{.Ports}}'
docker compose -f /opt/data/docker-compose.yml ps

# if compose file is elsewhere
find / -maxdepth 3 -name "docker-compose*.yml" -o -name "compose.yaml" 2>/dev/null

# quick restart all
docker compose -f /opt/data/docker-compose.yml restart
```

## 3) NATS
```bash
systemctl status nats
nats server report 2>/dev/null || nats server check 2>/dev/null
```

## 4) Cron jobs
```bash
crontab -l
for u in $(cut -d: -f1 /etc/passwd); do echo "=== $u ==="; crontab -u "$u" -l 2>/dev/null; done
ls -la /etc/cron.d/ /etc/cron.daily/ /etc/cron.hourly/
```

## 5) Copy-paste health audit
```bash
curl -fsSL https://pastebin_alternative_or_scp /opt/data/evident/output/evez_os_audit.sh -o /tmp/evez_audit.sh
chmod +x /tmp/evez_audit.sh
bash /tmp/evez_audit.sh | tee /tmp/evez_audit_$(date +%Y%m%d).txt
```

## 6) Quick fixes for common EVEZ-OS issues
```bash
# restart unhealthy containers
docker compose -f /opt/data/docker-compose.yml up -d --force-recreate

# prune dangling images
docker image prune -f

# NATS restart
systemctl restart nats
journalctl -u nats -f
```
