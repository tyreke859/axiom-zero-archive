import math, glob, numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0

def motif_1d(g, seed=139):
    g = np.asarray(g, dtype=np.float64); g = g[g > 0]
    if len(g) < 5: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    rng = np.random.default_rng(seed)
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    pa = 0.0
    for _ in range(15):
        gp = rng.permutation(g)
        pa += float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
    r_gp = pa / 15.0
    return dict(n=len(g), dmarg=r_gp-R_EXP, dord=r_obs-r_gp, chi2=chi2, zm=zm, zp=zp, zt=zt, tie1=float(np.mean(g == 1.0)))

def marked_m1_m2(ts, vs, adj_dt=1.0, q=0.80):
    g = np.diff(ts); dv = np.diff(vs)
    adj = (g == adj_dt)
    n_dec = int(np.sum(dv[adj] < 0)); n_inc = int(np.sum(dv[adj] > 0))
    m2 = (n_dec - n_inc) / math.sqrt(n_dec + n_inc) if (n_dec + n_inc) > 0 else 0.0
    qthr = np.quantile(vs, q)
    na = nb = 0
    for i in range(1, len(ts) - 1):
        if vs[i] >= qthr:
            if g[i] < g[i-1]: na += 1
            elif g[i] > g[i-1]: nb += 1
    m1 = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    return m1, m2

def decluster_peaks(t, v, min_gap):
    out_t, out_v = [], []
    ct, cv = [t[0]], [v[0]]
    for ti, vi in zip(t[1:], v[1:]):
        if ti - ct[-1] <= min_gap:
            ct.append(ti); cv.append(vi)
        else:
            idx = int(np.argmax(cv))
            out_t.append(ct[idx]); out_v.append(cv[idx])
            ct, cv = [ti], [vi]
    idx = int(np.argmax(cv))
    out_t.append(ct[idx]); out_v.append(cv[idx])
    return np.array(out_t), np.array(out_v)

RIVERS = [
    ("08168500", "Guadalupe_TX",    "flashy"),
    ("03451500", "FrenchBroad_NC",  "flashy"),
    ("07289000", "Mississippi_MS",  "continental"),
    ("06934500", "Missouri_MO",     "continental"),
    ("06191500", "Yellowstone_MT",  "snowmelt"),
    ("11264500", "Merced_CA",       "snowmelt"),
]

import datetime
t0 = datetime.date(1930, 1, 1)

print("=== LS-1 (H45.34): USGS River Flood Hydrographs (6 contrasting watersheds) ===")
for site, name, kind in RIVERS:
    path = f"/workspace/axiom-zero/notes/cycle139/usgs/{site}.rdb"
    header = None; q_col = None
    t_days, q_vals = [], []
    with open(path) as f:
        for line in f:
            if line.startswith("#") or not line.strip(): continue
            parts = line.rstrip("\n").split("\t")
            if header is None:
                header = parts
                for idx, h in enumerate(header):
                    if h.endswith("_00060_00003"):
                        q_col = idx; break
                continue
            if parts[0].endswith("s") and parts[1].endswith("s"): continue
            if q_col is None or len(parts) <= q_col: continue
            sv = parts[q_col].strip()
            if not sv: continue
            try:
                val = float(sv)
                if val <= 0: continue
                y, m, d = map(int, parts[2].split("-"))
                t_days.append((datetime.date(y, m, d) - t0).days)
                q_vals.append(val)
            except ValueError:
                continue
    t_days = np.array(t_days, dtype=np.float64); q_vals = np.array(q_vals, dtype=np.float64)
    # Continuous dQ/dt sawtooth on adjacent days
    dt = np.diff(t_days); dq = np.diff(q_vals)
    adj = dt == 1.0; dq = dq[adj]
    n_dn = int(np.sum(dq < 0)); n_up = int(np.sum(dq > 0))
    z_dn = (n_dn - n_up) / math.sqrt(n_dn + n_up)
    q95_abs = np.quantile(np.abs(dq), 0.95)
    bu = int(np.sum(dq >= q95_abs)); bd = int(np.sum(dq <= -q95_abs))
    z_big_up = (bu - bd) / math.sqrt(bu + bd) if (bu + bd) > 0 else 0.0
    print(f"\n[{kind:11s}] {name:16s} (site {site}, N={len(q_vals):5d} d) | cont z_down={z_dn:+6.2f}, big95 z_up={z_big_up:+6.2f}")
    for qtile, lbl in [(0.95, "top5%"), (0.98, "top2%")]:
        thr = np.quantile(q_vals, qtile)
        m = q_vals >= thr
        ts, vs = t_days[m], q_vals[m]
        r = motif_1d(np.diff(ts))
        m1, m2 = marked_m1_m2(ts, vs, adj_dt=1.0)
        # Declustered >= 14d and 30d
        p14t, p14v = decluster_peaks(ts, vs, 14.0)
        r14 = motif_1d(np.diff(p14t))
        m1_14, _ = marked_m1_m2(p14t, p14v, adj_dt=1.0)
        p30t, p30v = decluster_peaks(ts, vs, 30.0)
        r30 = motif_1d(np.diff(p30t))
        m1_30, _ = marked_m1_m2(p30t, p30v, adj_dt=1.0)
        print(f"  {lbl} raw (N={len(ts):4d}, tie1d={r['tie1']:.3f}) | dord={r['dord']:+.4f} chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} | M1={m1:+5.2f} M2_1d={m2:+6.2f}")
        print(f"  {lbl} dec>=14d (N={len(p14t):3d}) chi2={r14['chi2']:5.2f} zm={r14['zm']:+5.2f} M1={m1_14:+5.2f} | dec>=30d (N={len(p30t):3d}) chi2={r30['chi2']:5.2f} zm={r30['zm']:+5.2f} M1={m1_30:+5.2f}")
