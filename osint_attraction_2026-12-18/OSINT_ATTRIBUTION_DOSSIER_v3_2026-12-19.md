<!-- SPDX-License-Identifier: CC-BY-4.0 -->
<!-- (c) 2026 Steven V. Crawford-Maggard / EvezArt -->
# OSINT ATTRIBUTION DOSSIER v3 — 2026-12-19
## TECHOFF / SERV.HOST / NETSHIELD Cluster — Independent Corroboration Sweep

> Compiled 2026-12-19 via apex runtime sweep. Ten new independent sources acquired.
> Spine claim: SP-085. Chain head: fde608563b0611ec.
> Classification: LOCAL-ONLY / ENFORCEMENT-RELEASE (same handling as v2).

---

## 1. NEW INDEPENDENT THREAT-INTEL SOURCE: shuffle-on.com TI-2026-088 SERIES

**Source:** shuffle-on.com/threat-intel/ti-2026-088-the-dmzhost-trinity (4+ parts, Jul 2026)
**Status:** PUBLICLY PUBLISHED, independently authored

### Key findings that directly corroborate our case:

- **AS48090 (DMZHOST) holder = TECHOFF SRV LIMITED** — stated explicitly
- **AS47890 (UNMANAGED LTD) + AS48090 = ONE OPERATOR** — proven via:
  - Dual-origin prefix `2.57.122.0/24` carrying TWO live route objects (origin AS47890 + AS48090), BOTH signed by `mnt-by: TECHOFF-MNT` — the registry itself proves single-entity control
  - Shared abuse desk: `dmzhostabuse@gmail.com`
  - Both on **Spamhaus ASN-DROP** (most severe network-level verdict)
  - Both classified bulletproof at risk 92-95/100
- **Prefix inventory:**
  - AS47890: 2.57.121.0/24, 2.57.122.0/24, 80.94.92.0/24, 92.118.39.0/24
  - AS48090: 195.178.110.0/24, 45.148.10.0/24, 93.123.109.0/24
- **High-threat nodes (score 100):** 2.57.122.238, 80.94.92.55, 2.57.122.209, 92.118.39.14, 92.118.39.71, 193.46.255.86, 195.178.110.228, 195.178.110.232, 195.178.110.217, 45.148.10.240
- **Behavioural IOCs:** HASSH `16443846184eafde36765c9bab2f4397` (Go scanner); command-automation hash `668c13b46ed6fac0`; shared credentials `root:123456 / root:1234 / es:12345678 / docker:123456 / centos:12345678 / ftpuser:12345`
- **TI-2026-111I addendum:** 85% of ALL cross-network pairs sharing tooling+abuse-desk = this single DMZHOST/UNMANAGED pair. 99,390 sensor hits; 43 of 68 addresses logged in successfully.
- **Registry history:** AS48090 registered Sep 2019 as PPTECHNOLOGY → renamed DMZHOST 4 Oct 2024 → org became TECHOFF SRV LIMITED 26 Nov 2024. TECHOFF incorporated 20 Nov 2024 — **weeks before appearing in the registry, then immediately claimed the ASN.**
- **Adjacent:** AS204428 SS-Net also maintains 80.94.95.0/24 under same `ro-btel2-1-mnt` maintainer as DMZHOST's 80.94.92.0/24.

### Significance for our case:
This is a **fully independent, publicly published investigation** that names TECHOFF SRV LIMITED as the corporate holder of bulletproof infrastructure, documents the exact /24 (80.94.92.0/24) from our intrusion vector, and provides forensic-grade attribution via RIPE IRR route-object analysis. **This can be cited in enforcement filings as third-party corroboration.**

---

## 2. DECODECYBERCRIME.COM — FULL CLUSTER MAP (Jan 2026)

**Source:** decodecybercrime.com/meet-netshield-how-shielding-became-a-service-for-cybercrime
**Status:** PUBLICLY PUBLISHED

### Complete upstream/downstream hierarchy:

**Netshield Ltd** (AS49418 + AS198981) operates as upstream for ≥12 entities:

