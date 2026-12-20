#!/usr/bin/env python3
"""LS-3 (H46.2): Scale-dependent & seasonal time-irreversibility across HadCET, Sunspots, Nino3.4, GISTEMP, SeaIce."""
import csv, math
import numpy as np

rng = np.random.default_rng(123)

def block_boot_lag(x, lag, B=2000, blk=30):
    dx = x[lag:] - x[:-lag]
    nz = dx[dx != 0]
    S_obs = (nz > 0).mean() - 0.5
    # tau_rev on lag increments separated by lag (or 1 step): use consecutive lag-step increments dx[t], dx[t+lag]
    a, b = dx[:-lag], dx[lag:]
    tr_vec = np.sign(a) * b - a * np.sign(b)
    tau_obs = tr_vec.mean()
    # Moving block bootstrap on dx and tr_vec
    n = len(dx)
    b_eff = min(blk, max(2, n // 10))
    nblk = (n + b_eff - 1) // b_eff
    ind_pos = (dx > 0).astype(float)
    ind_nz = (dx != 0).astype(float)
    cs_p = np.concatenate([[0.0], np.cumsum(ind_pos)])
    cs_n = np.concatenate([[0.0], np.cumsum(ind_nz)])
    starts = rng.integers(0, n - b_eff + 1, size=(B, nblk))
    ends = starts + b_eff
    S_b = (cs_p[ends] - cs_p[starts]).sum(axis=1) / np.maximum(1.0, (cs_n[ends] - cs_n[starts]).sum(axis=1)) - 0.5

    nt = len(tr_vec)
    bt = min(blk, max(2, nt // 10))
    nblkt = (nt + bt - 1) // bt
    cs_t = np.concatenate([[0.0], np.cumsum(tr_vec)])
    st = rng.integers(0, nt - bt + 1, size=(B, nblkt))
    T_b = (cs_t[st + bt] - cs_t[st]).sum(axis=1) / (nblkt * bt)
    return S_obs, S_b.std(), S_obs / S_b.std(), tau_obs, T_b.std(), tau_obs / T_b.std(), len(dx)

print("=== P3a: HadCET Daily (1772-2026) Lag Spectrum & Seasonal Split ===")
dates, vals, months = [], [], []
with open("/workspace/axiom-zero/notes/cycle62/cet_daily.txt") as f:
    for line in f:
        parts = line.strip().split()
        if len(parts) == 2 and '-' in parts[0]:
            try:
                v = float(parts[1])
                if v > -90:
                    dates.append(parts[0]); vals.append(v); months.append(int(parts[0][5:7]))
            except: pass
vals = np.array(vals)
months = np.array(months)
doy = np.array([d[5:] for d in dates])
anom = vals.copy()
for k in np.unique(doy):
    m = (doy == k)
    anom[m] -= vals[m].mean()
t_idx = np.arange(len(anom), dtype=float)
sl, ic = np.polyfit(t_idx, anom, 1)
anom -= (sl * t_idx + ic)

print("  Lag spectrum (deseasonalized + detrended, blk=30d):")
for lag in [1, 2, 3, 5, 7, 10, 14, 21, 30, 60]:
    S, seS, zS, tr, seT, zT, n = block_boot_lag(anom, lag, B=2000, blk=max(30, lag*2))
    print(f"    lag={lag:2d}d: S_inc={S:+.5f}+/-{seS:.5f} (z={zS:+.2f}) | tau_rev={tr:+.5f}+/-{seT:.5f} (z={zT:+.2f})")

print("\n  Seasonal split at lag=1d (deseasonalized + detrended):")
dx1 = np.diff(anom)
m1 = months[:-1]
seasons = {"DJF": [12, 1, 2], "MAM": [3, 4, 5], "JJA": [6, 7, 8], "SON": [9, 10, 11]}
seas_res = {}
for sname, ms in seasons.items():
    mask = np.isin(m1, ms)
    dxs = dx1[mask]
    # Bootstrap by year blocks (approx 90 days/yr -> blk=30 inside season)
    nz = dxs[dxs != 0]
    S_obs = (nz > 0).mean() - 0.5
    n = len(dxs); blk = 30; nblk = (n + blk - 1) // blk
    cs_p = np.concatenate([[0.0], np.cumsum((dxs > 0).astype(float))])
    cs_n = np.concatenate([[0.0], np.cumsum((dxs != 0).astype(float))])
    st = rng.integers(0, n - blk + 1, size=(2000, nblk))
    S_b = (cs_p[st + blk] - cs_p[st]).sum(axis=1) / (cs_n[st + blk] - cs_n[st]).sum(axis=1) - 0.5
    seS = S_b.std()
    seas_res[sname] = (S_obs, seS)
    print(f"    {sname} (N={len(dxs):5d}): S_inc={S_obs:+.5f} +/- {seS:.5f} (z={S_obs/seS:+.2f}) | mean+={dxs[dxs>0].mean():+.3f} mean-={dxs[dxs<0].mean():+.3f} skew={np.mean(((dxs-dxs.mean())/dxs.std())**3):+.4f}")

d_djf_jja = seas_res["DJF"][0] - seas_res["JJA"][0]
se_diff = math.sqrt(seas_res["DJF"][1]**2 + seas_res["JJA"][1]**2)
from scipy import stats as spstats
p_diff = 2 * spstats.norm.sf(abs(d_djf_jja / se_diff))
print(f"  DJF - JJA contrast: Delta S_inc = {d_djf_jja:+.5f} +/- {se_diff:.5f} (z={d_djf_jja/se_diff:+.2f}, p={p_diff:.4e})")

# Also check century split of HadCET (1772-1899 vs 1900-2026) as robustness!
yrs = np.array([int(d[:4]) for d in dates[:-1]])
for lbl, m in [("1772-1899", yrs < 1900), ("1900-2026", yrs >= 1900)]:
    dxs = dx1[m]
    S_obs = (dxs[dxs != 0] > 0).mean() - 0.5
    n = len(dxs); blk = 30; nblk = (n + blk - 1) // blk
    cs_p = np.concatenate([[0.0], np.cumsum((dxs > 0).astype(float))])
    cs_n = np.concatenate([[0.0], np.cumsum((dxs != 0).astype(float))])
    st = rng.integers(0, n - blk + 1, size=(2000, nblk))
    S_b = (cs_p[st + blk] - cs_p[st]).sum(axis=1) / (cs_n[st + blk] - cs_n[st]).sum(axis=1) - 0.5
    print(f"  Century check {lbl} (N={len(dxs)}): S_inc={S_obs:+.5f} +/- {S_b.std():.5f} (z={S_obs/S_b.std():+.2f})")

print("\n=== P3b: MONTHLY GEOPHYSICAL OSCILLATORS (Sunspots, Nino3.4, GISTEMP, SeaIce) ===")
# 1. SILSO Monthly Sunspots (1749-2026)
sn_m = []
with open("/workspace/axiom-zero/notes/cycle82/SN_m_tot_V2.0_fetched20261206.csv") as f:
    for l in f:
        p = l.split(';')
        s = float(p[3])
        if s >= 0: sn_m.append(s)
sn_m = np.array(sn_m)
print(f"  SILSO Monthly Sunspots (N={len(sn_m)} months):")
for lag in [1, 3, 6, 12, 24, 36]:
    S, seS, zS, tr, seT, zT, n = block_boot_lag(sn_m, lag, B=2000, blk=36)
    print(f"    lag={lag:2d}m: S_inc={S:+.5f}+/-{seS:.5f} (z={zS:+.2f}) | tau_rev={tr:+.3f}+/-{seT:.3f} (z={zT:+.2f})")

# 2. Nino 3.4 Monthly (deseasonalized)
nino_m, nino_mo = [], []
with open("/workspace/axiom-zero/notes/cycle47/nino.txt") as f:
    for l in f.read().splitlines()[1:]:
        p = l.split()
        if len(p) >= 10:
            nino_mo.append(int(p[1])); nino_m.append(float(p[9]))
nino_m = np.array(nino_m); nino_mo = np.array(nino_mo)
for m in range(1, 13):
    nino_m[nino_mo == m] -= nino_m[nino_mo == m].mean()
print(f"\n  Nino 3.4 Monthly Anomaly (N={len(nino_m)} months):")
for lag in [1, 3, 6, 9, 12, 18]:
    S, seS, zS, tr, seT, zT, n = block_boot_lag(nino_m, lag, B=2000, blk=24)
    print(f"    lag={lag:2d}m: S_inc={S:+.5f}+/-{seS:.5f} (z={zS:+.2f}) | tau_rev={tr:+.4f}+/-{seT:.4f} (z={zT:+.2f})")

# 3. GISTEMP Monthly (detrended)
gis_m = []
with open("/workspace/axiom-zero/notes/cycle81/gis.txt") as f:
    for l in f.read().splitlines()[2:]:
        p = l.split(',')
        if p[0].isdigit():
            for c in p[1:13]:
                if '*' not in c:
                    gis_m.append(float(c))
gis_m = np.array(gis_m)
t_g = np.arange(len(gis_m), dtype=float)
sl, ic = np.polyfit(t_g, gis_m, 1)
gis_d = gis_m - (sl * t_g + ic)
print(f"\n  GISTEMP Monthly Detrended (N={len(gis_d)} months):")
for lag in [1, 3, 6, 12]:
    S, seS, zS, tr, seT, zT, n = block_boot_lag(gis_d, lag, B=2000, blk=24)
    print(f"    lag={lag:2d}m: S_inc={S:+.5f}+/-{seS:.5f} (z={zS:+.2f}) | tau_rev={tr:+.5f}+/-{seT:.5f} (z={zT:+.2f})")

# 4. Arctic Sea Ice September Annual (detrended)
si = []
with open("/workspace/axiom-zero/notes/cycle51/N_09_v4.0.csv") as f:
    for r in csv.reader(f):
        try:
            e = float(r[4])
            if e > 0: si.append(e)
        except: pass
si = np.array(si)
t_s = np.arange(len(si), dtype=float)
sl, ic = np.polyfit(t_s, si, 1)
si_d = si - (sl * t_s + ic)
S, seS, zS, tr, seT, zT, n = block_boot_lag(si_d, 1, B=2000, blk=5)
print(f"\n  Arctic Sea Ice Sep Annual Detrended (N={len(si_d)} yrs):")
print(f"    lag= 1y: S_inc={S:+.5f}+/-{seS:.5f} (z={zS:+.2f}) | tau_rev={tr:+.4f}+/-{seT:.4f} (z={zT:+.2f})")
