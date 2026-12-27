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

def gap_decomp(g, rng, n_perm=25):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp_list = []
    for _ in range(n_perm):
        gp = rng.permutation(g)
        rp_list.append(float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))))
    r_gp = float(np.mean(rp_list))
    rho1 = float(np.corrcoef(g[:-1], g[1:])[0, 1])
    return {"n_pairs": len(g)-1, "r_obs": r_obs, "r_gp": r_gp, "dmarg": r_gp - R_EXP, "dord": r_obs - r_gp, "rho1": rho1}

def report(name, hits, rng):
    if len(hits) < 100:
        print(f"  {name:44s} | only {len(hits)} hits")
        return
    g = np.diff(hits)
    # Add tiny jitter 1e-6 to break integer ties cleanly for motif_stats, and also report raw
    gj = g.astype(np.float64) + rng.uniform(-1e-5, 1e-5, size=len(g))
    gd = gap_decomp(g, rng)
    ms = motif_stats(gj)
    q = "Q1(+,+)" if gd["dmarg"]>0 and gd["dord"]>0 else ("Q2(-,+)" if gd["dmarg"]<0 and gd["dord"]>0 else ("Q3(-,-)" if gd["dmarg"]<0 and gd["dord"]<0 else "Q4(+,-)"))
    print(f"  {name:44s} | N={len(hits):6d} | d_marg={gd['dmarg']:+.4f} d_ord={gd['dord']:+.4f} {q} | rho1={gd['rho1']:+.4f} | chi2={ms['chi2']:7.2f} s_inc={ms['sinc']:+.4f}")

rng = np.random.default_rng(13602)

print("=== F2a: Pomeau-Manneville Intermittency Map: x_{n+1} = (x_n + x_n^z) mod 1 ===")
for z in [1.5, 2.0, 2.5]:
    x = 0.314159265
    hits_turb, hits_exit, hits_entry = [], [], []
    for t in range(800000):
        x = (x + (x ** z)) % 1.0
        if x < 1e-12: x = 0.123456
        if x > 0.7: hits_turb.append(t)
        if 0.05 < x < 0.15: hits_exit.append(t)
        if 0.25 < x < 0.35: hits_entry.append(t)
    report(f"PM z={z} turbulent (x>0.7)", hits_turb, rng)
    report(f"PM z={z} laminar-exit (0.05<x<0.15)", hits_exit, rng)
    report(f"PM z={z} mid-laminar (0.25<x<0.35)", hits_entry, rng)

print("\n=== F2b: Chirikov Standard Map — Target Geometry & Symplectic Reversibility ===")
TWO_PI = 2.0 * math.pi
# Map: p' = (p + K sin(th)) mod 2pi, th' = (th + p') mod 2pi
# Note: time-reversal symmetry of Standard Map is R(th, p) = (-th, p + K sin(th)) or centered around th=0 (mod 2pi) / th=pi
# Symmetric box around (0,0) in (th, p) mod 2pi: |th|_wrap < 0.4, |p|_wrap < 0.4
for K in [1.2, 1.5, 2.0, 5.0]:
    p, th = 0.5, 0.2 # start near chaotic sea around hyperbolic fixed point (0,0)
    h_saddle, h_sea, h_island = [], [], []
    for t in range(1000000):
        p = (p + K * math.sin(th)) % TWO_PI
        th = (th + p) % TWO_PI
        th_c = th if th <= math.pi else th - TWO_PI
        p_c = p if p <= math.pi else p - TWO_PI
        if abs(th_c) < 0.35 and abs(p_c) < 0.35: h_saddle.append(t)
        if 1.2 < th < 1.9 and 1.2 < p < 1.9: h_sea.append(t)
        if abs(th - math.pi) < 0.35 and abs(p_c) < 0.35: h_island.append(t)
    report(f"StdMap K={K} saddle (|th|<0.35,|p|<0.35)", h_saddle, rng)
    report(f"StdMap K={K} sea (1.2<th,p<1.9)", h_sea, rng)
    report(f"StdMap K={K} near (pi,0)", h_island, rng)
