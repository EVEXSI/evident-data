# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/usr/bin/env python3
import argparse, csv, json, sys
from datetime import datetime, timedelta

def d(s):
    return datetime.strptime(s, "%Y-%m-%d").date()

# Observed holidays, 2026. Edit to match the agency's own calendar.
HOLIDAYS = {
    "2026-01-01","2026-01-19","2026-02-16","2026-05-25","2026-06-19",
    "2026-07-03","2026-09-07","2026-10-12","2026-11-11","2026-11-26",
    "2026-12-25",
}

def add_business_days(start, n):
    cur = start
    left = n
    while left > 0:
        cur += timedelta(days=1)
        if cur.weekday() < 5 and cur.isoformat() not in HOLIDAYS:
            left -= 1
    return cur

def main():
    p = argparse.ArgumentParser(description="Triage a records-request queue.")
    p.add_argument("--csv", required=True)
    p.add_argument("--days", type=int, default=10)
    p.add_argument("--calendar", action="store_true", help="count calendar days instead of business days")
    p.add_argument("--as-of", default=None)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    asof = d(a.as_of) if a.as_of else datetime.now().date()
    rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8")))
    out = []
    for r in rows:
        rd = d(r["request_date"])
        due = (rd + timedelta(days=a.days)) if a.calendar else add_business_days(rd, a.days)
        st = (r.get("status") or "OPEN").strip().upper()
        if st == "WITHDRAWN":
            flag = "WITHDRAWN"
        elif st == "RESPONDED":
            flag = "CLOSED"
        else:
            flag = "OVERDUE" if asof > due else "OPEN"
        out.append({"id": r["id"], "agency": r["agency"], "request_date": r["request_date"],
                    "due": due.isoformat(), "flag": flag,
                    "rows": int(r.get("rows") or 0), "redactions": int(r.get("redactions") or 0)})
    counts = {}
    for x in out:
        counts[x["flag"]] = counts.get(x["flag"], 0) + 1
    if a.json:
        print(json.dumps({"as_of": asof.isoformat(), "days": a.days, "counts": counts, "rows": out}, indent=2))
    else:
        unit = "calendar" if a.calendar else "business"
        print(f"as-of {asof} | response window {a.days} {unit} days")
        print(f"{'ID':8} {'DUE':12} {'FLAG':10} {'ROWS':>5} {'REDACT':>7}  AGENCY")
        for x in out:
            print(f"{x['id']:8} {x['due']:12} {x['flag']:10} {x['rows']:5} {x['redactions']:7}  {x['agency']}")
        print("\ncounts:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
        for x in [y for y in out if y["flag"] == "OVERDUE"]:
            print(f"OVERDUE {x['id']} due {x['due']} - {x['agency']}")
    sys.exit(1 if any(x["flag"] == "OVERDUE" for x in out) else 0)

main()
