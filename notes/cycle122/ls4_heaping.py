#!/usr/bin/env python3
"""LS-4 (T39 x T36 x T05 x T41 — H39.9 & H47.1): Decimal heaping & last-digit entropy as catalog pipeline detector."""
import json, glob, math, numpy as np
from scipy import stats
from scipy.optimize import minimize

print("=== PART A: CNEOS Fireballs Altitude Decimal Heaping (H39.9) ===")
with open("/workspace/axiom-zero/notes/cycle102/fireball_all.json") as f:
    raw = json.load(f)
fields = raw["fields"]
data = raw["data"]
idx = {k: i for i, k in enumerate(fields)}
print("Fields:", fields, "Total rows:", len(data))

rows = []
for r in data:
    dt = r[idx["date"]]
    yr = int(dt[:4]) + (int(dt[5:7]) - 1) / 12.0 + (int(dt[8:10]) - 1) / 365.25
    alt_s = r[idx["alt"]]
    lon_s = r[idx["lon"]]
    lon_dir = r[idx["lon-dir"]]
    vel_s = r[idx["vel"]]
    if alt_s is None or lon_s is None: continue
    alt = float(alt_s)
    # Check if alt string has no decimal or ends in .0
    heaped = (abs(alt - round(alt)) < 1e-6)
    lon = float(lon_s) * (-1.0 if lon_dir == 'W' else 1.0)
    hh = int(dt[11:13]) + int(dt[14:16]) / 60.0 + int(dt[17:19]) / 3600.0
    lt = (hh + lon / 15.0) % 24.0
    pm = 1 if lt >= 12.0 else 0
    has_vel = 1 if vel_s is not None else 0
    rows.append((yr, alt, heaped, pm, has_vel, alt_s))

print(f"Located with altitude: N={len(rows)}")
eras = [
    ("pre-2012.56", lambda y: y < 2012.56),
    ("2012.56-2017.99", lambda y: 2012.56 <= y < 2018.0),
    ("2018.00+", lambda y: y >= 2018.0),
]
for name, fn in eras:
    sub = [r for r in rows if fn(r[0])]
    nh = sum(r[2] for r in sub)
    nv = sum(r[4] for r in sub)
    print(f"  {name:16s}: N={len(sub):3d}, heaped_alt={nh:3d} ({nh/len(sub):.3f}), has_vel={nv:3d} ({nv/len(sub):.3f})")

# Fisher test: 2018+ vs 2012.56-2017.99 heaped fraction
e1 = [r for r in rows if 2012.56 <= r[0] < 2018.0]
e2 = [r for r in rows if r[0] >= 2018.0]
tab = [[sum(r[2] for r in e1), sum(not r[2] for r in e1)],
       [sum(r[2] for r in e2), sum(not r[2] for r in e2)]]
odds, p_fish = stats.fisher_exact(tab)
print(f"  Heaped fraction drop (2018+ vs 2012.56-2017.99): {sum(r[2] for r in e2)/len(e2) - sum(r[2] for r in e1)/len(e1):+.3f} (Fisher p={p_fish:.3e})")

# Logistic regression: has_vel ~ alt + pm, split by era AND by heaped vs non-heaped!
def fit_logit(sub, label):
    y = np.array([r[4] for r in sub], dtype=float)
    X = np.column_stack([np.ones(len(sub)), [r[1] for r in sub], [r[3] for r in sub]])
    if y.mean() in (0.0, 1.0) or len(sub) < 15:
        print(f"  {label:35s}: N={len(sub):3d} vel_frac={y.mean():.3f} (degenerate)")
        return
    def nll(b):
        z = X @ b
        return np.sum(np.logaddexp(0.0, z) - y * z)
    def grad(b):
        p = 1.0 / (1.0 + np.exp(-X @ b))
        return X.T @ (p - y)
    res = minimize(nll, np.zeros(3), jac=grad, method='BFGS')
    b = res.x
    p = 1.0 / (1.0 + np.exp(-X @ b))
    H = X.T @ (X * (p * (1.0 - p))[:, None])
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    z_pm = b[2] / se[2]
    p_pm = 2.0 * stats.norm.sf(abs(z_pm))
    print(f"  {label:35s}: N={len(sub):3d} vel_frac={y.mean():.3f} alt={b[1]:+.4f}+/-{se[1]:.4f} PM={b[2]:+.3f}+/-{se[2]:.3f} (p={p_pm:.4f})")