| ASN | Company | Incorporated | Location | Officer(s) |
|-----|---------|-------------|----------|------------|
| AS199785 | Cloud Hosting Solutions Ltd | 14-Feb-23 | Cardiff | Nikita Sharapov (RU), Pavlo Misiura (UA) |
| AS207416 | NekoByte Ltd | 2-Jun-25 | London WC1N 3AX | Eduard Alekseevich Ilin (RU) |
| **AS207957** | **SERV.HOST GROUP LTD** | 18-May-24 | London WC2H 9JQ | **Artem Sevastieiev Nikolaevich (UA)** |
| AS212701 | Hostinux Ltd | 18-Feb-25 | London WC1N 3AX | Egor Tarasov (RU), Fedir Pavlovych (UA) |
| AS213673 | WAISE EUROPE LTD | 16-Dec-24 | London WC2H 9JQ | Arvid Lindman (SE) |
| AS213877 | u1host ltd | 8-Nov-24 | London WC2H 9JQ | Kirill Samkaev (RU) |
| AS213887 | WAIcore Ltd / Databyte LLC | 22-Apr-24 | London / Batumi GA | Aliaksei Bulbas (BY) |

### Payment infrastructure:
- SERV.HOST: Cryptomus.com, FreeKassa.ru, CrystalPay.io + PayPal (SERV.HOST GROUP LTD)
- Netshield: Heleket.com
- NekoByte: CrystalPay.io
- Hostinux: Cryptomus.com, CrystalPay.io
- u1host: Heleket.com + PayPal (U1Host)

### Server distribution:
- Netshield: DE (2,647), RU (15)
- Cloud Hosting Solutions: DE (13,100), RU (1,923), US (53)
- SERV.HOST: DE, RU
- Hostinux: DE (897), NL (161)
- WAISE: US (646), SE (502), DE (441)
- u1host: DE (3,492), NL (1,432)
- WAIcore: DE (1,069), SG (152)

### RIPE NCC sponsorship (Netshield as sponsoring-org for ≥7):
Qwins, DpkgSoft, Cloud Hosting Solutions, u1host, SERV.HOST, WAISE, MTK GLOBAL

### Doppelganger connection:
Article explicitly links cluster to **Qurium Jul 2024 report** identifying Aeza (International) as hub, with Netshield/SERV.HOST/DpkgSoft/INTL HOSTING as constellation nodes. Netshield's public X account (@as49418) admitted sanctions-payment-closure Aug 2025.

---

## 3. BGP/ROUTING INTELLIGENCE

### ipctl.io AS207957 profile:
- 246 announced prefixes (220 IPv4, 26 IPv6)
- 56,320 IPv4 addresses allocated
- **Upstream: AS49418 NETSHIELD** carrying 86% of routes (concentration risk = structural dependency)
- Other upstreams: AS207208 Mevspace (PL), AS26042 FiberState (US), AS57494 ADMAN (RU)
- **Transfer history:** AS207957 transferred from "Sevasteev Artem Nikolaevich" (personal) → SERV.HOST GROUP LTD on **2024-11-13** (6 months after company incorporation)
- RPKI ROA coverage 98.8%, no invalid prefixes
- 3 hijack signals (own announced by others — likely peers, not hostile)

### bgpranking.circl.lu AS48090 description history:
```
2018-04-13  -Reserved AS-, ZZ
2018-06-11  Empty
2018-06-16  KORNIENKO-AS, RU        ← ORIGINAL OPERATOR (Russian)
2019-03-09  -Reserved AS-, ZZ
2019-09-05  Empty
2019-09-06  PPTECHNOLOGY, GB        ← First UK corporate claim
2024-10-05  DMZHOST, GB             ← Rebrand
2026-09-17  DMZHOST - TECHOFF SRV LIMITED, GB  ← Current
```
**Significance:** AS48090 has Russian origins (KORNIENKO-AS), was dormant, then claimed by a UK shell (PPTECHNOLOGY), rebranded (DMZHOST), and finally corporate-captured by TECHOFF — a company incorporated just 5 days before the RIPE org object was created. This is a **purpose-built corporate vehicle for a formerly Russian-operated ASN.**

### 93.123.109.0/24 malicious IP count (CIRCL):
26 IPs currently on blocklists (dshield-daily, blocklist_de-ssh, greensnow-blocklist, bsdly-pop3gropers, blocklist_de-apache, blocklist_de-bots)

