#!/usr/bin/env python3
"""LS-2: Prime gaps vs mod-q prime residues — topological winding current on Z/qZ."""
import math
import numpy as np

def sieve(limit):
    is_prime = np.ones(limit + 1, dtype=bool)
    is_prime[:2] = False
    for p in range(2, int(limit**0.5) + 1):
        if is_prime[p]:
            is_prime[p*p::p] = False
    return np.nonzero(is_prime)[0]

LIMIT = 90_000_000
primes = sieve(LIMIT)
# Drop 2, 3, 5 so all primes are coprime to 10, 12, 30
primes = primes[primes > 5]
N = len(primes)
print(f"Primes (>5) up to {LIMIT:,}: N = {N:,}, max_p = {primes[-1]:,}")

# 1. Prime gaps g_n and detrended g_n / ln(p_n)
gaps = np.diff(primes).astype(np.float64)
det_gaps = gaps / np.log(primes[:-1].astype(np.float64))

for name, arr in [("raw gaps g_n", gaps), ("detrended g_n / ln(p_n)", det_gaps)]:
    d = np.diff(arr)
    n_pos = int(np.sum(d > 0))
    n_neg = int(np.sum(d < 0))
    n_tot = len(d)
    S = (n_pos - n_neg) / (2.0 * n_tot)
    z_S = (n_pos - n_neg) / math.sqrt(n_pos + n_neg)
    # 3-tier cyclic current (tertiles)
    q1, q2 = np.percentile(arr, [33.333, 66.667])
    t = np.where(arr <= q1, 0, np.where(arr <= q2, 1, 2))
    c = np.zeros((3, 3), dtype=np.int64)
    np.add.at(c, (t[:-1], t[1:]), 1)
    cf = int(c[0, 1] + c[1, 2] + c[2, 0])
    cb = int(c[1, 0] + c[2, 1] + c[0, 2])
    J10 = cf - cb
    z_J = J10 / math.sqrt(cf + cb)
    print(f"  {name:24s}: S={S:+.7f} (z={z_S:+.2f}), J10={J10:+d} (z={z_J:+.2f})")

# Check exact symmetry of raw gap pairs (2,4,6,8,10,12,14+)
g_int = np.diff(primes)
vals = [2, 4, 6, 8, 10, 12, 14, 16, 18]
idx_map = {v: i for i, v in enumerate(vals)}
st = np.array([idx_map.get(int(v), len(vals)) for v in g_int], dtype=np.int64)
K = len(vals) + 1
Mg = np.zeros((K, K), dtype=np.int64)
np.add.at(Mg, (st[:-1], st[1:]), 1)
chi2_g = sum((Mg[i, j] - Mg[j, i])**2 / (Mg[i, j] + Mg[j, i]) for i in range(K) for j in range(i+1, K) if Mg[i, j] + Mg[j, i] > 0)
df_g = K * (K - 1) // 2
print(f"  Raw gap pair symmetry (10 bins): chi2={chi2_g:.2f} (df={df_g})")

# 2. Prime residues mod q
def analyze_mod(p_arr, q):
    coprimes = [r for r in range(1, q) if math.gcd(r, q) == 1]
    rmap = {r: i for i, r in enumerate(coprimes)}
    k = len(coprimes)
    res = np.array([rmap[int(x)] for x in (p_arr % q)], dtype=np.int64)
    M = np.zeros((k, k), dtype=np.int64)
    np.add.at(M, (res[:-1], res[1:]), 1)
    tot = float(M.sum())
    kl = 0.0
    chi2 = 0.0
    for i in range(k):
        for j in range(i + 1, k):
            if M[i, j] > 0 and M[j, i] > 0:
                pij, pji = M[i, j] / tot, M[j, i] / tot
                kl += (pij - pji) * math.log(pij / pji)
            s = M[i, j] + M[j, i]
            if s > 0:
                chi2 += (M[i, j] - M[j, i])**2 / s
    return coprimes, M, kl, chi2

print("\n=== PRIME RESIDUES MOD q ===")
for q in [4, 6, 10, 12, 30]:
    cop, M, kl, chi2 = analyze_mod(primes, q)
    print(f"q={q:2d} (phi={len(cop)}): KL_EP = {kl:.8f} nats/step, chi2_sym = {chi2:,.1f} (df={len(cop)*(len(cop)-1)//2})")
    if q == 10:
        print("  q=10 full antisymmetric current J(a->b) = N(a->b) - N(b->a):")
        for i, a in enumerate(cop):
            for j, b in enumerate(cop):
                if j > i:
                    J = int(M[i, j] - M[j, i])
                    s = int(M[i, j] + M[j, i])
                    z = J / math.sqrt(s)
                    print(f"    {a} -> {b}: N_fwd={M[i,j]:,}, N_bwd={M[j,i]:,}, J={J:+,} (z={z:+.2f})")
        # Kirchhoff check
        k_err = [int(M[i, :].sum() - M[:, i].sum()) for i in range(len(cop))]
        print(f"  Kirchhoff node net flow (should be ~0/+-1): {k_err}")

# 3. Scaling of KL_EP(q=10; N) across logarithmic windows (disjoint blocks!)
print("\n=== SCALING OF KL_EP(q=10) ACROSS DISJOINT BLOCKS ===")
edges = [10_000, 30_000, 100_000, 300_000, 1_000_000, 2_500_000, N]
ln_p_list, kl_list = [], []
prev = 0
for e in edges:
    blk = primes[prev:e]
    cop, M, kl, chi2 = analyze_mod(blk, 10)
    mid_lnp = float(np.mean(np.log(blk.astype(np.float64))))
    j37 = int(M[1, 2] - M[2, 1])  # 3 -> 7
    j13 = int(M[0, 1] - M[1, 0])  # 1 -> 3
    j39 = int(M[1, 3] - M[3, 1])  # 3 -> 9
    print(f"  [{prev:7d}:{e:7d}] mean(ln p)={mid_lnp:6.3f} | KL_EP={kl:.8f} | J(1->3)/n={j13/len(blk):+.5f} J(3->7)/n={j37/len(blk):+.5f} J(3->9)/n={j39/len(blk):+.5f}")
    ln_p_list.append(mid_lnp)
    kl_list.append(kl)
    prev = e

slope, intercept = np.polyfit(np.log(ln_p_list), np.log(kl_list), 1)
print(f"Power-law fit log(KL_EP) vs log(ln p): exponent = {slope:.4f} (P-LS2c predicted -2.0)")
