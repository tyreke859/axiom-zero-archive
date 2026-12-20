import csv, glob, math, sys
from datetime import datetime, timezone
import numpy as np

def load_eq(pattern, m_min=5.0):
    files = sorted(glob.glob(pattern))
    rows = []
    for fn in files:
        with open(fn, newline="", errors="ignore") as f:
            r = csv.DictReader(f)
            for row in r:
                try:
                    m = float(row["mag"])
                    if m < m_min:
                        continue
                    lat = float(row["latitude"])
                    lon = float(row["longitude"])
                    ts = row["time"].replace("Z", "+00:00")
                    dt = datetime.fromisoformat(ts).timestamp() / 86400.0  # days
                    rows.append((dt, lat, lon, m))
                except Exception:
                    continue
    rows.sort(key=lambda x: x[0])
    arr = np.array(rows, dtype=np.float64)
    return arr[:, 0], arr[:, 1], arr[:, 2], arr[:, 3]

def s_inc_stat(dm):
    pos = int((dm > 0).sum())
    neg = int((dm < 0).sum())
    nz = pos + neg
    if nz == 0:
        return 0.0, 0.0, 0
    S = (pos - neg) / (2.0 * nz)
    z = S / (0.5 / math.sqrt(nz))
    return S, z, nz

def cell_groups(times, lats, lons, mags, R=0.25):
    # Match E162's exact binning: floor(lat/R), floor(lon/R)
    ilat = np.floor(lats / R).astype(np.int64)
    ilon = np.floor(lons / R).astype(np.int64)
    keys = ilat * 1000000 + ilon
    order = np.argsort(keys, kind="mergesort")  # preserves time order within cell
    sk = keys[order]
    st = times[order]
    sm = mags[order]
    # Split indices
    boundaries = np.flatnonzero(np.diff(sk) != 0) + 1
    starts = np.concatenate(([0], boundaries))
    ends = np.concatenate((boundaries, [len(sk)]))
    return st, sm, starts, ends

def analyze_catalog(label, times, lats, lons, mags, R=0.25):
    print(f"\n================ {label} (N={len(times)}, R={R}°) ================")
    st, sm, starts, ends = cell_groups(times, lats, lons, mags, R=R)
    all_dm = []
    all_dt = []
    all_N = []
    for s, e in zip(starts, ends):
        n = e - s
        if n < 2:
            continue
        dm = np.diff(sm[s:e])
        dt = np.diff(st[s:e])
        all_dm.append(dm)
        all_dt.append(dt)
        all_N.append(np.full(n - 1, n, dtype=np.int64))
    all_dm = np.concatenate(all_dm)
    all_dt = np.concatenate(all_dt)
    all_N = np.concatenate(all_N)
    S, z, nz = s_inc_stat(all_dm)
    print(f"OVERALL: S_inc(M)={S:+.5f} (z={z:+6.2f}, nz={nz}, total_pairs={len(all_dm)})")

    print("  By cell event count N (P1a):")
    for lo, hi in [(2, 4), (5, 9), (10, 19), (20, 49), (50, 100000)]:
        mask = (all_N >= lo) & (all_N <= hi)
        S, z, nz = s_inc_stat(all_dm[mask])
        print(f"    N in [{lo:2d},{hi:6d}]: S_inc={S:+.5f} (z={z:+6.2f}, nz={nz:6d})")

    print("  By inter-event lag dt (P2a):")
    bins = [
        ("<10 min", 0.0, 10.0 / 1440.0),
        ("10-60 min", 10.0 / 1440.0, 1.0 / 24.0),
        ("1-24 hr", 1.0 / 24.0, 1.0),
        ("1-7 d", 1.0, 7.0),
        ("7-30 d", 7.0, 30.0),
        (">30 d", 30.0, 1e9),
    ]
    for name, lo, hi in bins:
        mask = (all_dt >= lo) & (all_dt < hi)
        S, z, nz = s_inc_stat(all_dm[mask])
        print(f"    dt {name:10s}: S_inc={S:+.5f} (z={z:+6.2f}, nz={nz:6d})")

    # Also check dt > 1d and dt > 7d combined
    for name, lo in [(">1 hr", 1.0/24.0), (">1 d", 1.0), (">7 d", 7.0)]:
        mask = all_dt >= lo
        S, z, nz = s_inc_stat(all_dm[mask])
        print(f"    dt {name:10s}: S_inc={S:+.5f} (z={z:+6.2f}, nz={nz:6d})")

    return st, sm, starts, ends

