import math, numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0

def motif_stats(g):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 30: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3)))
    c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2)))
    c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3)))
    c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return {"n3": n3, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "a3": a3, "sinc": sinc}

def gap_decomp(g, rng, n_perm=20):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp = np.mean([float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))) for gp in (rng.permutation(g) for _ in range(n_perm))])
    rho1 = float(np.corrcoef(g[:-1], g[1:])[0, 1])
    return {"dmarg": rp - R_EXP, "dord": r_obs - rp, "rho1": rho1}

N = 1000000
T = np.zeros(N + 1, dtype=np.int32)
T[1] = 0
for i in range(2, N + 1):
    if T[i] != 0: continue
    path = []
    x = i
    while x > N or (x != 1 and T[x] == 0):
        path.append(x)
        x = (x >> 1) if (x & 1) == 0 else (3 * x + 1)
    base = int(T[x])
    for step, val in enumerate(reversed(path), 1):
        if val <= N:
            T[val] = base + step

rng = np.random.default_rng(13604)

print("=== LS-2a: Collatz 3n+1 Exceedances {n <= 10^6 : T(n) >= K} in 2+1D ===")
T_sub = T[10000:]
n_sub = np.arange(10000, N + 1)

for pct in [10.0, 2.0, 0.5]:
    K = int(np.percentile(T_sub, 100.0 - pct))
    idx = n_sub[T_sub >= K]
    g = np.diff(idx)
    gd = gap_decomp(g, rng)
    ms_raw = motif_stats(g)
    print(f"  Full n, top {pct:4.1f}% (K={K:3d}, N={len(idx):6d}) | d_marg={gd['dmarg']:+.4f} d_ord={gd['dord']:+.4f} rho1={gd['rho1']:+.4f} | RAW chi2={ms_raw['chi2']:7.2f} zm={ms_raw['zm']:+.2f} zp={ms_raw['zp']:+.2f} zt={ms_raw['zt']:+.2f} s_inc={ms_raw['sinc']:+.4f}")
    for p in [0.5, 0.1, 0.02]:
        if p * len(idx) < 200: continue
        chis, sincs = [], []
        for _ in range(30):
            sub = idx[rng.random(len(idx)) < p]
            if len(sub) < 50: continue
            ms = motif_stats(np.diff(sub))
            if ms: chis.append(ms["chi2"]); sincs.append(ms["sinc"])
        print(f"    L-RES p={p:4.2f} (pN={p*len(idx):7.0f}) | mean_chi2={np.mean(chis):6.2f} | mean_s_inc={np.mean(sincs):+.4f}")

print("\n=== LS-2b: Odd-Only Syracuse Exceedances {odd m in [10^4, 10^6] : T(m) >= K} ===")
odd_mask = (n_sub % 2 == 1)
n_odd = n_sub[odd_mask]
T_odd = T_sub[odd_mask]
for pct in [10.0, 2.0, 0.5]:
    K = int(np.percentile(T_odd, 100.0 - pct))
    idx = n_odd[T_odd >= K] // 2
    g = np.diff(idx)
    gd = gap_decomp(g, rng)
    ms_raw = motif_stats(g)
    print(f"  Odd  m, top {pct:4.1f}% (K={K:3d}, N={len(idx):6d}) | d_marg={gd['dmarg']:+.4f} d_ord={gd['dord']:+.4f} rho1={gd['rho1']:+.4f} | RAW chi2={ms_raw['chi2']:7.2f} zm={ms_raw['zm']:+.2f} zp={ms_raw['zp']:+.2f} zt={ms_raw['zt']:+.2f} s_inc={ms_raw['sinc']:+.4f}")
    for p in [0.5, 0.1]:
        if p * len(idx) < 200: continue
        chis, sincs = [], []
        for _ in range(30):
            sub = idx[rng.random(len(idx)) < p]
            if len(sub) < 50: continue
            ms = motif_stats(np.diff(sub))
            if ms: chis.append(ms["chi2"]); sincs.append(ms["sinc"])
        print(f"    L-RES p={p:4.2f} (pN={p*len(idx):7.0f}) | mean_chi2={np.mean(chis):6.2f} | mean_s_inc={np.mean(sincs):+.4f}")
