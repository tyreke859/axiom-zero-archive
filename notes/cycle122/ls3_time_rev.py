#!/usr/bin/env python3
"""LS-3 (T13 x T15 x T25 x T18 x T09 — H46.1): Time-reversal asymmetry across physical & informational sequences."""
import glob, os, re, math, csv, numpy as np
from scipy import stats

rng = np.random.default_rng(122)

def block_boot_stats(dx, B=2000, blk=30):
    # S_inc = P(dx > 0 | dx != 0) - 0.5
    nz = dx[dx != 0]
    S_obs = (nz > 0).mean() - 0.5
    # tau_rev = mean[sign(dx_t)*dx_{t+1} - dx_t*sign(dx_{t+1})]
    a, b = dx[:-1], dx[1:]
    tr_vec = np.sign(a) * b - a * np.sign(b)
    tau_obs = tr_vec.mean()
    # Moving-block bootstrap on indices of pairs
    n = len(tr_vec)
    nblk = (n + blk - 1) // blk
    S_b = np.empty(B)
    T_b = np.empty(B)
    ind_pos = (dx[:-1] > 0).astype(float)
    ind_nz = (dx[:-1] != 0).astype(float)
    # Precompute block sums for speed!
    starts = rng.integers(0, n - blk + 1, size=(B, nblk))
    # Compute cumulative sums for O(1) block sum lookup
    cs_tr = np.concatenate([[0.0], np.cumsum(tr_vec)])
    cs_pos = np.concatenate([[0.0], np.cumsum(ind_pos)])
    cs_nz = np.concatenate([[0.0], np.cumsum(ind_nz)])
    ends = starts + blk
    T_b = (cs_tr[ends] - cs_tr[starts]).sum(axis=1) / (nblk * blk)
    S_b = (cs_pos[ends] - cs_pos[starts]).sum(axis=1) / (cs_nz[ends] - cs_nz[starts]).sum(axis=1) - 0.5
    return S_obs, S_b.std(), S_obs / S_b.std(), tau_obs, T_b.std(), tau_obs / T_b.std()

print("=== 1. HadCET Daily Temperatures (1772-2025, T25) ===")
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
# Remove day-of-year mean (deseasonalize) + linear trend
doy = np.array([d[5:] for d in dates])
anom = vals.copy()
for k in np.unique(doy):
    m = (doy == k)
    anom[m] -= vals[m].mean()
t_idx = np.arange(len(anom), dtype=float)
slope, intercept = np.polyfit(t_idx, anom, 1)
anom -= (slope * t_idx + intercept)
dx_cet = np.diff(anom)
S, seS, zS, tr, seT, zT = block_boot_stats(dx_cet, B=2000, blk=30)
# Also check raw (not deseasonalized) just to see!
dx_raw = np.diff(vals)
Sr, seSr, zSr, trr, seTr, zTr = block_boot_stats(dx_raw, B=2000, blk=30)
print(f"  N={len(vals)} days ({dates[0]}..{dates[-1]})")
print(f"  Deseasonalized+detrended: S_inc={S:+.5f} +/- {seS:.5f} (z={zS:+.2f}) | tau_rev={tr:+.5f} +/- {seT:.5f} (z={zT:+.2f})")
print(f"  Raw daily temps:          S_inc={Sr:+.5f} +/- {seSr:.5f} (z={zSr:+.2f}) | tau_rev={trr:+.5f} +/- {seTr:.5f} (z={zTr:+.2f})")
# Check asymmetry magnitude: mean(dx | dx > 0) vs mean(|dx| | dx < 0)
print(f"  Mean warming step = +{dx_cet[dx_cet>0].mean():.4f} C, Mean cooling step = {dx_cet[dx_cet<0].mean():.4f} C, skew(dx)={stats.skew(dx_cet):+.4f}")

print("\n=== 2. Earth Length of Day (IERS EOP 20 C04, 1962-2026, T18) ===")
lod_dates, lod_vals = [], []
with open("/workspace/axiom-zero/notes/cycle43/eopc04.txt") as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        p = line.split()
        if len(p) >= 13:
            try:
                lod_dates.append(f"{int(p[0]):04d}-{int(p[1]):02d}-{int(p[2]):02d}")
                lod_vals.append(float(p[12]) * 1000.0) # ms
            except: pass
lod = np.array(lod_vals)
# Remove seasonal cycle (DOY) + linear trend
doy_l = np.array([d[5:] for d in lod_dates])
lod_anom = lod.copy()
for k in np.unique(doy_l):
    m = (doy_l == k)
    lod_anom[m] -= lod[m].mean()
tl = np.arange(len(lod_anom), dtype=float)
sl, ic = np.polyfit(tl, lod_anom, 1)
lod_anom -= (sl * tl + ic)
dx_lod = np.diff(lod_anom)
S, seS, zS, tr, seT, zT = block_boot_stats(dx_lod, B=2000, blk=30)
print(f"  N={len(lod)} days ({lod_dates[0]}..{lod_dates[-1]})")
print(f"  Deseasonalized+detrended: S_inc={S:+.5f} +/- {seS:.5f} (z={zS:+.2f}) | tau_rev={tr:+.6f} +/- {seT:.6f} (z={zT:+.2f}) | skew(dx)={stats.skew(dx_lod):+.4f}")