# 1. Load 2000-2025 and 1975-1999
t_new, la_new, lo_new, m_new = load_eq("/workspace/axiom-zero/notes/cycle100/glob_*.csv", 5.0)
t_old, la_old, lo_old, m_old = load_eq("/workspace/axiom-zero/notes/cycle100/old_*.csv", 5.0)

st_new, sm_new, s_new, e_new = analyze_catalog("ComCat 2000-2025 M>=5.0", t_new, la_new, lo_new, m_new, R=0.25)
analyze_catalog("ComCat 1975-1999 M>=5.0 (HELD-OUT P2b)", t_old, la_old, lo_old, m_old, R=0.25)

# 2. P2c: Magnitude threshold decay (2000-2025)
print("\n=== P2c: Magnitude-threshold sweep (ComCat 2000-2025, R=0.25°) ===")
for mcut in [5.0, 5.5, 6.0, 6.5]:
    mask = m_new >= mcut
    st, sm, starts, ends = cell_groups(t_new[mask], la_new[mask], lo_new[mask], m_new[mask], R=0.25)
    dms, dts = [], []
    for s, e in zip(starts, ends):
        if e - s >= 2:
            dms.append(np.diff(sm[s:e]))
            dts.append(np.diff(st[s:e]))
    dms = np.concatenate(dms); dts = np.concatenate(dts)
    S0, z0, nz0 = s_inc_stat(dms)
    S1, z1, nz1 = s_inc_stat(dms[dts >= 1.0/24.0])
    S2, z2, nz2 = s_inc_stat(dms[dts >= 1.0])
    print(f"  M>={mcut:.1f}: all S={S0:+.5f} (z={z0:+6.2f}, nz={nz0:5d}) | dt>1h S={S1:+.5f} (z={z1:+6.2f}, nz={nz1:5d}) | dt>1d S={S2:+.5f} (z={z2:+6.2f}, nz={nz2:5d})")

# 3. P3a: Strictly post-mainshock pairs (M_main >= 6.5), excluding M_main itself
print("\n=== P3a: Strictly post-mainshock pairs after M_main >= 6.5 (R=0.25°, 2000-2025) ===")
for mcut in [5.0, 5.5]:
    mask = m_new >= mcut
    st, sm, starts, ends = cell_groups(t_new[mask], la_new[mask], lo_new[mask], m_new[mask], R=0.25)
    pm_dm_all, pm_dm_gt1d = [], []
    lag_mags = {k: [] for k in ["<1h", "1-24h", "1-7d", "7-30d", "30-365d"]}
    for s, e in zip(starts, ends):
        tt = st[s:e]; mm = sm[s:e]
        mains = np.flatnonzero(mm >= 6.5)
        for idx in mains:
            t0 = tt[idx]
            # Collect subsequent events within 30 days (before any next M>=6.5)
            after_t, after_m = [], []
            for j in range(idx + 1, len(tt)):
                dt0 = tt[j] - t0
                if dt0 > 365.0 or mm[j] >= 6.5:
                    break
                if dt0 < 1.0/24.0: lag_mags["<1h"].append(mm[j])
                elif dt0 < 1.0: lag_mags["1-24h"].append(mm[j])
                elif dt0 < 7.0: lag_mags["1-7d"].append(mm[j])
                elif dt0 < 30.0: lag_mags["7-30d"].append(mm[j])
                else: lag_mags["30-365d"].append(mm[j])
                if dt0 <= 30.0:
                    after_t.append(dt0)
                    after_m.append(mm[j])
            if len(after_m) >= 2:
                am = np.array(after_m); at = np.array(after_t)
                dm = np.diff(am)
                pm_dm_all.append(dm)
                m_gt1 = at[:-1] >= 1.0
                if m_gt1.any():
                    pm_dm_gt1d.append(dm[m_gt1])
    dm_all = np.concatenate(pm_dm_all) if pm_dm_all else np.array([])
    dm_gt1 = np.concatenate(pm_dm_gt1d) if pm_dm_gt1d else np.array([])
    Sa, za, nza = s_inc_stat(dm_all)
    Sg, zg, nzg = s_inc_stat(dm_gt1)
    print(f"  M>={mcut:.1f}: post-main (0-30d, excl main) S={Sa:+.5f} (z={za:+6.2f}, nz={nza}) | dt_from_main>1d S={Sg:+.5f} (z={zg:+6.2f}, nz={nzg})")
    means_str = " | ".join(f"{k}: mean={np.mean(v):.3f}(n={len(v)})" for k, v in lag_mags.items() if len(v) > 0)
    print(f"    Mean M by lag from M>=6.5: {means_str}")

