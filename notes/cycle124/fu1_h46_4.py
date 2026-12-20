#!/usr/bin/env python3
"""FU-1 (H46.4 SURVIVOR full follow-up): HadCET mean/max/min vs Stockholm daily (1756-2020)."""
import csv, math
import numpy as np

rng = np.random.default_rng(124)

def load_hadcet(path):
    dates, vals = [], []
    with open(path) as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2 and '-' in parts[0]:
                try:
                    v = float(parts[1])
                    if v > -90:
                        dates.append(parts[0]); vals.append(v)
                except: pass
    return np.array(dates), np.array(vals)

def load_stockholm(path):
    dates, raw, homo, adj = [], [], [], []
    with open(path) as f:
        r = csv.DictReader(f)
        for row in r:
            try:
                v_r = float(row["raw"])
                v_h = float(row["homo"])
                v_a = float(row["adjust"])
                if math.isnan(v_h): continue
                dates.append(row["date"]); raw.append(v_r); homo.append(v_h); adj.append(v_a)
            except: pass
    return np.array(dates), np.array(raw), np.array(homo), np.array(adj)

def anom_yrdet(dates, vals):
    yrs = np.array([int(d[:4]) for d in dates])
    doy = np.array([d[5:] for d in dates])
    a = vals.copy()
    for k in np.unique(doy):
        m = (doy == k)
        a[m] -= vals[m].mean()
    ay = a.copy()
    for y in np.unique(yrs):
        m = (yrs == y)
        ay[m] -= a[m].mean()
    return yrs, ay

