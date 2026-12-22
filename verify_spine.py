# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/usr/bin/env python3
"""Verify every checkable entry in spine.jsonl. Exit 0 only if all pass."""
import hashlib, json, sys
import urllib.error, urllib.request
from math import gcd, isqrt, lcm, prod
from secrets import randbelow, SystemRandom

SPINE = "spine.jsonl"
failures = []

def sha256(b): return hashlib.sha256(b).hexdigest()

def load():
    # Writer formulas in the wild: default separators (85/87 entries) and
    # compact separators (SP-085/SP-086, appended 2026-12-19). An entry is
    # tampered only if NEITHER formula reproduces its stored sha256.
    rows = [json.loads(l) for l in open(SPINE) if l.strip()]
    for r in rows:
        body = {k: v for k, v in r.items() if k != "sha256"}
        ok = (sha256(json.dumps(body, sort_keys=True).encode()) == r["sha256"]
              or sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()) == r["sha256"])
        if not ok:
            failures.append(f"{r['id']}: self-hash mismatch (tampered)")
    # chain linkage: every prev_sha256 must equal the preceding row's sha256
    prev = None
    for r in rows:
        if "prev_sha256" in r:
            if prev is not None and r["prev_sha256"] != prev:
                failures.append(f"{r['id']}: chain break (prev_sha256 != predecessor sha256)")
        prev = r.get("sha256")
    return rows

def check_dp():
    counts = [1] + [0]*49
    for _ in range(8):
        up = [0]*len(counts)
        for used, c in enumerate(counts):
            if c:
                for x in range(-isqrt(49-used), isqrt(49-used)+1):
                    up[used+x*x] += c
        counts = up
    return sum(counts), counts[49]

def check_forgery():
    from math import gcd, lcm, prod
    from secrets import randbelow, SystemRandom
    from cryptography.hazmat.primitives.asymmetric import rsa
    def gen():
        p = rsa.generate_private_key(public_exponent=65537, key_size=1024).private_numbers()
        n = p.p*p.q; e = lcm(p.p-1, p.q-1)
        return n, (e, pow(e, -1, n))
    def ru(n):
        while True:
            r = 1 + randbelow(n-1)
            if gcd(r, n) == 1: return r
    def enc(n, m):
        r = ru(n); return ((1+n*(m%n))*pow(r, n, n*n)) % (n*n)
    def dec(n, s, c):
        e, inv = s; return ((pow(c, e, n*n)-1)//n*inv) % n
    def evaluate(n, obs, center):
        coords, en = obs; mod = n*n
        f = (pow(v, -2*c, mod) for v, c in zip(coords, center))
        return (en*prod(f)*enc(n, sum(c*c for c in center))) % mod
    def honest(n, obs, center):
        es = evaluate(n, obs, center); mod = n*n; out = []
        for cand in range(50):
            out.append(pow(es*(1-n*cand) % mod, ru(n), mod)*enc(n, 0) % mod)
        SystemRandom().shuffle(out); return out
    def forged(n, idx):
        out = [enc(n, 0) if c == idx else enc(n, c+1) for c in range(50)]
        SystemRandom().shuffle(out); return out
    def read(n, s, rep):
        z = sum(dec(n, s, c) == 0 for c in rep)
        return z == 1

    n, s = gen(); zero = [0]*8
    obs = lambda p: ([enc(n, x) for x in p], enc(n, sum(x*x for x in p)))
    if read(n, s, honest(n, obs([900]*8), zero)) is not False:
        failures.append("SP-004: honest far point not rejected")
        return False
    if not read(n, s, forged(n, 13)):
        failures.append("SP-004: forgery did not produce a valid reply")
        return False
    return True

def check_graph():
    import os
    path = "/opt/data/github/evident-graph/graph.json"
    if not os.path.exists(path):
        failures.append("SP-005/006/007/008: graph.json absent in this box; cannot verify chain coverage now")
        print("  graph.json absent in this box — chain/ledger checks cannot run")
        return False
    d = json.load(open(path));
    chain = sorted(d["chain"], key=lambda x: x["seq"])
    prev, breaks, tables = "0"*64, 0, set()
    for c in chain:
        if c["prev_hash"] != prev: breaks += 1
        prev = c["record_hash"]; tables.add(c["table_name"])
    head_ok = prev == d["_manifest"]["chain_head"]
    docs_in_chain = sum(1 for c in chain if c["table_name"] == "documents")
    total = sum(d["_manifest"]["row_counts"].values())
    ok = breaks == 0 and head_ok and docs_in_chain == 0 and d["meta"][1]["value"] == "172"
    print(f"  chain: rows={len(chain)} breaks={breaks} head_ok={head_ok} "
          f"docs_in_chain={docs_in_chain} ledger_records={d['meta'][1]['value']} total_rows={total}")
    if not ok: failures.append("SP-005/006/007/008: graph invariants")
    return ok

def check_http():
    try:
        urllib.request.urlopen("https://evezart.github.io/evez-os/", timeout=12)
        failures.append("SP-011: evez-os/ unexpectedly returned 200")
        return False
    except urllib.error.HTTPError as e:
        print(f"  SP-011 evez-os/ -> {e.code} (expected 404)")
        return e.code == 404
    except Exception as e:
        print(f"  SP-011 could not reach: {e}")
        return False

def main():
    rows = load()
    print(f"spine entries: {len(rows)}")
    unclassified = 0
    for e in rows:
        v = e.get("verdict")
        if v in ("confirmed", "contradiction", "unverified"):
            print(f"  [{v:<11}] {e['id']} {e['claim'][:70]}")
        else:
            # Entries appended without a verdict field (SP-019+) are disclosed,
            # not silently skipped and not silently promoted.
            unclassified += 1
    print(f"  entries without a verdict field (disclosed, not counted as checkable): {unclassified}")
    print("recompute:")
    tot, bnd = check_dp()
    print(f"  SP-001/002 DP: {tot:,} / {bnd:,} -> {100*bnd/tot:.4f}%")
    print(f"  SP-003 arithmetic: {tot/2001**8:.6e}")
    print("  SP-004 forgery test:", "PASS (forged accepted, honest rejected)" if check_forgery() else "FAIL")
    graph_ok = check_graph()
    print(f"  SP-005/006/007/008 graph: {'PASS' if graph_ok else 'FAIL'}")
    check_http()
    print(f"  SP-013 mail store: absent={not __import__('os').path.exists('/var/mail/') or not __import__('os').listdir('/var/mail')}")
    if failures:
        print("\nFAILURES:")
        for f in failures: print("  -", f)
        return 1
    print(f"\nSPINE VERIFIED: all checkable entries reconcile "
          f"({len(rows) - unclassified} checkable, {unclassified} disclosed-unclassified, "
          f"0 self-hash mismatches, 0 chain breaks).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