print("\n=== 3. 40 Gutenberg Novels — Content-Word Inter-Occurrence Gaps (T13) ===")
STOP = set("the and of to a in that is was he for it with as his on be at by i this had not are but from or have an they which one you were her all she there would their we him been has when who will no more if out so said what up its about into than them can only other new some could time these two may then do first any my now such like our over man me even most made after also did many before must through back years where much your way well down should because each just those people mr how too little state good very make world still own see men work long get here between both life being under never day same another know while last might us great old year off come since against go came right used take three".split())
books = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))
book_agaps = []
book_word_counts = 0
for bp in books:
    with open(bp, errors='ignore') as f:
        txt = f.read().lower()
    words = re.findall(r"[a-z]+", txt)
    # Count content words (len >= 4, not in STOP)
    pos_map = {}
    for idx, w in enumerate(words):
        if len(w) >= 4 and w not in STOP:
            pos_map.setdefault(w, []).append(idx)
    # Top 30 most frequent content words in this book
    top30 = sorted(pos_map.items(), key=lambda kv: -len(kv[1]))[:30]
    ag_list = []
    for w, pos in top30:
        if len(pos) < 20: continue
        gaps = np.diff(pos)
        g1, g2 = gaps[:-1], gaps[1:]
        neq = g1 != g2
        if neq.sum() >= 10:
            ag_list.append((g2[neq] > g1[neq]).mean() - 0.5)
    if ag_list:
        book_agaps.append(np.mean(ag_list))
        book_word_counts += len(ag_list)
book_agaps = np.array(book_agaps)
t_stat, p_t = stats.ttest_1samp(book_agaps, 0.0)
w_stat, p_w = stats.wilcoxon(book_agaps)
print(f"  Books={len(book_agaps)}, total word-series={book_word_counts}")
print(f"  Mean A_gap = {book_agaps.mean():+.5f} +/- {book_agaps.std(ddof=1)/math.sqrt(len(book_agaps)):.5f} (SD={book_agaps.std(ddof=1):.5f})")
print(f"  Fraction books > 0: {(book_agaps > 0).mean():.3f} ({(book_agaps>0).sum()}/{len(book_agaps)})")
print(f"  One-sample t = {t_stat:+.3f} (p={p_t:.3e}), Wilcoxon p={p_w:.3e}")

print("\n=== 4. Global Earthquakes Control (T15, raw vs 30d/200km declustered) ===")
# Load global earthquakes from notes/cycle100/glob_*.csv
eq_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv"))
from datetime import datetime
eqs = []
for ef in eq_files:
    with open(ef) as f:
        r = csv.DictReader(f)
        for row in r:
            try:
                t = datetime.fromisoformat(row['time'].replace('Z', '+00:00')).timestamp() / 86400.0
                lat, lon, mag = float(row['latitude']), float(row['longitude']), float(row['mag'])
                eqs.append((t, lat, lon, mag))
            except: pass
eqs.sort(key=lambda x: x[0])
ts = np.array([e[0] for e in eqs])
lats = np.array([e[1] for e in eqs])
lons = np.array([e[2] for e in eqs])
mags = np.array([e[3] for e in eqs])

def gap_asym(t_arr):
    gaps = np.diff(t_arr)
    g1, g2 = gaps[:-1], gaps[1:]
    neq = g1 != g2
    ag = (g2[neq] > g1[neq]).mean() - 0.5
    # Exact binomial SE under iid (and check block-bootstrap SE)
    se_iid = 0.5 / math.sqrt(neq.sum())
    return ag, se_iid, ag / se_iid, neq.sum()

ag_raw, se_r, z_r, n_r = gap_asym(ts)
print(f"  Raw M>=4.5/global (N={len(ts)}): A_gap = {ag_raw:+.5f} +/- {se_r:.5f} (z={z_r:+.2f})")

# 30d / 200km simple forward declustering (same as E159 ls2_quake_rigidity.py: keep event if no larger or earlier within 30d & 200km)
# Wait: use exact chronological greedy declustering (keep if no kept event within 30d & 200km) on M>=5.0 to be fast!
m5 = mags >= 5.0
ts5, lat5, lon5 = ts[m5], lats[m5], lons[m5]
ag5_raw, se5_r, z5_r, _ = gap_asym(ts5)
kept_t, kept_lat, kept_lon = [], [], []
R_E = 6371.0
rad = math.pi / 180.0
for t, la, lo in zip(ts5, lat5, lon5):
    # check only recent kept within 30d
    is_as = False
    for j in range(len(kept_t) - 1, -1, -1):
        if t - kept_t[j] > 30.0: break
        dlat = (la - kept_lat[j]) * rad
        if abs(dlat) * R_E > 200.0: continue
        dlon = (lo - kept_lon[j]) * rad * math.cos(la * rad)
        if R_E * math.hypot(dlat, dlon) <= 200.0:
            is_as = True; break
    if not is_as:
        kept_t.append(t); kept_lat.append(la); kept_lon.append(lo)
ag5_dec, se5_d, z5_d, _ = gap_asym(np.array(kept_t))
print(f"  M>=5.0 Raw (N={len(ts5)}):        A_gap = {ag5_raw:+.5f} +/- {se5_r:.5f} (z={z5_r:+.2f})")
print(f"  M>=5.0 Declustered (N={len(kept_t)}): A_gap = {ag5_dec:+.5f} +/- {se5_d:.5f} (z={z5_d:+.2f})")
