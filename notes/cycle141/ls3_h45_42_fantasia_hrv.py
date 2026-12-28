#!/usr/bin/env python3
import math
import numpy as np

def rankdata(a):
    a = np.asarray(a, dtype=float)
    n = len(a)
    order = np.argsort(a, kind="mergesort")
    ranks = np.empty(n, dtype=float)
    s = a[order]
    i = 0
    while i < n:
        j = i
        while j + 1 < n and s[j + 1] == s[i]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        ranks[order[i:j + 1]] = avg
        i = j + 1
    return ranks

def pearsonr(x, y):
    x = np.asarray(x, dtype=float); y = np.asarray(y, dtype=float)
    x = x - np.mean(x); y = y - np.mean(y)
    den = math.sqrt(float(np.sum(x*x) * np.sum(y*y)))
    if den == 0: return 0.0, 1.0
    r = float(np.sum(x*y) / den)
    n = len(x)
    if n <= 2 or abs(r) >= 1.0: return r, 0.0
    t = r * math.sqrt((n - 2) / (1 - r*r))
    # normal approx for large n (or erfc)
    p = math.erfc(abs(t) / math.sqrt(2.0))
    return r, p

def spearmanr(x, y):
    return pearsonr(rankdata(x), rankdata(y))

def mannwhitneyu_greater(x, y):
    u = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in x for b in y)
    # exact permutation p-value for small n
    import itertools
    pool = list(x) + list(y)
    nx = len(x)
    ge = 0; tot = 0
    for comb in itertools.combinations(range(len(pool)), nx):
        tot += 1
        s_x = [pool[i] for i in comb]
        cset = set(comb)
        s_y = [pool[i] for i in range(len(pool)) if i not in cset]
        u2 = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in s_x for b in s_y)
        if u2 >= u - 1e-12: ge += 1
    return u, ge / tot


SUBJS = ["Y1", "Y2", "Y3", "Y4", "Y5", "O1", "O2", "O3", "O4", "O5"]

def decluster_idx(vals, thr, high=True, win=10):
    # Greedy peak/trough declustering with minimum separation win beats
    cand = np.where(vals >= thr)[0] if high else np.where(vals <= thr)[0]
    if len(cand) == 0:
        return np.array([], dtype=int)
    # sort candidates by extremeness
    order = np.argsort(-vals[cand]) if high else np.argsort(vals[cand])
    chosen = []
    taken = np.zeros(len(vals), dtype=bool)
    for idx in cand[order]:
        lo = max(0, idx - win)
        hi = min(len(vals), idx + win + 1)
        if not np.any(taken[lo:hi]):
            chosen.append(idx)
            taken[lo:hi] = True
    return np.sort(np.array(chosen, dtype=int))

def tail_metrics(rr, idx):
    # Point process of exceedance indices -> gaps da, db
    if len(idx) < 10:
        return None
    da = np.diff(idx)[:-1].astype(float)
    db = np.diff(idx)[1:].astype(float)
    m = rr[idx[1:-1]]
    neq = da != db
    n = int(np.sum(neq))
    k_gt = int(np.sum(da[neq] > db[neq]))  # M1 = z(da > db)
    m1 = (k_gt - 0.5*n) / math.sqrt(0.25*n) if n > 0 else 0.0
    # M2: step-1 asymmetry around event (rr[i] - rr[i-1] vs rr[i+1] - rr[i])
    valid = idx[(idx >= 1) & (idx < len(rr) - 1)]
    r_bef = rr[valid] - rr[valid - 1]
    r_aft = rr[valid + 1] - rr[valid]
    # For high tail: fast rise means r_bef > |r_aft| -> |r_bef| > |r_aft| -> M2 > 0
    # Let's use exact E177/E178 M2: z(|rr[i]-rr[i-1]| > |rr[i+1]-rr[i]|)
    ab = np.abs(r_bef); aa = np.abs(r_aft)
    neq2 = ab != aa
    n2 = int(np.sum(neq2))
    m2 = (int(np.sum(ab[neq2] > aa[neq2])) - 0.5*n2) / math.sqrt(0.25*n2) if n2 > 0 else 0.0
    # (rho_bef, rho_aft)
    rb, _ = spearmanr(m, da)
    ra, _ = spearmanr(m, db)
    lrat = np.log(db / da)
    z_rat = np.mean(lrat) / (np.std(lrat, ddof=1) / math.sqrt(len(lrat))) if len(lrat) > 2 else 0.0
    return dict(n=len(idx), m1=m1, m2=m2, rb=rb, ra=ra, z_rat=z_rat)

