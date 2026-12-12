# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/usr/bin/env python3
"""
EVIDENT — FOIA/eFOIA request generation, response triage, records pipeline.
"""
from __future__ import annotations
import csv, json, re, sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
TEMPLATES = BASE / "templates"
OUTPUT = BASE / "output"

AGENCIES = {
    "FBI": ("Federal Bureau of Investigation", "foia.fbi.gov"),
    "CIA": ("Central Intelligence Agency", "www.cia.gov"),
    "DOD": ("Department of Defense", "www.dod.mil"),
    "NSA": ("National Security Agency", "www.nsa.gov"),
    "ICE": ("Immigration and Customs Enforcement", "www.ice.gov"),
    "CBP": ("Customs and Border Protection", "www.cbp.gov"),
    "DEA": ("Drug Enforcement Administration", "www.dea.gov"),
    "ATF": ("Bureau of Alcohol, Tobacco, Firearms and Explosives", "www.atf.gov"),
    "USSS": ("U.S. Secret Service", "www.usss.gov"),
    "DHS": ("Department of Homeland Security", "www.dhs.gov"),
}

def generate_request(agency_key: str, subject: str, requester_name: str, date_range: tuple[str, str], purpose: str) -> str:
    agency, domain = AGENCIES.get(agency_key.upper(), (agency_key, ""))
    start, end = date_range
    tmpl = (TEMPLATES / "foia_request.txt").read_text()
    return tmpl.format(
        agency=agency,
        domain=domain,
        subject=subject,
        requester_name=requester_name,
        start_date=start,
        end_date=end,
        purpose=purpose,
        generated_date=datetime.now(timezone.utc).strftime("%B %d, %Y"),
    )

def triage_response(text: str) -> dict:
    lowered = text.lower()
    flags = []
    if "exemption" in lowered or "withheld" in lowered:
        flags.append("redacted")
    if "no records" in lowered or "no responsive" in lowered:
        flags.append("no_records")
    if "fee" in lowered and "estimate" in lowered:
        flags.append("fee_estimate")
    if "appeal" in lowered:
        flags.append("appeal_rights")
    if "classified" in lowered:
        flags.append("classified")
    if not flags:
        flags.append("full_records")
    return {
        "triage_date": datetime.now(timezone.utc).isoformat(),
        "flags": flags,
        "char_count": len(text),
    }

def run():
    if len(sys.argv) < 2:
        print("Usage: evident.py generate|triage|batch")
        return
    cmd = sys.argv[1]
    if cmd == "generate":
        req = generate_request(
            sys.argv[2], sys.argv[3], sys.argv[4], (sys.argv[5], sys.argv[6]), sys.argv[7]
        )
        out = OUTPUT / f"request_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        out.write_text(req)
        print(f"Wrote request to {out}")
    elif cmd == "triage":
        text = Path(sys.argv[2]).read_text()
        result = triage_response(text)
        print(json.dumps(result, indent=2))
    elif cmd == "batch":
        csv_path = sys.argv[2]
        out_csv = sys.argv[3] if len(sys.argv) > 3 else str(OUTPUT / "batch_results.csv")
        with open(csv_path, newline="") as f, open(out_csv, "w", newline="") as g:
            reader = csv.DictReader(f)
            writer = csv.DictWriter(g, fieldnames=["subject", "agency", "triage", "flags"])
            writer.writeheader()
            for row in reader:
                tri = triage_response(row.get("response_text", ""))
                writer.writerow({
                    "subject": row.get("subject"),
                    "agency": row.get("agency"),
                    "triage": "|".join(tri["flags"]),
                    "flags": json.dumps(tri["flags"]),
                })
        print(f"Wrote batch to {out_csv}")

if __name__ == "__main__":
    run()
