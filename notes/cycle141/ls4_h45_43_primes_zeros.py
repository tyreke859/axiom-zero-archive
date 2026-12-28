#!/usr/bin/env python3
import gzip, math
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
        ranks[order[i:j + 1]] = 0.5 * (i + j) + 1.0
        i = j + 1
    return ranks

def pearsonr(x, y):
    x = np.asarray(x, dtype=float); y = np.asarray(y, dtype=float)
    x = x - np.mean(x); y = y - np.mean(y)
    den = math.sqrt(float(np.sum(x*x) * np.sum(y*y)))
    if den == 0: return 0.0, 1.0
    r = float(np.sum(x*y) / den)
    t = r * math.sqrt((len(x) - 2) / max(1e-15, 1 - r*r))
    return r, math.erfc(abs(t) / math.sqrt(2.0))

def spearmanr(x, y):
    return pearsonr(rankdata(x), rankdata(y))

def unmarked_3gap_chi2(g):
    g1, g2, g3 = g[:-2], g[1:-1], g[2:]
    ok = (g1 != g2) & (g2 != g3) & (g1 != g3)
    g1, g2, g3 = g1[ok], g2[ok], g3[ok]
    c0 = np.sum((g1 < g2) & (g2 < g3)); c5 = np.sum((g3 < g2) & (g2 < g1))
    c1 = np.sum((g1 < g3) & (g3 < g2)); c3 = np.sum((g2 < g3) & (g3 < g1))
    c2 = np.sum((g2 < g1) & (g1 < g3)); c4 = np.sum((g3 < g1) & (g1 < g2))
    chi2 = sum((a - b)**2 / (a + b) for a, b in [(c0, c5), (c1, c4), (c2, c3)] if a + b > 0)
    return float(chi2), int(np.sum(ok))

def gap_taxonomy(gaps, label=""):
    # Treat each gap g[i] as a marked event flanked by da = g[i-1], db = g[i+1]
    da = gaps[:-2].astype(float)
    m  = gaps[1:-1].astype(float)
    db = gaps[2:].astype(float)
    # Unmarked baseline da < db
    neq = da != db
    p_less = float(np.mean(da[neq] < db[neq]))
    z_unm = (int(np.sum(da[neq] < db[neq])) - 0.5*int(np.sum(neq))) / math.sqrt(0.25*int(np.sum(neq)))
    chi2, n3 = unmarked_3gap_chi2(gaps)
    rb, pb = spearmanr(m, da)
    ra, pa = spearmanr(m, db)
    # Large gaps >= q80
    q80 = np.quantile(m, 0.80)
    mask = m >= q80
    neq_m = mask & neq
    nm = int(np.sum(neq_m))
    k_gt = int(np.sum(da[neq_m] > db[neq_m]))
    m1_unc = (k_gt - 0.5*nm) / math.sqrt(0.25*nm)
    # Centered M1 against p0 = P(da > db)
    p0_gt = float(np.mean(da[neq] > db[neq]))
    m1_c = (k_gt - nm * p0_gt) / math.sqrt(nm * p0_gt * (1 - p0_gt))
    lrat = np.log(db / da)
    lrat_c = lrat - np.mean(lrat)
    z_rat = float(np.mean(lrat_c[mask]) / (np.std(lrat_c[mask], ddof=1) / math.sqrt(np.sum(mask))))
    print(f"=== {label} (N_gaps={len(gaps)}) ===")
    print(f"  Unmarked: P(da<db)={p_less:.5f} (z={z_unm:+.2f}), 3-gap chi2={chi2:.2f} (n3={n3})")
    print(f"  2D (rho_bef, rho_aft): rho_bef={rb:+.4f} (p={pb:.2e}), rho_aft={ra:+.4f} (p={pa:.2e}), diff={rb-ra:+.4f}")
    print(f"  Large (>=q80, n={nm}): uncentered M1={m1_unc:+.2f}, centered M1_c={m1_c:+.2f}, centered z_rat={z_rat:+.2f}")

# 1. Sieve first 500,000 primes (500,000th prime is 7,368,787)
LIMIT = 7_400_000
sieve = np.ones(LIMIT + 1, dtype=bool)
sieve[:2] = False
for i in range(2, int(LIMIT**0.5) + 1):
    if sieve[i]:
        sieve[i*i::i] = False
primes = np.where(sieve)[0][:500_000]
print(f"Generated {len(primes)} primes, max={primes[-1]}")

# Cross-symbol Z_lag on primes mod 6 ({1, 5}, skipping 2,3) and mod 10 ({1,3,7,9}, skipping 2,5)
def prime_zlag(p_arr, residues, mod_q):
    print(f"\n--- Primes mod {mod_q} cross-symbol Z_lag (index-space & value-space) ---")
    # Single-residue 3-gap reversibility
    for r in residues:
        pr = p_arr[p_arr % mod_q == r]
        c2, n3 = unmarked_3gap_chi2(np.diff(pr))
        print(f"  Single residue p == {r} (mod {mod_q}): N={len(pr)}, 3-gap chi2={c2:.2f}")
    # Value-space nearest neighbor distance d_next(B) vs d_prev(B)
    pos = {r: p_arr[p_arr % mod_q == r] for r in residues}
    for i, a in enumerate(residues):
        for b in residues[i+1:]:
            pa, pb = pos[a], pos[b]
            idx = np.searchsorted(pb, pa)
            valid = (idx > 0) & (idx < len(pb))
            pav = pa[valid]; iv = idx[valid]
            dp = pav - pb[iv - 1]; dn = pb[iv] - pav
            neq = dn != dp
            kf = int(np.sum(dn[neq] < dp[neq])); nt = int(np.sum(neq))
            z_val = (kf - 0.5*nt) / math.sqrt(0.25*nt)
            print(f"  Pair ({a}, {b}) mod {mod_q}: p_fwd={kf/nt:.4f}, Z_lag(val)={z_val:+8.2f} (n={nt})")

prime_zlag(primes[primes > 3], [1, 5], 6)
prime_zlag(primes[primes > 5], [1, 3, 7, 9], 10)

# Prime gaps taxonomy (skip first 100 primes to avoid tiny-n edge)
pgaps = np.diff(primes[100:])
gap_taxonomy(pgaps, "PRIME GAPS (p_101 .. p_500000)")
# Also detrended prime gaps g_n / ln(p_n)
pgaps_det = pgaps / np.log(primes[100:-1].astype(float))
gap_taxonomy(pgaps_det, "DETRENDED PRIME GAPS g_n / ln(p_n)")

# 2. Riemann Zeros (zeros6.gz)
with gzip.open("/workspace/axiom-zero/notes/cycle72/zeros6.gz", "rt") as f:
    z_vals = np.array([float(line.strip()) for line in f if line.strip()])
print(f"\nLoaded {len(z_vals)} Riemann zeros from zeros6.gz (range {z_vals[0]:.2f} .. {z_vals[-1]:.2f})")
# Unfold: N_smooth(t) = (t / 2pi) * log(t / (2pi e))
u_vals = (z_vals / (2 * math.pi)) * np.log(z_vals / (2 * math.pi * math.e))
z_gaps = np.diff(u_vals)
gap_taxonomy(z_gaps, "RIEMANN ZEROS (unfolded zeros6.gz)")