# 4. P3b: Time-symmetric declustering vs one-sided declustering (R=0.25° and R=5.0°)
print("\n=== P3b: Time-symmetric vs one-sided declustering (ComCat 2000-2025, M>=5.0) ===")
for R in [0.25, 5.0]:
    st, sm, starts, ends = cell_groups(t_new, la_new, lo_new, m_new, R=R)
    for W in [7.0, 30.0]:
        sym_dms = []
        fwd_dms = []
        for s, e in zip(starts, ends):
            tt = st[s:e]; mm = sm[s:e]
            if len(tt) < 2: continue
            # Symmetric: keep event i only if no neighbor j != i within +-W days
            dt_prev = np.concatenate(([1e9], np.diff(tt)))
            dt_next = np.concatenate((np.diff(tt), [1e9]))
            keep_sym = (dt_prev > W) & (dt_next > W)
            if keep_sym.sum() >= 2:
                sym_dms.append(np.diff(mm[keep_sym]))
            # One-sided forward (larger preceding within W days, like E162)
            keep_fwd = np.ones(len(tt), dtype=bool)
            for i in range(len(tt)):
                # check if any j < i within W has mm[j] >= mm[i]
                j = i - 1
                while j >= 0 and (tt[i] - tt[j]) <= W:
                    if mm[j] >= mm[i]:
                        keep_fwd[i] = False
                        break
                    j -= 1
            if keep_fwd.sum() >= 2:
                fwd_dms.append(np.diff(mm[keep_fwd]))
        Ss, zs, nzs = s_inc_stat(np.concatenate(sym_dms))
        Sf, zf, nzf = s_inc_stat(np.concatenate(fwd_dms))
        print(f"  R={R:4.2f}°, W={W:4.1f}d: SYM S={Ss:+.5f} (z={zs:+6.2f}, nz={nzs:5d}) | ONE-SIDED S={Sf:+.5f} (z={zf:+6.2f}, nz={nzf:5d})")

# 5. P1a & P2d: Exact ETAS simulation (pure i.i.d. GR vs + Helmstetter-Kagan STAI)
print("\n=== P1a & P2d: Exact ETAS Simulation (T=26 yr, 4000 cells, i.i.d. GR b=1.0, alpha=0.8, p=1.1, c=0.01d, n=0.7) ===")
rng = np.random.default_rng(42)
T_yr = 26.0 * 365.25
M0 = 5.0
b_gr = 1.0
beta_gr = b_gr * math.log(10.0)
alpha_et = 0.8 * math.log(10.0)  # K * exp(alpha*(M-M0))
# Expected offspring per event = K * beta / (beta - alpha) = n_branch = 0.7
# => K = n_branch * (beta - alpha) / beta = 0.7 * (1.0 - 0.8) / 1.0 = 0.14
n_branch = 0.7
K_et = n_branch * (b_gr - 0.8) / b_gr
p_omori = 1.1
c_omori = 0.01  # days

# Sample background counts per cell from empirical ComCat 0.25° cell-N distribution (scaled by 1-n_branch)
emp_Ns = e_new - s_new
emp_Ns = emp_Ns[emp_Ns >= 1]