def stats_block(x, B=2000, blk=30):
    dx = np.diff(x)
    nz = dx[dx != 0]
    S = (nz > 0).mean() - 0.5
    tr_vec = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
    tau = tr_vec.mean()
    # Moving block bootstrap
    n = len(dx)
    b = min(blk, max(2, n // 10))
    nblk = (n + b - 1) // b
    cp = np.concatenate([[0.0], np.cumsum((dx > 0).astype(float))])
    cn = np.concatenate([[0.0], np.cumsum((dx != 0).astype(float))])
    st = rng.integers(0, n - b + 1, size=(B, nblk))
    Sb = (cp[st + b] - cp[st]).sum(axis=1) / np.maximum(1.0, (cn[st + b] - cn[st]).sum(axis=1)) - 0.5

    nt = len(tr_vec)
    bt = min(blk, max(2, nt // 10))
    nblkt = (nt + bt - 1) // bt
    ct = np.concatenate([[0.0], np.cumsum(tr_vec)])
    st2 = rng.integers(0, nt - bt + 1, size=(B, nblkt))
    Tb = (ct[st2 + bt] - ct[st2]).sum(axis=1) / (nblkt * bt)
    return S, Sb.std(), S / Sb.std(), tau, Tb.std(), tau / Tb.std(), len(dx), (dx == 0).mean()

def report_splits(name, dates, vals, epochs):
    yrs, ay = anom_yrdet(dates, vals)
    print(f"\n=== {name} ({yrs[0]}-{yrs[-1]}, N={len(vals)}) ===")
    for y0, y1 in epochs:
        m = (yrs >= y0) & (yrs <= y1)
        if m.sum() < 100: continue
        S, seS, zS, tau, seT, zT, n, tie = stats_block(ay[m])
        print(f"  {y0}-{y1} (N={n:5d}): S_inc={S:+.5f}+/-{seS:.5f} (z={zS:+5.2f}) | tau_rev={tau:+.5f}+/-{seT:.5f} (z={zT:+5.2f}) | sd(dx)={np.diff(ay[m]).std():.3f}")
    # Pre-1920 vs 1920+
    m1 = (yrs >= max(1772, yrs[0])) & (yrs <= 1919)
    m2 = (yrs >= 1920)
    if m1.sum() > 500 and m2.sum() > 500:
        S1, se1, z1, t1, st1, zt1, n1, _ = stats_block(ay[m1])
        S2, se2, z2, t2, st2, zt2, n2, _ = stats_block(ay[m2])
        dS = S2 - S1
        sed = math.sqrt(se1**2 + se2**2)
        dT = t2 - t1
        sedT = math.sqrt(st1**2 + st2**2)
        print(f"  >> SPLIT {yrs[m1][0]}-1919 vs 1920-{yrs[m2][-1]}:")
        print(f"     S_inc: {S1:+.5f} (z={z1:+.2f}) -> {S2:+.5f} (z={z2:+.2f}) | Delta={dS:+.5f}+/-{sed:.5f} (z={dS/sed:+.2f})")
        print(f"     tau:   {t1:+.5f} (z={zt1:+.2f}) -> {t2:+.5f} (z={zt2:+.2f}) | Delta={dT:+.5f}+/-{sedT:.5f} (z={dT/sedT:+.2f})")

# 1. Load datasets
d_mean, v_mean = load_hadcet("/workspace/axiom-zero/notes/cycle124/hadcet_mean.txt")
d_max, v_max = load_hadcet("/workspace/axiom-zero/notes/cycle124/hadcet_max.txt")
d_min, v_min = load_hadcet("/workspace/axiom-zero/notes/cycle124/hadcet_min.txt")
d_st, v_st_raw, v_st_homo, v_st_adj = load_stockholm("/workspace/axiom-zero/notes/cycle124/stockholm_daily.csv")

epochs_long = [(1756, 1813), (1814, 1852), (1853, 1877), (1878, 1919), (1920, 1949), (1950, 1989), (1990, 2026)]
epochs_1878 = [(1878, 1899), (1900, 1919), (1920, 1939), (1940, 1959), (1960, 1979), (1980, 1999), (2000, 2026)]

report_splits("HadCET MEAN (v2.1 live)", d_mean, v_mean, epochs_long)
report_splits("HadCET MAX  (1878+)", d_max, v_max, epochs_1878)
report_splits("HadCET MIN  (1878+)", d_min, v_min, epochs_1878)

# Align max & min
common = np.intersect1d(d_max, d_min)
idx_max = np.searchsorted(d_max, common)
idx_min = np.searchsorted(d_min, common)
idx_mn = np.searchsorted(d_mean, common)
v_mid = 0.5 * (v_max[idx_max] + v_min[idx_min])
v_dtr = v_max[idx_max] - v_min[idx_min]
diff_mean_mid = v_mean[idx_mn] - v_mid
yrs_c = np.array([int(d[:4]) for d in common])
print("\n=== HadCET MEAN vs 0.5*(MAX+MIN) CONSISTENCY ===")
for y0, y1 in [(1878, 1919), (1920, 1958), (1959, 1973), (1974, 2026)]:
    m = (yrs_c >= y0) & (yrs_c <= y1)
    dmm = diff_mean_mid[m]
    print(f"  {y0}-{y1}: mean(mean - mid)={dmm.mean():+.4f}, sd={dmm.std():.4f}, max|diff|={np.abs(dmm).max():.2f}")

report_splits("HadCET 0.5*(MAX+MIN)", common, v_mid, epochs_1878)
report_splits("HadCET DTR (MAX-MIN)", common, v_dtr, epochs_1878)

report_splits("Stockholm HOMO (1756+)", d_st, v_st_homo, epochs_long)
report_splits("Stockholm RAW  (1756+)", d_st, v_st_raw, epochs_long)
report_splits("Stockholm ADJ  (1756+)", d_st, v_st_adj, epochs_long)

# Exact changepoint scan (max-z split year) for HadCET mean (1772-2026), HadCET max/min (1878-2026), Stockholm homo (1756-2020)
print("\n=== CHANGEPOINT SCAN (max |z| split year on S_inc) ===")
def scan_cp(name, dates, vals, y_min, y_max):
    yrs, ay = anom_yrdet(dates, vals)
    dx = np.diff(ay)
    y_dx = yrs[:-1]
    nz = (dx != 0)
    pos = (dx > 0)
    best = (0, 0, 0, 0, 0)
    for y in range(y_min, y_max + 1):
        m1 = nz & (y_dx < y)
        m2 = nz & (y_dx >= y)
        n1, n2 = m1.sum(), m2.sum()
        if n1 < 1500 or n2 < 1500: continue
        s1 = pos[m1].mean() - 0.5
        s2 = pos[m2].mean() - 0.5
        se = 0.5 * math.sqrt(1.0/n1 + 1.0/n2)
        z = (s2 - s1) / se
        if abs(z) > abs(best[0]):
            best = (z, y, s1, s2, s2 - s1)
    print(f"  {name:24s}: best split={best[1]} | S_pre={best[2]:+.5f}, S_post={best[3]:+.5f}, Delta={best[4]:+.5f} (naive z={best[0]:+.2f})")

scan_cp("HadCET MEAN (1772-2026)", d_mean, v_mean, 1800, 2000)
scan_cp("HadCET MEAN (1878-2026)", d_mean[d_mean >= '1878'], v_mean[d_mean >= '1878'], 1890, 2010)
scan_cp("HadCET MAX  (1878-2026)", d_max, v_max, 1890, 2010)
scan_cp("HadCET MIN  (1878-2026)", d_min, v_min, 1890, 2010)
scan_cp("Stockholm HOMO (1756+)", d_st, v_st_homo, 1800, 2000)
scan_cp("Stockholm RAW  (1756+)", d_st, v_st_raw, 1800, 2000)
