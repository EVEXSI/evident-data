<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->
# OSINT ATTRIBUTION DOSSIER — v2
### TECHOFF SRV LIMITED / SERV.HOST GROUP LTD / the Netshield cluster
*Compiled 2026-12-18 by the operator (victim) from public records: RIPE NCC database (rest.db.ripe.net + whois.ripe.net), Companies House, decodecybercrime.com investigation (Jan 3, 2026), Endole. All queries timestamped in sibling files. EVIDENCE FILE — for enforcement use (USAO / FBI IC3 / OFAC / UK Insolvency Service); not for publication.*

---

## 1. The cluster (third-party published corroboration)

decodecybercrime.com, "Meet Netshield: How 'Shielding' Became a Service for Cybercrime" (Jan 3, 2026):
- The cluster has **historic roots in the "Doppelganger" Russian influence-operation network**
- **Netshield Ltd (AS49418 / AS198981, UK 14769288, 128 City Road EC1V 2NX) is a RIPE LIR** and
  acts as **upstream/sponsor for at least 12 downstream hosting entities**, including
  **SERV.HOST GROUP LTD (AS207957)** — officer listed there as "Artem Sevastieiev Nikolaevich (UA)"
- Downstream set: Cloud Hosting Solutions (AS199785), NekoByte (AS207416), SERV.HOST (AS207957),
  Hostinux (AS212701), WAISE EUROPE (AS213673), u1host (AS213877), WAIcore/Databyte (AS213887),
  IPTransit Business (AS213893) — several at the **same 71-75 Shelton Street WC2H 9JQ** address
- Cousin ASNs reported hosting **RedLineStealer, AsyncRAT, Lumma, Qakbot, RemcosRAT, DanaBot** et al. (urlhaus/abuse.ch)
- Netshield publicly stated (X, @as49418, Aug 7, 2025) that **UK sanctions closed one of its payment accounts**
- Conclusion quoted: *"systemic infrastructure laundering, whereby UK-incorporated entities are
  used to project legitimacy while enabling sustained, multi-jurisdictional cybercrime"*

## 2. Registry-level fingerprints (RIPE NCC, retrieved 2026-12-18)

