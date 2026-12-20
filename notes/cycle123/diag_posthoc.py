#!/usr/bin/env python3
"""Post-hoc diagnostics: (1) HadCET 1772-1899 vs 1900-2026 jump; (2) CNEOS .5 heaping & .9 deficit."""
import json, math
import numpy as np
from scipy import stats

print("=== 1. HAD-CET DECADE-BY-DECADE S_inc, tau_rev, PRECISION, AND NONLINEAR DETRENDING ===")
dates, vals = [], []
with open("/workspace/axiom-zero/notes/cycle62/cet_daily.txt") as f:
    for line in f:
        parts = line.strip().split()
        if len(parts) == 2 and '-' in parts[0]:
            try:
                v = float(parts[1])
                if v > -90:
                    dates.append(parts[0]); vals.append(v)
            except: pass
vals = np.array(vals)
yrs = np.array([int(d[:4]) for d in dates])
doy = np.array([d[5:] for d in dates])

# Check deseasonalized with 10-yr rolling mean removed (nonlinear detrend!)
anom = vals.copy()
for k in np.unique(doy):
    m = (doy == k)
    anom[m] -= vals[m].mean()

# Remove per-year mean to eliminate ANY multi-year / secular warming trend completely!
anom_yrdet = anom.copy()
for y in np.unique(yrs):
    m = (yrs == y)
    anom_yrdet[m] -= anom[m].mean()

print("  Epoch breakdown (linear-detrended vs year-demeaned, plus tau_rev & tie/zero fraction & decimal digits):")
epochs = [(1772, 1813), (1814, 1850), (1851, 1877), (1878, 1899), (1900, 1949), (1950, 1989), (1990, 2026)]
for y0, y1 in epochs:
    m = (yrs >= y0) & (yrs <= y1)
    v = vals[m]
    a = anom[m]
    ay = anom_yrdet[m]
    dx = np.diff(a)
    dxy = np.diff(ay)
    dx_raw = np.diff(v)
    # Check decimal digit distribution of raw values
    fd = np.round(np.abs(v) * 10).astype(int) % 10
    f0 = (fd == 0).mean()
    f05 = np.isin(fd, [0, 5]).mean()
    S = (dx[dx != 0] > 0).mean() - 0.5
    Sy = (dxy[dxy != 0] > 0).mean() - 0.5
    Sr = (dx_raw[dx_raw != 0] > 0).mean() - 0.5
    se = 0.5 / math.sqrt((dx != 0).sum())
    tr = (np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])).mean()
    se_tr = (np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])).std() / math.sqrt(len(dx) - 1)
    print(f"  {y0}-{y1} (N={len(v):5d}): S_lin={S:+.4f} (z~{S/se:+.1f}) | S_yrd={Sy:+.4f} | S_raw={Sr:+.4f} | tau={tr:+.4f} (z~{tr/se_tr:+.1f}) | raw_f0={f0:.3f} raw_f05={f05:.3f} tie_raw={(dx_raw==0).mean():.3f}")

# Check exact year of transition around 1870-1910 in 5-year windows!
print("\n  5-year windows 1860-1925:")
for y0 in range(1860, 1925, 5):
    m = (yrs >= y0) & (yrs < y0 + 5)
    a = anom_yrdet[m]; v = vals[m]
    dx = np.diff(a); dxr = np.diff(v)
    S = (dx[dx != 0] > 0).mean() - 0.5
    se = 0.5 / math.sqrt((dx != 0).sum())
    tr = (np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])).mean()
    print(f"    {y0}-{y0+4}: S_yrd={S:+.4f} (z~{S/se:+.1f}) | tau={tr:+.4f} | mean+={dx[dx>0].mean():+.3f} mean-={dx[dx<0].mean():+.3f} | std(dx)={dx.std():.3f}")

print("\n=== 2. CNEOS FRACTIONAL-DIGIT & .5-HEAPING DIAGNOSTIC ===")
with open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json") as f:
    raw = json.load(f)
idx = {k: i for i, k in enumerate(raw["fields"])}
post = []
for r in raw["data"]:
    yr = int(r[idx["date"]][:4]) + (int(r[idx["date"]][5:7]) - 1)/12.0 + (int(r[idx["date"]][8:10]) - 1)/365.25
    if yr < 2012.56 or r[idx["alt"]] is None or r[idx["lon"]] is None: continue
    alt = float(r[idx["alt"]])
    lon = float(r[idx["lon"]]) * (-1 if r[idx["lon-dir"]] == 'W' else 1)
    hh = int(r[idx["date"]][11:13]) + int(r[idx["date"]][14:16])/60.0
    pm = 1 if ((hh + lon/15.0) % 24.0) >= 12.0 else 0
    hv = 1 if r[idx["vel"]] is not None else 0
    fd = int(round(alt * 10)) % 10
    post.append((alt, fd, pm, hv, yr))

for d in range(10):
    sub = [x for x in post if x[1] == d]
    am = [x[3] for x in sub if x[2] == 0]
    pm = [x[3] for x in sub if x[2] == 1]
    print(f"  alt frac .{d}: N={len(sub):3d} | vel_frac={np.mean([x[3] for x in sub]):.3f} | AM={np.mean(am) if am else np.nan:.3f} (n={len(am):2d}) | PM={np.mean(pm) if pm else np.nan:.3f} (n={len(pm):2d}) | PM-AM={(np.mean(pm)-np.mean(am)) if (am and pm) else np.nan:+.3f}")

# Check if .5 is also heaped by era!
for elbl, fn in [("2012.56-2017.99", lambda y: y < 2018.0), ("2018.00+", lambda y: y >= 2018.0)]:
    sub = [x for x in post if fn(x[4])]
    c = np.bincount([x[1] for x in sub], minlength=10)
    print(f"  Era {elbl:16s} (N={len(sub):3d}): .0={c[0]} ({c[0]/len(sub):.2f}), .5={c[5]} ({c[5]/len(sub):.2f}), .9={c[9]} ({c[9]/len(sub):.2f}), all={c.tolist()}")