print("\n  Logistic regression (has_vel ~ alt + PM) stratified by era & altitude heaping:")
for ename, sub in [("2012.56-2017.99", e1), ("2018.00+", e2), ("All 2012.56+", e1 + e2)]:
    fit_logit(sub, f"{ename} ALL")
    fit_logit([r for r in sub if not r[2]], f"{ename} non-heaped")
    fit_logit([r for r in sub if r[2]], f"{ename} heaped")

print("\n=== PART B: RGO / USAF-NOAA Sunspot Group Areas Last-Digit Heaping (1874-2016, T36 x T16) ===")
# Columns in gYYYY.txt: fixed width or whitespace. Look at g1999.txt:
# yr mo day.frac id type proj_u proj_w corr_u corr_w ...
# Let's check exact columns for projected whole-spot area (col 6, 0-indexed 6) and corrected whole-spot area (col 8, 0-indexed 8)
# Note: in RGO format, type may be blank! Let's check fixed-width vs whitespace parsing carefully.
by_year = {}
for path in sorted(glob.glob("/workspace/axiom-zero/notes/cycle97/g*.txt")):
    bn = path.split("/")[-1]
    if not bn[1:5].isdigit(): continue
    yr = int(bn[1:5])
    pw_d, cw_d = [], []
    with open(path) as f:
        for line in f:
            if len(line) < 45: continue
            # Standard RGO/Hathaway fixed-width format:
            # cols 24-28: proj umbra, 29-33: proj whole, 34-38: corr umbra, 39-43: corr whole (0-indexed: 24:29, 29:34, 34:39, 39:44)
            # Let's verify using whitespace tokens from end of line (last 5 floats are r, pos_ang, lon, lat, cmd; preceding 4 ints are pu, pw, cu, cw!)
            toks = line.split()
            if len(toks) < 12: continue
            try:
                pw = int(toks[-8])
                cw = int(toks[-6])
                if pw > 0: pw_d.append(pw % 10)
                if cw > 0: cw_d.append(cw % 10)
            except: pass
    if pw_d and cw_d:
        pw_d = np.array(pw_d); cw_d = np.array(cw_d)
        f05_pw = np.isin(pw_d, [0, 5]).mean()
        f05_cw = np.isin(cw_d, [0, 5]).mean()
        f0_cw = (cw_d == 0).mean()
        # Shannon entropy of last digit (max log2(10) = 3.3219 bits)
        p_cw = np.bincount(cw_d, minlength=10) / len(cw_d)
        H_cw = -np.sum(p_cw[p_cw > 0] * np.log2(p_cw[p_cw > 0]))
        by_year[yr] = (len(cw_d), f05_pw, f05_cw, f0_cw, H_cw)

def era_summary(y0, y1, label):
    ys = [by_year[y] for y in range(y0, y1 + 1) if y in by_year]
    n_tot = sum(x[0] for x in ys)
    f05_pw = np.average([x[1] for x in ys], weights=[x[0] for x in ys])
    f05_cw = np.average([x[2] for x in ys], weights=[x[0] for x in ys])
    f0_cw = np.average([x[3] for x in ys], weights=[x[0] for x in ys])
    H_cw = np.mean([x[4] for x in ys])
    print(f"  {label:18s} ({y0}-{y1}, N={n_tot:6d}): proj_f05={f05_pw:.4f} | corr_f05={f05_cw:.4f} | corr_f0={f0_cw:.4f} | H10(corr)={H_cw:.3f} bits")
    return n_tot, f05_cw

era_summary(1874, 1955, "Early RGO")
n1, f1 = era_summary(1956, 1975, "Late RGO")
n2, f2 = era_summary(1977, 1996, "USAF/NOAA early")
n3, f3 = era_summary(1997, 2016, "USAF/NOAA late")
print(f"  Step 1976 (1977-96 vs 1956-75): Delta f05(corr) = {f2 - f1:+.4f}")
print(f"  Step 1997 (1997-16 vs 1977-96): Delta f05(corr) = {f3 - f2:+.4f}")
print("\n  Year-by-year transition around 1974-1982 and 1994-2002 (corr_f0, corr_f05, H10):")
for y in list(range(1974, 1982)) + list(range(1994, 2002)):
    if y in by_year:
        n, fpw, fcw, f0, H = by_year[y]
        print(f"    {y}: N={n:4d} proj_f05={fpw:.3f} corr_f05={fcw:.3f} corr_f0={f0:.3f} H10={H:.3f}")