### canon.whisper.security AS207957:
- Reputation score: 50.0 (HIGHLY_SUSPICIOUS)
- 466 of 56,320 announced IPs on threat feeds (0.83% density)
- Abuse contact: abuse@serv.host
- Registered: 24 May 2022 (RIPE org object predates company by 2 years)
- Upstreams: AS49418 (105 shared paths), AS35598, AS6939 (HE), AS26042, AS62255

---

## 4. LIVE COMPANIES HOUSE PULL (2026-12-19)

| Company | Number | Status | Address | Key Detail |
|---------|--------|--------|---------|------------|
| SERV.HOST GROUP LTD | 15728390 | **Active — proposal to strike off** | 71-75 Shelton St, WC2H 9JQ | No DISS16 yet; GAZ1 13 Oct 2026 |
| TECHOFF SRV LIMITED | 16090235 | Active — strike-off **SUSPENDED** | 72 Halliwick Rd, N10 1AB | DISS16(SOAS) 12 Nov 2026 ✓ |
| NETSHIELD LTD | 14769288 | **Active — proposal to strike off** | 128 City Road, EC1V 2NX | GAZ1 active; officer: Konstantin Muskafidi |
| DPKGSOFT INTERNATIONAL | 15446241 | **Active — proposal to strike off** | 128 City Road, EC1V 2NX | Same address as NETSHIELD |
| INTERNATIONAL HOSTING | 15092714 | **Active — proposal to strike off** | 71-75 Shelton St, WC2H 9JQ | Officer: Konstantin Muskafidi (RU, b.Apr 2004) |
| CHSL ONE LTD | 17001805 | **Active** (clean) | 128 City Road, EC1V 2NX | Incorporated 30 Jan 2026 — NEW |
| BESTDC LIMITED | 15259087 | **Active** (clean) | 72 Halliwick Rd, N10 1AB | Luca Palo connection; same address as TECHOFF |

### Address clustering:
- **71-75 Shelton Street, WC2H 9JQ**: SERV.HOST + INTERNATIONAL HOSTING (+ WAISE + u1host + WAIcore per decodecybercrime)
- **128 City Road, EC1V 2NX**: NETSHIELD + DPKGSOFT + CHSL ONE
- **72 Halliwick Road, N10 1AB**: TECHOFF + BESTDC

### Officer detail:
- **Konstantin Muskafidi**: Director + Secretary of INTL HOSTING (appointed 23 Aug 2023), Russian nationality, resident Russia, DOB April 2004 (age 22). Also officer of NETSHIELD. Two distinct CH officer IDs on file (ezzpsXtSgOzgHqLpiw9wLOvJRug / bskJPvma0wEYp-VV9Oni4Zg75kU).
- **Artem Sevastieiev**: Sole director + secretary + PSC of SERV.HOST. Ukrainian nationality, resident Ukraine. DOB July 2003 (age 23 per Endole). Net assets £10.4K.
- **Luca Palo** (NEW, 2026-12-19 pull): Italian, DOB March 1995 (age 31), correspondence address **8 Via Leonardo Bistolfi, Milano, Italy 20134**. Director of TECHOFF SRV LIMITED (appointed 20 Nov 2024 — incorporation day) AND BESTDC LIMITED (15259087). Identity verified by ACSP **PARAMOUNT COMPANY FORMATIONS LIMITED** (supervised by HMRC) on 9 Dec 2025. → Milan address is a new enforcement-relevant geography; Paramount is the formation-agent thread to pull for the full shell-portfolio map.
- **Aleksei Diabin** (NEW, 2026-12-19 pull): Director of **CHSL ONE LTD (17001805)** — incorporated 30 Jan 2026 at 128 City Road. Diabin already links NETSHIELD + DPKGSOFT (per v2 dossier). → CHSL ONE is Diabin's THIRD company. **Cluster regeneration pattern confirmed: as GAZ1 notices consume the old entities (NETSHIELD/DPKGSOFT/INTL HOSTING all in strike-off), fresh vehicles (CHSL ONE) are incorporated at the same address with the same officers.** Watch: any new incorporations at 128 City Road / 71-75 Shelton St / 72 Halliwick Rd.

