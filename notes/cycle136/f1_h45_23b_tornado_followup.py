import csv, math, zipfile, io
from collections import defaultdict
from datetime import datetime
import numpy as np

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
    return {"n3": n3, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "a3": a3, "sinc": sinc}

def doy_null_test(day_list, yr_list, rng, n_j=40, n_null=300):
    # day_list: sorted integer days since 1950-01-01; yr_list: corresponding years
    arr = np.array(day_list, dtype=np.float64)
    if len(arr) < 30: return None
    # Observed (averaged over n_j uniform +-0.5d jitters)
    obs_chi2, obs_sinc, obs_zm = [], [], []
    for _ in range(n_j):
        dj = np.sort(arr + rng.uniform(-0.5, 0.5, size=len(arr)))
        ms = motif_stats(np.diff(dj))
        if ms:
            obs_chi2.append(ms["chi2"]); obs_sinc.append(ms["sinc"]); obs_zm.append(ms["zm"])
    m_chi2 = float(np.mean(obs_chi2)); m_sinc = float(np.mean(obs_sinc)); m_zm = float(np.mean(obs_zm))

    # DOY seasonal null: keep exact year of each event? No — shuffle years across DOYs (or permute annual sequences)
    # Better: reconstruct each date's (year, doy); keep the multiset of DOYs and years, reassign each DOY randomly to a year (preserving annual counts AND seasonal DOY profile!)
    t0 = datetime(1950, 1, 1)
    by_yr = defaultdict(list)
    all_doys = []
    yr_counts = defaultdict(int)
    for d, y in zip(day_list, yr_list):
        yr_start = (datetime(y, 1, 1) - t0).days
        doy = d - yr_start
        by_yr[y].append(doy)
        all_doys.append(doy)
        yr_counts[y] += 1
    years_sorted = sorted(yr_counts.keys())
    yr_starts = {y: (datetime(y, 1, 1) - t0).days for y in years_sorted}
    all_doys = np.array(all_doys, dtype=np.int64)

    null_chi2 = []
    null_sinc = []
    for _ in range(n_null):
        perm_doys = rng.permutation(all_doys)
        idx = 0
        sim_days = []
        for y in years_sorted:
            c = yr_counts[y]
            ys = yr_starts[y]
            # sample without replacement within year? Just take slice (dedup tiny chance via jitter)
            sim_days.extend((ys + perm_doys[idx:idx+c]).tolist())
            idx += c
        sim_arr = np.sort(np.array(sim_days, dtype=np.float64) + rng.uniform(-0.5, 0.5, size=len(sim_days)))
        ms = motif_stats(np.diff(sim_arr))
        if ms:
            null_chi2.append(ms["chi2"]); null_sinc.append(ms["sinc"])
    p_chi2 = float(np.mean(np.array(null_chi2) >= m_chi2))
    p_sinc_neg = float(np.mean(np.array(null_sinc) <= m_sinc))
    return {"N": len(arr), "chi2": m_chi2, "sinc": m_sinc, "zm": m_zm, "null_chi2": float(np.mean(null_chi2)), "null_sinc": float(np.mean(null_sinc)), "p_chi2": p_chi2, "p_sinc_neg": p_sinc_neg}

t0 = datetime(1950, 1, 1)
daily_all = defaultdict(int)
daily_ef1 = defaultdict(int)
daily_ef2 = defaultdict(int)
day_year = {}
with open("/workspace/axiom-zero/notes/cycle99/torn.csv") as f:
    for r in csv.DictReader(f):
        try:
            mag = int(r["mag"]); yr = int(r["yr"])
            d_int = (datetime.strptime(r["date"], "%Y-%m-%d") - t0).days
        except Exception:
            continue
        if mag < 0: continue
        daily_all[d_int] += 1
        if mag >= 1: daily_ef1[d_int] += 1
        if mag >= 2: daily_ef2[d_int] += 1
        day_year[d_int] = yr

rng = np.random.default_rng(13601)