def unmarked_3gap_chi2(rr):
    # 3 consecutive RR intervals (g1, g2, g3) -> 6 rank permutations
    g1, g2, g3 = rr[:-2], rr[1:-1], rr[2:]
    # strictly distinct triples
    ok = (g1 != g2) & (g2 != g3) & (g1 != g3)
    g1, g2, g3 = g1[ok], g2[ok], g3[ok]
    # 6 perms: 0:1<2<3, 1:1<3<2, 2:2<1<3, 3:2<3<1, 4:3<1<2, 5:3<2<1
    # Reversal pairs: (0,5), (1,3), (2,4)
    c0 = np.sum((g1 < g2) & (g2 < g3))
    c5 = np.sum((g3 < g2) & (g2 < g1))
    c1 = np.sum((g1 < g3) & (g3 < g2))
    c3 = np.sum((g2 < g3) & (g3 < g1))
    c2 = np.sum((g2 < g1) & (g1 < g3))
    c4 = np.sum((g3 < g1) & (g1 < g2))
    chi2 = 0.0
    for a, b in [(c0, c5), (c1, c4), (c2, c3)]:
        if a + b > 0:
            chi2 += (a - b)**2 / (a + b)
    return chi2, int(np.sum(ok))

print(f"{'Subj':4s} {'N':5s} {'Rem':3s} {'meanRR':6s} {'z_dn':7s} {'z_dn05':7s} {'3g_chi2':8s} | {'RAW_HI M1/M2':13s} {'DEC10_HI M1/rb/ra':18s} | {'RAW_LO M1/M2':13s} {'DEC10_LO M1/rb/ra':18s}")
print("-" * 125)

y_zdn, o_zdn = [], []
for s in SUBJS:
    raw = np.loadtxt(f"/workspace/axiom-zero/notes/cycle141/data/fantasia_{s}.txt")
    clean = raw[(raw >= 0.3) & (raw <= 2.0)]
    rem = len(raw) - len(clean)
    d = np.diff(clean)
    neq = d != 0
    k_dn = int(np.sum(d[neq] < 0))
    n_neq = int(np.sum(neq))
    z_dn = (k_dn - 0.5*n_neq) / math.sqrt(0.25*n_neq)
    # large step >= 0.05s
    d05 = d[np.abs(d) >= 0.05]
    z_dn05 = (int(np.sum(d05 < 0)) - 0.5*len(d05)) / math.sqrt(0.25*len(d05)) if len(d05) > 5 else 0.0
    chi2, n3 = unmarked_3gap_chi2(clean)

    q90, q10 = np.quantile(clean, 0.90), np.quantile(clean, 0.10)
    raw_hi = tail_metrics(clean, np.where(clean >= q90)[0])
    raw_lo = tail_metrics(clean, np.where(clean <= q10)[0])
    dec_hi = tail_metrics(clean, decluster_idx(clean, q90, True, 10))
    dec_lo = tail_metrics(clean, decluster_idx(clean, q10, False, 10))

    if s.startswith("Y"): y_zdn.append(abs(z_dn))
    else: o_zdn.append(abs(z_dn))

    def fmt_raw(m): return f"{m['m1']:+5.2f}/{m['m2']:+5.2f}" if m else "NA"
    def fmt_dec(m): return f"{m['m1']:+5.2f}/{m['rb']:+.2f}/{m['ra']:+.2f}" if m else "NA"
    print(f"{s:4s} {len(clean):5d} {rem:3d} {np.mean(clean):6.3f} {z_dn:+7.2f} {z_dn05:+7.2f} {chi2:8.2f} | {fmt_raw(raw_hi):13s} {fmt_dec(dec_hi):18s} | {fmt_raw(raw_lo):13s} {fmt_dec(dec_lo):18s}")

print(f"\nYoung mean |z_dn| = {np.mean(y_zdn):.2f} (indiv: {[round(x,2) for x in y_zdn]})")
print(f"Old   mean |z_dn| = {np.mean(o_zdn):.2f} (indiv: {[round(x,2) for x in o_zdn]})")
u_stat, p_u = mannwhitneyu_greater(y_zdn, o_zdn)
print(f"Mann-Whitney Young > Old |z_dn|: U={u_stat:.1f}, p={p_u:.4f}")