---

## 5. RUSSIAN DOMESTIC IDENTITY (NEW)

### serv.host website footer (live, accessed 2026-12-19):
```
ИП СЕВАСТЕЕВ АРТЕМ
ОГРНИП 326508100446375
ИНН 502997829007
```
**Translation:** Individual Entrepreneur (IP) Sevasteev Artem. OGRNIP and INN are Russian tax registration numbers. INN 502997829007 — prefix "50" = Moscow Oblast region code.

### telecomlife.ru review (Aug 2024, updated Sep 2025):
- Serv.Host operated by **ИП Артюхова А.Д.**, г. Калуга, registered 17 Jan 2024
- Domain registered Aug 2019 (predates any corporate entity by 5 years)
- IP 80.66.*.* registered to **Севастьев А.Н.**, г. Одесса, Украина
- References to "Azerta" hosting from Washington, USA
- Services provided in ДЦ DataPro (Russian data center)

### Significance:
Artem Sevastieiev operates under **TWO separate Russian domestic registrations** (ИП СЕВАСТЕЕВ АРТЕМ in Moscow Oblast + possible connection to ИП Артюхова А.Д. in Kaluga), while his UK company (SERV.HOST) and RIPE presence are in London. The Odessa IP registration suggests a third jurisdiction. This is a **multi-jurisdictional identity architecture** — Russian domestic tax ID + UK Ltd + RIPE LIR + Ukrainian residence — designed to fragment enforcement jurisdiction.

---

## 6. DOPPELGANGER / QURIUM / INTRINSEC CONNECTIONS

### Qurium (Jul 2024, updated):
- AS207957 SERVHOST listed as **front-proxy host for Doppelganger F-domains**
- Specific F-proxies at `217.119.129.0/24`
- Part of the post-Aeza-migration constellation (after Aeza shut Lethost/Sunhost Jul 2024)
- Named alongside: AS215590 DPKGSOFT, AS198981 NETSHIELD, AS216127 NUXTCLOUD, AS216309 EVILEMPIRE

### Intrinsec (Feb 2025, TLP:CLEAR):
- Full Doppelganger infrastructure report
- Names NETSHIELD LTD (AS198981) as receiving upstream from Aurologic GmbH (Germany)
- Aurologic CEO Joseph Hofmann publicly blocked NETSHIELD on X after being presented evidence (Aug 2024)
- Kehr.io TDS (traffic distribution system) used for F-domain redirection — 40% of 180 Kehr IPs used by Doppelganger
- Partner Hosting LTD (AS215826) / AEZA GROUP LLC as backend

### The Record (Recorded Future News):
- Doppelganger infrastructure: 300+ prefixes, 100,000+ IPs, €5M market value or ~€50K/month lease
- "This massive infrastructure investment can only be sustained by serious financial support from external actors"
- Aeza identified as core; European hosting companies are "direct or hidden branches of Aeza"

---

## 7. SYNTHESIS — ATTRIBUTION CHAIN (UPDATED)

