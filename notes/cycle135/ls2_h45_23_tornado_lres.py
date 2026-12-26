import csv, math
from collections import defaultdict
from datetime import datetime, timedelta
import numpy as np

# LS-2 (Cycle 135): H45.23 — SPC Tornadoes (1950-2024) in 2D (Delta_r_marg, Delta_r_ord) & L-RES Blind Thinning
#   Test whether p*(EF) * N(EF) ≈ const generalizes from earthquakes (H45.19) to atmospheric tornado outbreaks,
#   and decompose intra-day diurnal heating arrow vs multi-day synoptic outbreak arrow.

R_EXP = 2.0 * math.log(2.0) - 1.0

def motif_stats(g):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 10: return None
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
    return {"n3": n3, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "a3": a3, "sinc": sinc, "med_g": float(np.median(g))}

def gap_decomp(g, rng, n_perm=20):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp_sum = 0.0
    for _ in range(n_perm):
        gp = rng.permutation(g)
        rp_sum += float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))) / n_perm
    rho1 = float(np.corrcoef(g[:-1], g[1:])[0, 1])
    return {"n_pairs": len(g)-1, "r_obs": r_obs, "r_gp": rp_sum, "dmarg": rp_sum - R_EXP, "dord": r_obs - rp_sum, "rho1": rho1}

t0 = datetime(1950, 1, 1)
events = [] # (td_days, mag, year, date_str)
daily_counts = defaultdict(int)
daily_ef2 = defaultdict(int)
with open("/workspace/axiom-zero/notes/cycle99/torn.csv") as f:
    reader = csv.DictReader(f)
    for r in reader:
        try:
            dt = datetime.strptime(r["date"] + " " + r["time"], "%Y-%m-%d %H:%M:%S")
            mag = int(r["mag"])
            yr = int(r["yr"])
        except Exception:
            continue
        if mag < 0: continue # -9 = unknown
        td = (dt - t0).total_seconds() / 86400.0
        events.append((td, mag, yr, r["date"]))
        daily_counts[r["date"]] += 1
        if mag >= 2: daily_ef2[r["date"]] += 1

events.sort(key=lambda x: x[0])
print(f"SPC Tornadoes loaded (1950-2024, mag>=0): N={len(events)}")

rng = np.random.default_rng(13503)

# 1. 2D (Delta_r_marg, Delta_r_ord) phase plane (add tiny +-30s jitter to break exact 1-min ties)
print("\n=== LS-2a: SPC Tornadoes in 2D (Delta_r_marg, Delta_r_ord) Phase Plane ===")
for ef_min in [0, 1, 2, 3]:
    ts = np.array([e[0] for e in events if e[1] >= ef_min], dtype=np.float64)
    ts_j = np.sort(ts + rng.uniform(-0.5/1440.0, 0.5/1440.0, size=len(ts)))
    gd = gap_decomp(np.diff(ts_j), rng)
    ms = motif_stats(np.diff(ts_j))
    print(f"  EF>={ef_min} (N={len(ts):5d}) | r_obs={gd['r_obs']:.4f} | d_marg={gd['dmarg']:+.4f} | d_ord={gd['dord']:+.4f} | rho1={gd['rho1']:+.4f} | chi2={ms['chi2']:7.2f} | A3={ms['a3']:.4f} | s_inc={ms['sinc']:+.4f}")

# 2. L-RES Blind Random Thinning across EF>=0, EF>=1, EF>=2, EF>=3
print("\n=== LS-2b: L-RES Blind Thinning A_3(p) Across EF Thresholds ===")
p_grid = [1.0, 0.5, 0.25, 0.1, 0.05, 0.025, 0.01, 0.005, 0.0025, 0.001]
for ef_min in [0, 1, 2, 3]:
    ts = np.array([e[0] for e in events if e[1] >= ef_min], dtype=np.float64)
    N = len(ts)
    print(f"\n--- EF>={ef_min} (N={N}) ---")
    best_a3 = -1.0; best_p = None; best_pN = None
    for p in p_grid:
        if p * N < 60: continue
        reps = 1 if p == 1.0 else (40 if p >= 0.05 else 120)
        a3_list = []; chi2_list = []; sinc_list = []; med_list = []
        for _ in range(reps):
            if p == 1.0:
                sub = ts
            else:
                mask = rng.random(N) < p
                sub = ts[mask]
            if len(sub) < 30: continue
            sub_j = np.sort(sub + rng.uniform(-0.5/1440.0, 0.5/1440.0, size=len(sub)))
            ms = motif_stats(np.diff(sub_j))
            if ms:
                a3_list.append(ms["a3"]); chi2_list.append(ms["chi2"]); sinc_list.append(ms["sinc"]); med_list.append(ms["med_g"])
        ma3 = float(np.mean(a3_list)); mchi2 = float(np.mean(chi2_list)); msinc = float(np.mean(sinc_list)); mmed = float(np.mean(med_list))
        if ma3 > best_a3:
            best_a3 = ma3; best_p = p; best_pN = p * N
        print(f"  p={p:6.4f} | p*N={p*N:7.1f} | med_g={mmed:6.3f}d | mean_chi2={mchi2:7.2f} | mean_A3={ma3:.4f} | mean_s_inc={msinc:+.4f}")
    print(f"  >> PEAK: p*={best_p}, p**N={best_pN:.1f}, A3*={best_a3:.4f}")

# 3. Diurnal vs Multi-Day Synoptic Decomposition: Daily Outbreak Events (>=K tornadoes/day)
print("\n=== LS-2c: Pure Daily Outbreak Events (Zero Diurnal Signal!) ===")
for label, dmap, ks in [("ALL tornadoes/day", daily_counts, [5, 10, 20, 30, 50]), ("EF>=2 tornadoes/day", daily_ef2, [3, 5, 10])]:
    print(f"--- {label} ---")
    for K in ks:
        days = sorted([(datetime.strptime(d, "%Y-%m-%d") - t0).days for d, c in dmap.items() if c >= K])
        if len(days) < 30: continue
        # Jitter +-0.5 day to remove integer-day ties
        chi2s = []; a3s = []; sincs = []
        for _ in range(100):
            dj = np.sort(np.array(days, dtype=np.float64) + rng.uniform(-0.5, 0.5, size=len(days)))
            ms = motif_stats(np.diff(dj))
            if ms: chi2s.append(ms["chi2"]); a3s.append(ms["a3"]); sincs.append(ms["sinc"])
        gd = gap_decomp(np.diff(np.sort(np.array(days, dtype=np.float64) + rng.uniform(-0.5, 0.5, size=len(days)))), rng)
        print(f"  >= {K:2d}/day (N={len(days):4d}) | d_marg={gd['dmarg']:+.4f} d_ord={gd['dord']:+.4f} | mean_chi2={np.mean(chi2s):6.2f} | A3={np.mean(a3s):.4f} | s_inc={np.mean(sincs):+.4f}")