print("=== F1a: Out-of-Sample Era Split of SPC Daily >=10 Tornadoes/Day ===")
for label, y0, y1, dmap, K in [
    ("Full 1950-2024 ALL >=10/day", 1950, 2024, daily_all, 10),
    ("Early 1950-1989 ALL >=10/day", 1950, 1989, daily_all, 10),
    ("Late  1990-2024 ALL >=10/day", 1990, 2024, daily_all, 10),
    ("Early 1950-1979 ALL >=10/day", 1950, 1979, daily_all, 10),
    ("Late  1980-2024 ALL >=10/day", 1980, 2024, daily_all, 10),
    ("Full 1950-2024 EF>=1 >=5/day", 1950, 2024, daily_ef1, 5),
    ("Early 1950-1989 EF>=1 >=5/day", 1950, 1989, daily_ef1, 5),
    ("Late  1990-2024 EF>=1 >=5/day", 1990, 2024, daily_ef1, 5),
    ("Full 1950-2024 EF>=1 >=10/day", 1950, 2024, daily_ef1, 10),
]:
    ds = sorted([d for d, c in dmap.items() if c >= K and y0 <= day_year[d] <= y1])
    ys = [day_year[d] for d in ds]
    res = doy_null_test(ds, ys, rng)
    print(f"  {label:32s} | N={res['N']:4d} | chi2={res['chi2']:6.2f} (null {res['null_chi2']:4.2f}, p={res['p_chi2']:.3f}) | s_inc={res['sinc']:+.4f} (null {res['null_sinc']:+.4f}, p_neg={res['p_sinc_neg']:.3f}) | zm={res['zm']:+.2f}")

print("\n=== F1b: Year-Detrended Top-K Days per Year (Eliminates Secular Reporting Inflation) ===")
by_yr_days = defaultdict(list)
for d, c in daily_all.items():
    by_yr_days[day_year[d]].append((c, d))
for topk in [15, 25, 40]:
    ds = []
    for y in sorted(by_yr_days.keys()):
        arr = sorted(by_yr_days[y], key=lambda x: (-x[0], x[1]))
        for c, d in arr[:topk]:
            ds.append(d)
    ds.sort()
    ys = [day_year[d] for d in ds]
    res = doy_null_test(ds, ys, rng)
    print(f"  Top {topk:2d} days/yr (1950-2024) | N={res['N']:4d} | chi2={res['chi2']:6.2f} (null {res['null_chi2']:4.2f}, p={res['p_chi2']:.3f}) | s_inc={res['sinc']:+.4f} (p_neg={res['p_sinc_neg']:.3f}) | zm={res['zm']:+.2f}")

print("\n=== F1c: Gap-Regime Decomposition of ALL >=10/day (1950-2024) ===")
ds_all10 = sorted([d for d, c in daily_all.items() if c >= 10])
g_raw = np.diff(ds_all10)
# Check raw integer gaps without jitter: count g_{i+1} < g_i vs g_{i+1} > g_i by max(g_i, g_{i+1}) bin
for lo, hi, lab in [(1, 7, "short-short (both <=7d)"), (8, 30, "mid (max 8-30d)"), (31, 400, "long (max >30d)")]:
    npos = nneg = ntie = 0
    for a, b in zip(g_raw[:-1], g_raw[1:]):
        mx = max(a, b)
        if lo <= mx <= hi:
            if b > a: npos += 1
            elif b < a: nneg += 1
            else: ntie += 1
    tot = npos + nneg
    z = (npos - nneg) / math.sqrt(tot) if tot > 0 else 0.0
    print(f"  {lab:26s} | b>a={npos:4d}, b<a={nneg:4d}, tie={ntie:3d} | s_inc={(npos-nneg)/tot:+.4f} | z={z:+.2f}")

print("\n=== F1d: Independent Severe-Convective Catalog — SPC Hail (hail.zip) Daily >=K Reports/Day ===")
hail_daily = defaultdict(int)
hail_yr = {}
with zipfile.ZipFile("/workspace/axiom-zero/notes/cycle99/hail.zip") as zf:
    csv_names = [n for n in zf.namelist() if n.endswith(".csv")]
    print("  hail.zip csv:", csv_names)
    with zf.open(csv_names[0]) as f:
        for r in csv.DictReader(io.TextIOWrapper(f, encoding="utf-8", errors="replace")):
            try:
                yr = int(r["yr"])
                d_int = (datetime.strptime(r["date"], "%Y-%m-%d") - t0).days
            except Exception:
                continue
            hail_daily[d_int] += 1
            hail_yr[d_int] = yr
for K in [50, 100, 150]:
    ds = sorted([d for d, c in hail_daily.items() if c >= K])
    ys = [hail_yr[d] for d in ds]
    res = doy_null_test(ds, ys, rng)
    print(f"  Hail >={K:3d}/day (1955-2024) | N={res['N']:4d} | chi2={res['chi2']:6.2f} (null {res['null_chi2']:4.2f}, p={res['p_chi2']:.3f}) | s_inc={res['sinc']:+.4f} (p_neg={res['p_sinc_neg']:.3f}) | zm={res['zm']:+.2f}")