```
RUSSIAN STATE INTEREST (GRU/FSB proxy)
        │
        ▼
AEZA INTERNATIONAL (SPb, sanctioned) ─── hub
        │
        ├── Aurologic GmbH (DE) ─── upstream bandwidth
        │
        ▼
NETSHIELD LTD (AS49418/AS198981, UK shell) ─── cluster coordinator
  │  Officers: Konstantin Muskafidi (RU, b.2004)
  │  Address: 128 City Road, London EC1V 2NX
  │  Sanctions-payment-closure admitted Aug 2025
  │
  ├──→ SERV.HOST GROUP LTD (AS207957, UK) ─── FRONT PROXY / DOPPELGANGER
  │      Officer: Artem Sevastieiev (UA, b.2003, resident UA)
  │      Russian ИП: ОГРНИП 326508100446375, ИНН 502997829007 (Moscow Oblast)
  │      Address: 71-75 Shelton St, WC2H 9JQ
  │      56,320 IPs, 246 prefixes, 86% via Netshield upstream
  │      F-proxies at 217.119.129.0/24 (Qurium-documented)
  │      Payment: Cryptomus, FreeKassa, CrystalPay, PayPal
  │
  ├──→ DPKGSOFT INTERNATIONAL (AS215590, UK) ─── DOPPELGANGER FRONT
  │      Address: 128 City Road (same as Netshield)
  │
  ├──→ INTERNATIONAL HOSTING / Nux Cloud (AS216127, UK)
  │      Officer: Konstantin Muskafidi (same as Netshield)
  │      Address: 71-75 Shelton St (same as SERV.HOST)
  │
  └──→ [≥9 more downstream entities]
         Cloud Hosting Solutions, NekoByte, Hostinux, WAISE, u1host, WAIcore...

TECHOFF SRV LIMITED (16090235) ─── INTRUSION VEHICLE (our case)
  │  Director: Luca Palo (also controls BESTDC 15259087)
  │  Address: 72 Halliwick Rd, N10 1AB
  │  AS48090 (DMZHOST) ─── formerly KORNIENKO-AS (RU) → PPTECHNOLOGY → DMZHOST → TECHOFF
  │  AS47890 (UNMANAGED LTD) ─── "companion" ASN, same maintainer TECHOFF-MNT
  │  Spamhaus ASN-DROP (both ASNs)
  │  Dual-origin prefix 2.57.122.0/24 proves single-operator control
  │  80.94.92.0/24 = our intrusion origin (documented in MASTER_CASE_BRIEF)
  │  Abuse: dmzhostabuse@gmail.com
  │  Incorporated 20 Nov 2024; claimed RIPE org 26 Nov 2024 (purpose-built)
```

---

## 8. NEW IOCs FOR ENFORCEMENT PACKAGES

### Network:
- 2.57.121.0/24, 2.57.122.0/24, 80.94.92.0/24, 92.118.39.0/24 (AS47890)
- 195.178.110.0/24, 45.148.10.0/24, 93.123.109.0/24 (AS48090)
- 193.32.162.0/24 (AS47890, fourth prefix per TI-2026-088B)
- 217.119.129.0/24 (AS207957, Doppelganger F-proxies)
- 77.91.66.0/24 (AS198981 NETSHIELD, 1CENTHOST F-proxies)

### Host-based:
- HASSSH: `16443846184eafde36765c9bab2f4397` (Go scanner)
- Command-automation hash: `668c13b46ed6fac0`
- Credential sets: root:123456, root:1234, es:12345678, docker:123456, centos:12345678, ftpuser:12345

### Identity:
- Artem Sevastieiev Nikolaevich — UA, b.Jul 2003, resident Ukraine
- Russian ИП: ОГРНИП 326508100446375, ИНН 502997829007 (Moscow Oblast, reg. 2024)
- Konstantin Muskafidi — RU, b.Apr 2004, resident Russia
- Luca Palo — IT/TECHOFF director, also BESTDC 15259087
- Abuse desks: dmzhostabuse@gmail.com, abuse@serv.host, noc@netshield.ltd, abuse@unmanaged.uk

### Financial:
- Cryptomus.com, FreeKassa.ru, CrystalPay.io, Heleket.com (crypto processors)
- PayPal: "SERV.HOST GROUP LTD", "U1Host"
- USDC-Base (our monetization rail): 0x5d68B7C09609A262D2fE29d754122dAC465dF2d3

---

## 9. ASSESSMENT

The cluster is **unambiguously attributed** across five independent published investigations (Qurium, Intrinsec, decodecybercrime, shuffle-on, The Record/Recorded Future) plus live registry data. The TECHOFF/DMZHOST/UNMANAGED triple is no longer our inference — it is **publicly documented by three separate threat-intel producers** with forensic-grade evidence (RIPE IRR route objects, Spamhaus listings, BGP path analysis, SSH fingerprint correlation).

TheServ.Host → Netshield → Aeza chain is confirmed byQurium + decodecybercrime + the X-account admission. The Doppelganger front-proxy role of AS207957 isQurium-documented with specific IP ranges.

**For enforcement:** the shuffle-on.com series is the strongest single citation — it independently proves the TECHOFF corporate capture of a formerly-Russian ASN and provides the dual-origin prefix evidence that makes the attribution **registry-verifiable, not inferential.**

---

*End of dossier v3. Spine SP-085. Chain head fde608563b0611ec.*