def sim_etas_cells(n_cells=4000):
    cells = []
    bg_rates = rng.choice(emp_Ns, size=n_cells, replace=True) * (1.0 - n_branch)
    for bg_mu in bg_rates:
        n_bg = rng.poisson(max(bg_mu, 0.2))
        if n_bg == 0:
            continue
        ts = list(rng.uniform(0.0, T_yr, size=n_bg))
        ms = list(M0 + rng.exponential(1.0 / beta_gr, size=n_bg))
        # BFS generations
        gen_t, gen_m = ts, ms
        while gen_t:
            next_t, next_m = [], []
            for t_p, m_p in zip(gen_t, gen_m):
                lam = K_et * math.exp(alpha_et * min(m_p - M0, 4.0))
                n_off = rng.poisson(lam)
                if n_off == 0:
                    continue
                # Sample Omori lag: u in (0,1), dt = c * ((1-u)^(-1/(p-1)) - 1)
                u = rng.uniform(0.0, 1.0, size=n_off)
                dts = c_omori * (np.power(1.0 - u, -1.0 / (p_omori - 1.0)) - 1.0)
                for dt in dts:
                    t_c = t_p + dt
                    if t_c < T_yr:
                        next_t.append(t_c)
                        next_m.append(M0 + rng.exponential(1.0 / beta_gr))
            ts.extend(next_t)
            ms.extend(next_m)
            gen_t, gen_m = next_t, next_m
        if len(ts) >= 2:
            ord_i = np.argsort(ts)
            t_arr = np.array(ts)[ord_i]
            m_arr = np.round(np.array(ms)[ord_i], 1)  # 0.1-mag rounding like ComCat
            cells.append((t_arr, m_arr))
    return cells

sim_cells = sim_etas_cells(4000)

def eval_sim(name, cells, stai_G=None, stai_H=0.75):
    dms, dts, Ns = [], [], []
    tot_ev = 0
    for t_arr, m_arr in cells:
        if stai_G is not None:
            # Helmstetter-Kagan STAI: event j is masked if any earlier event i has
            # M_i - G - H * log10(t_j - t_i) > M_j (with dt_min = 1e-4 day ~ 9 s)
            keep = np.ones(len(t_arr), dtype=bool)
            # Only events with M >= M0 + G - 3*H ~ M0 + 2.25 can blind M>=5.0 for > 1 min,
            # but check all earlier events within 10 days for exactness
            for j in range(1, len(t_arr)):
                i = j - 1
                while i >= 0 and (t_arr[j] - t_arr[i]) < 10.0:
                    dt = max(t_arr[j] - t_arr[i], 1e-4)
                    mc = m_arr[i] - stai_G - stai_H * math.log10(dt)
                    if m_arr[j] < mc:
                        keep[j] = False
                        break
                    i -= 1
            t_arr = t_arr[keep]
            m_arr = m_arr[keep]
        n = len(t_arr)
        tot_ev += n
        if n >= 2:
            dms.append(np.diff(m_arr))
            dts.append(np.diff(t_arr))
            Ns.append(np.full(n - 1, n, dtype=np.int64))
    dms = np.concatenate(dms); dts = np.concatenate(dts); Ns = np.concatenate(Ns)
    S, z, nz = s_inc_stat(dms)
    S_hi, z_hi, nz_hi = s_inc_stat(dms[Ns >= 20])
    S_lo, z_lo, nz_lo = s_inc_stat(dms[Ns <= 9])
    S_1h, z_1h, nz_1h = s_inc_stat(dms[dts < 1.0/24.0])
    S_1d, z_1d, nz_1d = s_inc_stat(dms[(dts >= 1.0/24.0) & (dts < 1.0)])
    S_gt1d, z_gt1d, nz_gt1d = s_inc_stat(dms[dts >= 1.0])
    S_gt7d, z_gt7d, nz_gt7d = s_inc_stat(dms[dts >= 7.0])
    print(f"  {name} (ev={tot_ev}): ALL S={S:+.5f}(z={z:+6.2f}) | N<=9 S={S_lo:+.5f}(z={z_lo:+5.2f}) | N>=20 S={S_hi:+.5f}(z={z_hi:+5.2f})")
    print(f"     lags: <1h S={S_1h:+.5f}(z={z_1h:+6.2f},nz={nz_1h}) | 1-24h S={S_1d:+.5f}(z={z_1d:+6.2f},nz={nz_1d}) | >1d S={S_gt1d:+.5f}(z={z_gt1d:+5.2f}) | >7d S={S_gt7d:+.5f}(z={z_gt7d:+5.2f})")

eval_sim("Pure ETAS (i.i.d. GR, NO STAI)", sim_cells, stai_G=None)
eval_sim("ETAS + STAI (G=4.5, H=0.75)", sim_cells, stai_G=4.5, stai_H=0.75)
eval_sim("ETAS + STAI (G=3.5, H=0.75)", sim_cells, stai_G=3.5, stai_H=0.75)
eval_sim("ETAS + STAI (G=2.5, H=0.75)", sim_cells, stai_G=2.5, stai_H=0.75)