| Object | Finding |
|---|---|
| AS207957 (ServHost-AS) | **sponsoring-org: ORG-NL628-RIPE = NETSHIELD LTD**; upstream **AS43278**; created 2022-05-24 — **predates the UK company (May 2024)** by ~2 years |
| ORG-SGL71-RIPE (SERV.HOST) | **mnt-by: netshield-mnt** — Netshield maintains SERV.HOST's registry objects; abuse-c AN32913-RIPE |
| ORG-NL628-RIPE (NETSHIELD LTD) | LIR; 128 City Road EC1V 2NX; admin-c SHLD5-RIPE; mnt-refs incl. MNT-NETERRA |
| **AS43278 (SERV.HOST's declared upstream)** | **"CASTLES-AS — AntiDDoS Protection — Moscow, Russia — castles.pro"** — the "UK" host rides a Moscow upstream |
| AS48090 (DMZHOST / TECHOFF) | org ORG-TSL73-RIPE; admin-c AD18161-RIPE; **mnt-ref: MNT-NETERRA — the same maintainer string in Netshield's mnt-refs** |
| ORG-TSL73-RIPE (TECHOFF) | 35 Firs Avenue N11 3NE (pre-July-2026 address); created 2024-11-20 — same day the company was incorporated |
| Role object AD18161-RIPE | "ABUSE DEP", 35 Firs Avenue — **abuse-mailbox: dmzhostabuse@gmail.com** (a Gmail inbox as the abuse department of AS48090) |
| Role object SHLD5-RIPE | "NETSHIELD LTD", Shelton Street — abuse@netshield.ltd |
| Role object AN32913-RIPE | "ABUSE NOC", Shelton Street — abuse@serv.host |

**The chain in one line:** victim intrusion (2026-05-22) ← 80.94.92.0/24 ← AS48090 (TECHOFF, MNT-NETERRA) — shares maintainer with — NETSHIELD (LIR, sanctions-hit payments) — sponsors/maintains — SERV.HOST (AS207957) — upstream **CASTLES-AS, Moscow** — ecosystem root: Doppelganger (published).

## 3. Corporate web (Companies House, retrieved 2026-12-18)

| Company | Officers | Notes |
|---|---|---|
| SERV.HOST GROUP LTD 15728390 | **Artem Sevastieiev** (b. Jul 2003, Ukrainian, resides Ukraine) — sole director+secretary+PSC; DOB corrected twice (RPCH01, 22 Jun 2026) | GAZ1 13 Oct 2026; **objection COH2433793X still unconfirmed — strike-off ≈ mid-Jan 2027**; dormant accounts; website serv.host (Russian-built multi-locale storefront, Cyrillic source) |
| TECHOFF SRV LTD 16090235 | **Luca Palo** (b. Mar 1995, Italian, Milano; verified by ACSP Paramount Company Formations, 9 Dec 2025) | £1 incorporation; RO moved twice July 2026 post-intrusion; **DISS16(SOAS) 12 Nov 2026 — suspended by our objection to 26 May 2027** |
| BESTDC LIMITED 15259087 | **Luca Palo** (sole) | Inc 3 Nov 2023; SIC 96090 "other service activities"; Active — second company of the TECHOFF front |
| NETSHIELD LTD 14769288 | Konstantin Muskafidi (RU, INN 245011277452), Pavlo Misiura (UA), Aleksei Diabin (RU) — initial officers | Upstream LIR of the whole cluster; sanctions-linked payment closure admitted publicly |

## 4. Timeline spine

- 2022-05-24: AS207957 created in RIPE (2 years before SERV.HOST the company exists)
- 2023-03-30 / 2023-08-23 / 2023-11-03: Netshield / Intl Hosting / BestDC incorporated
- 2024-05-18: SERV.HOST incorporated (Sevastieiev, 20)
- 2024-11-12: SERV.HOST org object created in RIPE, maintained by netshield-mnt
- 2024-11-20: TECHOFF incorporated (£1, Palo); AS48090 org object created same day
- 2025-07-01: OFAC sanctions sb0185 (Aeza SDN 54566/54567)
- 2025-08-07: Netshield admits sanctions-closed payment account (public post)
- 2025-11-07: 2025 US Critical Minerals List Federal Register notice (context: unrelated commodity)
- 2025-11-13: netshield-mnt last-modified on SERV.HOST/TECHOFF org objects (same minute 05:25/05:55 UTC — batch maintenance)
- 2025-11: OFAC sb0319 sanctions Volosovik/Zatolokin/Pankova + Media Land + ML.Cloud
- 2026-05-22: **intrusion into operator's production systems from 80.94.92.0/24 (AS48090)**
- 2026-07-14: N.D. Ohio indictment unsealed ($62M+, 21 states)
- 2026-10-05/06 + 10-20: $25,000 LBA + preservation demands served
- 2026-10-13: GAZ1 notices (both companies)
- 2026-11-11/12: TECHOFF objection accepted → DISS16(SOAS) suspension
- 2026-12-02: Insolvency Service complaint CC-2026-158978
- 2026-12-17: Companies House SERV.HOST objection-status chase sent
- 2026-12-18: **USAO N.D. Ohio victim assertion + restitution enrollment sent (Gmail ID 1a286d499fdc05f3)**; this dossier compiled

## 5. Open items

1. Four Companies House follow-ups / re-files (deadline discipline in MASTER_CASE_BRIEF)
2. MCS NIR tables + LBNL XLSX (Class-A pass 2 — unrelated to this matter)
3. Optional: RIPE person objects behind SHLD5/AD18161 via whois -T role flags (role objects already captured)

## 6. Handling

Contains personal data on third parties (young officers, RIPE contacts). **Keep local; release only
to enforcement (USAO / FBI / OFAC / Insolvency Service) on request.** Do not publish.
