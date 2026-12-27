import math, numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0
MAXN = 10000001
raw = np.fromfile("/workspace/axiom-zero/notes/cycle137/collatz_1e7.bin", dtype=np.int32)
t_plus    = raw[0*MAXN:1*MAXN]
t_minus   = raw[1*MAXN:2*MAXN]
sig_plus  = raw[2*MAXN:3*MAXN]
sig_minus = raw[3*MAXN:4*MAXN]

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
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return {"N": len(g)+1, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "sinc": sinc,
            "c123": c123, "c321": c321, "c132": c132, "c231": c231, "c213": c213, "c312": c312}

def gap_decomp(g, rng, n_perm=10):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp = np.mean([float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
                  for gp in (rng.permutation(g) for _ in range(n_perm))])
    return r_obs - R_EXP, rp - R_EXP, r_obs - rp

def test_series(label, arr, lo, hi, q=0.98, odd_only=False):
    rng = np.random.default_rng(42)
    idx = np.arange(lo, hi, 2 if odd_only else 1)
    if odd_only and idx[0] % 2 == 0: idx = idx + 1
    y = arr[idx].astype(np.float64)
    x = np.log(idx.astype(np.float64))
    slope, intercept = np.polyfit(x, y, 1)
    yd = y - (slope * x + intercept)
    thr = np.quantile(yd, q)
    exc = idx[yd >= thr]
    g = np.diff(exc)
    if odd_only: g = g // 2
    ms = motif_stats(g)
    dr, dm, do = gap_decomp(g, rng, n_perm=10)
    # Check decile stationarity of exc density
    bins = np.linspace(lo, hi, 6)
    cnts, _ = np.histogram(exc, bins=bins)
    print(f"{label:34s} | N={ms['N']:7d} | dmarg={dm:+.4f} dord={do:+.4f} | chi2={ms['chi2']:7.2f} zm={ms['zm']:+6.2f} zp={ms['zp']:+5.2f} zt={ms['zt']:+5.2f} sinc={ms['sinc']:+.4f} | q5={cnts.tolist()}")
    return exc, g, ms

print("=== F1: COLLATZ 3n+1 vs 3n-1 OUT-OF-SAMPLE & SIGN-REVERSAL ===")
e_p1, g_p1, _ = test_series("3n+1 T [1e4,1e6] full top2%", t_plus, 10000, 1000000, 0.98, False)
e_p2, g_p2, _ = test_series("3n+1 T [1e6,1e7] full top2%", t_plus, 1000000, 10000000, 0.98, False)
e_p3, g_p3, _ = test_series("3n+1 T [1e4,1e6] odd  top2%", t_plus, 10001, 1000000, 0.98, True)
e_p4, g_p4, _ = test_series("3n+1 T [1e6,1e7] odd  top2%", t_plus, 1000001, 10000000, 0.98, True)
e_p5, g_p5, _ = test_series("3n+1 T [1e6,1e7] full top0.5%", t_plus, 1000000, 10000000, 0.995, False)
e_p6, g_p6, _ = test_series("3n+1 T [1e6,1e7] odd  top0.5%", t_plus, 1000001, 10000000, 0.995, True)

print("\n--- 3n-1 SIGN-REVERSAL TEST ---")
e_m1, g_m1, _ = test_series("3n-1 T [1e4,1e6] full top2%", t_minus, 10000, 1000000, 0.98, False)
e_m2, g_m2, _ = test_series("3n-1 T [1e6,1e7] full top2%", t_minus, 1000000, 10000000, 0.98, False)
e_m3, g_m3, _ = test_series("3n-1 T [1e4,1e6] odd  top2%", t_minus, 10001, 1000000, 0.98, True)
e_m4, g_m4, _ = test_series("3n-1 T [1e6,1e7] odd  top2%", t_minus, 1000001, 10000000, 0.98, True)
e_m5, g_m5, _ = test_series("3n-1 T [1e6,1e7] full top0.5%", t_minus, 1000000, 10000000, 0.995, False)
e_m6, g_m6, _ = test_series("3n-1 T [1e6,1e7] odd  top0.5%", t_minus, 1000001, 10000000, 0.995, True)

print("\n--- FIRST-DROP STOPPING TIME sigma(n) (CYCLE-FREE) ---")
test_series("3n+1 sig [1e4,1e6] odd top2%", sig_plus, 10001, 1000000, 0.98, True)
test_series("3n+1 sig [1e6,1e7] odd top2%", sig_plus, 1000001, 10000000, 0.98, True)
test_series("3n-1 sig [1e4,1e6] odd top2%", sig_minus, 10001, 1000000, 0.98, True)
test_series("3n-1 sig [1e6,1e7] odd top2%", sig_minus, 1000001, 10000000, 0.98, True)

print("\n--- MECHANISM: SHORT-GAP ASYMMETRY & COALESCENCE OFFSET (full [1e6,1e7] top2%) ---")
for name, exc, g in [("3n+1 full [1e6,1e7]", e_p2, g_p2), ("3n-1 full [1e6,1e7]", e_m2, g_m2),
                     ("3n+1 odd  [1e6,1e7]", e_p4, g_p4), ("3n-1 odd  [1e6,1e7]", e_m4, g_m4)]:
    g1, g2 = g[:-1], g[1:]
    print(f"\n{name}:")
    for k in [1, 2, 3, 4, 5, 8]:
        n_short_then_long = int(np.sum((g1 == k) & (g2 > k)))
        n_long_then_short = int(np.sum((g1 > k) & (g2 == k)))
        tot = n_short_then_long + n_long_then_short
        z = (n_short_then_long - n_long_then_short) / math.sqrt(tot) if tot > 0 else 0.0
        print(f"  g={k}: (g, >g)={n_short_then_long:6d} vs (>g, g)={n_long_then_short:6d} | z={z:+6.2f}")
    # Also check exc mod 8
    m8 = [int(np.sum(exc % 8 == r)) for r in range(8)]
    print(f"  exc mod 8: {m8}")
