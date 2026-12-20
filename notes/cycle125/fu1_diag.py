import csv, glob, math
from datetime import datetime
import numpy as np

def load_eq_yr(pattern, m_min=5.0):
    files = sorted(glob.glob(pattern))
    rows = []
    for fn in files:
        with open(fn, newline="", errors="ignore") as f:
            r = csv.DictReader(f)
            for row in r:
                try:
                    m = float(row["mag"])
                    if m < m_min: continue
                    lat = float(row["latitude"]); lon = float(row["longitude"])
                    ts = row["time"].replace("Z", "+00:00")
                    dt_obj = datetime.fromisoformat(ts)
                    rows.append((dt_obj.timestamp()/86400.0, dt_obj.year, lat, lon, m))
                except Exception:
                    continue
    rows.sort(key=lambda x: x[0])
    arr = np.array(rows, dtype=np.float64)
    return arr[:,0], arr[:,1].astype(int), arr[:,2], arr[:,3], arr[:,4]

def s_inc(dm):
    p = int((dm > 0).sum()); n = int((dm < 0).sum()); nz = p + n
    if nz == 0: return 0.0, 0.0, 0
    S = (p - n)/(2.0*nz)
    return S, S/(0.5/math.sqrt(nz)), nz

t1, y1, la1, lo1, m1 = load_eq_yr("/workspace/axiom-zero/notes/cycle100/old_*.csv", 5.0)
t2, y2, la2, lo2, m2 = load_eq_yr("/workspace/axiom-zero/notes/cycle100/glob_*.csv", 5.0)

print("=== Secular Magnitude Drift Check (mean M & P(M<=5.1) by 5-yr bin) ===")
for lbl, y, m in [("1975-1999", y1, m1), ("2000-2025", y2, m2)]:
    bins = range(int(y.min()), int(y.max())+1, 5)
    print(f"  {lbl}:")
    for b in bins:
        mk = (y >= b) & (y < b+5)
        if mk.sum() > 0:
            print(f"    {b}-{b+4}: N={mk.sum():5d}, meanM={m[mk].mean():.4f}, frac(M<=5.1)={(m[mk]<=5.1).mean():.4f}")

# Check SYM declustering in 1975-1999 vs 2000-2025 and check global time-order S_inc of randomly paired long-lag events!
print("\n=== Global Secular-Drift Baseline: S_inc on global pairs separated by ~5 years (independent of clustering) ===")
rng = np.random.default_rng(7)
for lbl, t, m in [("1975-1999", t1, m1), ("2000-2025", t2, m2)]:
    # Pick 50,000 random pairs (i, j) with t_j - t_i > 365 days
    i = rng.integers(0, len(t), size=100000)
    j = rng.integers(0, len(t), size=100000)
    ok = (t[j] - t[i]) > 365.0
    S, z, nz = s_inc(m[j[ok]] - m[i[ok]])
    print(f"  {lbl} random pairs dt>1yr: S_inc={S:+.5f} (z={z:+6.2f}, nz={nz})")

# Check Pure ETAS at T = 26 yr vs T = 260 yr (10x longer window) to confirm exact finite-window cancellation!
print("\n=== Exact Finite-Window Proof: Pure i.i.d.-GR ETAS at T=26 yr vs T=260 yr ===")
b_gr = 1.0; beta_gr = b_gr * math.log(10.0); alpha_et = 0.8 * math.log(10.0)
K_et = 0.7 * (b_gr - 0.8) / b_gr; p_om = 1.1; c_om = 0.01; M0 = 5.0

for T_yr_val, n_cells in [(26.0, 6000), (260.0, 1200)]:
    T_d = T_yr_val * 365.25
    dms, dts = [], []
    for _ in range(n_cells):
        # constant background rate 0.15/yr
        n_bg = rng.poisson(0.15 * T_yr_val)
        if n_bg == 0: continue
        ts = list(rng.uniform(0.0, T_d, size=n_bg))
        ms = list(M0 + rng.exponential(1.0/beta_gr, size=n_bg))
        gt, gm = ts, ms
        while gt:
            nt, nm = [], []
            for tp, mp in zip(gt, gm):
                lam = K_et * math.exp(alpha_et * min(mp - M0, 4.0))
                noff = rng.poisson(lam)
                if noff == 0: continue
                u = rng.uniform(0.0, 1.0, size=noff)
                for dt in c_om * (np.power(1.0 - u, -1.0/(p_om - 1.0)) - 1.0):
                    if tp + dt < T_d:
                        nt.append(tp + dt)
                        nm.append(M0 + rng.exponential(1.0/beta_gr))
            ts.extend(nt); ms.extend(nm); gt, gm = nt, nm
        if len(ts) >= 2:
            o = np.argsort(ts)
            ta = np.array(ts)[o]; ma = np.round(np.array(ms)[o], 1)
            dms.append(np.diff(ma)); dts.append(np.diff(ta))
    dms = np.concatenate(dms); dts = np.concatenate(dts)
    Sa, za, nza = s_inc(dms)
    S1, z1, nz1 = s_inc(dms[dts < 1.0/24.0])
    S2, z2, nz2 = s_inc(dms[(dts >= 1.0/24.0) & (dts < 1.0)])
    S3, z3, nz3 = s_inc(dms[dts >= 7.0])
    print(f"  T={T_yr_val:5.1f} yr (nz={nza:6d}): ALL S={Sa:+.5f}(z={za:+5.2f}) | <1h S={S1:+.5f}(z={z1:+6.2f}) | 1-24h S={S2:+.5f}(z={z2:+6.2f}) | >7d S={S3:+.5f}(z={z3:+6.2f})")
