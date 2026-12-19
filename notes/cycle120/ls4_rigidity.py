#!/usr/bin/env python3
"""LS-4: Long-range spectral rigidity / Fano factor F(L) = Var(N(L)) / L across archive 1D point processes."""
import csv, gzip, math
from collections import defaultdict
from datetime import datetime
import numpy as np

rng = np.random.default_rng(99)

def number_variance_1d(u, Ls, n_windows=4000):
    """u: sorted unfolded 1D point coordinates with mean spacing 1.
    Returns dict L -> (Sigma^2(L), F(L)=Sigma^2(L)/L, mean_N)."""
    u = np.sort(np.asarray(u, dtype=np.float64))
    u_min, u_max = u[0], u[-1]
    span = u_max - u_min
    out = {}
    for L in Ls:
        if L >= span * 0.5:
            out[L] = (np.nan, np.nan, np.nan)
            continue
        # Equally spaced window starts across [u_min, u_max - L]
        starts = np.linspace(u_min, u_max - L, min(n_windows, max(50, int((span - L) * 20))))
        i0 = np.searchsorted(u, starts, side="left")
        i1 = np.searchsorted(u, starts + L, side="left")
        counts = i1 - i0
        mu = counts.mean()
        var = counts.var(ddof=0)
        out[L] = (var, var / mu if mu > 0 else np.nan, mu)
    return out

def print_table(label, res, Ls):
    row = f"{label:42s} |"
    for L in Ls:
        v, f, m = res[L]
        if np.isnan(f):
            row += "    -   |"
        else:
            row += f" {f:6.3f} |"
    print(row)

Ls = [0.5, 1.0, 2.0, 5.0, 10.0, 20.0]
hdr = f"{'Process (F(L) = Sigma^2(L)/L)':42s} |" + "".join(f" L={L:<4g} |" for L in Ls)
print(hdr)
print("-" * len(hdr))

# 0. Synthetic baselines: Poisson, Hard-core renewal (shifted exp with s_min=0.5), 1D jittered lattice
N_syn = 10000
u_pois = np.cumsum(rng.exponential(1.0, size=N_syn))
print_table("Baseline: Homogeneous Poisson", number_variance_1d(u_pois, Ls), Ls)

u_hc = np.cumsum(0.5 + rng.exponential(0.5, size=N_syn))
print_table("Baseline: Hard-core renewal (s_min=0.5)", number_variance_1d(u_hc, Ls), Ls)

u_lat = np.arange(N_syn, dtype=np.float64) + rng.normal(0, 0.2, size=N_syn)
print_table("Baseline: Jittered lattice (sd=0.2)", number_variance_1d(u_lat, Ls), Ls)

# 1. Riemann zeros (notes/cycle72/zeros6.gz) - take 50,000 zeros after skipping first 10,000
zeros = []
with gzip.open("/workspace/axiom-zero/notes/cycle72/zeros6.gz", "rt") as f:
    for i, line in enumerate(f):
        if i < 10000: continue
        if i >= 60000: break
        zeros.append(float(line.strip()))
z = np.array(zeros)
# Smooth unfolding: N_smooth(t) = (t/(2pi)) ln(t/(2pi e)) + 7/8
u_riem = (z / (2.0 * math.pi)) * np.log(z / (2.0 * math.pi * math.e)) + 7.0/8.0
res_riem = number_variance_1d(u_riem, Ls)
print_table("Riemann zeros (50k zeros, t~10k..50k)", res_riem, Ls)

# 2. Solar-cycle minima and maxima (SILSO, cycle 1..25)
tmin, tmax = [], []
with open("/workspace/axiom-zero/notes/cycle68/silso_minmax.csv") as f:
    for r in csv.DictReader(f):
        try:
            tmin.append(float(r["ymin"]) + (float(r["mmin"]) - 0.5)/12.0)
            if r["ymax"] and r["mmax"]:
                tmax.append(float(r["ymax"]) + (float(r["mmax"]) - 0.5)/12.0)
        except: pass
tmin = np.array(tmin)
tmax = np.array(tmax)
u_smin = (tmin - tmin[0]) / np.mean(np.diff(tmin))
u_smax = (tmax - tmax[0]) / np.mean(np.diff(tmax))
print_table(f"Solar-cycle minima (N={len(u_smin)}, 1755-2019)", number_variance_1d(u_smin, Ls), Ls)
print_table(f"Solar-cycle maxima (N={len(u_smax)}, 1761-2014)", number_variance_1d(u_smax, Ls), Ls)

# Compare solar minima against random-walk (i.i.d. resampled cycle lengths) vs phase-clock (jittered lattice)
dmin = np.diff(u_smin)
rw_F = {L: [] for L in [0.5, 1.0, 2.0, 5.0]}
for _ in range(1000):
    u_rw = np.concatenate([[0.0], np.cumsum(rng.choice(dmin, size=len(dmin), replace=True))])
    r_rw = number_variance_1d(u_rw, [0.5, 1.0, 2.0, 5.0], n_windows=400)
    for L in rw_F: rw_F[L].append(r_rw[L][1])
print("  Solar minima vs i.i.d. random-walk null (same interval distribution):")
r_obs_smin = number_variance_1d(u_smin, [0.5, 1.0, 2.0, 5.0], n_windows=400)
for L in [0.5, 1.0, 2.0, 5.0]:
    arr = np.array(rw_F[L])
    p_low = np.mean(arr <= r_obs_smin[L][1])
    print(f"    L={L:4.1f}: obs F={r_obs_smin[L][1]:.3f}, RW-null mean={arr.mean():.3f} [5%,95%={np.percentile(arr,5):.3f},{np.percentile(arr,95):.3f}], P(RW<=obs)={p_low:.3f}")

# 3. Atlantic TC genesis times (HURDAT2, 1966-2025, first >=34 kt TS record)
genesis_dt = []
with open("/workspace/axiom-zero/notes/cycle92/hurdat2-1851-2025-092326.txt") as f:
    in_storm = False
    found_ts = False
    for line in f:
        parts = [p.strip() for p in line.split(",")]
        if parts[0].startswith("AL"):
            in_storm = True
            found_ts = False
            yr = int(parts[0][4:8])
            if yr < 1966 or yr > 2025:
                in_storm = False
        elif in_storm and not found_ts and len(parts) >= 7:
            try:
                vmax = int(parts[6])
            except:
                continue
            if vmax >= 34:
                dt = datetime.strptime(parts[0] + parts[1], "%Y%m%d%H%M")
                genesis_dt.append(dt)
                found_ts = True

# Unfold TC genesis by climatological day-of-year empirical CDF (within each year, year contributes mean_per_yr)
genesis_dt.sort()
# Day of year fractional [0, 365.25)
doy = np.array([(d - datetime(d.year, 1, 1)).total_seconds() / 86400.0 for d in genesis_dt])
years = np.array([d.year for d in genesis_dt])
n_years = 2025 - 1966 + 1
mean_per_yr = len(genesis_dt) / n_years
# Smooth empirical CDF of doy via rank
doy_sorted = np.sort(doy)
cdf_vals = np.searchsorted(doy_sorted, doy, side="right") / len(doy)
# Unfolded time: (year - 1966 + cdf(doy)) * mean_per_yr
u_tc = ((years - 1966) + cdf_vals) * mean_per_yr
# Also unfold within-year (removing interannual count variance by normalizing each year's count to its own N_yr)
u_tc_within = []
offset = 0.0
for yr in range(1966, 2026):
    m = (years == yr)
    if m.sum() == 0: continue
    c = cdf_vals[m]
    u_tc_within.extend(offset + c * m.sum())
    offset += m.sum()
u_tc_within = np.array(u_tc_within)

print_table(f"Atlantic TC genesis 1966-2025 (N={len(u_tc)})", number_variance_1d(u_tc, Ls), Ls)
print_table("Atlantic TC genesis (interannual removed)", number_variance_1d(u_tc_within, Ls), Ls)

# 4. Kepler 4+ planet systems: within-system unfolded log-periods (normalized by system mean spacing)
systems = defaultdict(list)
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    reader = csv.DictReader(row for row in f if not row.startswith("#"))
    for r in reader:
        if r["koi_disposition"] == "FALSE POSITIVE": continue
        try:
            p = float(r["koi_period"])
            if p > 0: systems[r["kepid"]].append(p)
        except: pass
# Pool within-system counts for L = 0.5, 1.0, 2.0 across 4+ planet systems
kep_Ls = [0.5, 1.0, 2.0]
kep_counts = {L: [] for L in kep_Ls}
kep_null_counts = {L: [] for L in kep_Ls}
for k, ps in systems.items():
    if len(ps) < 4: continue
    lp = np.sort(np.log(ps))
    mean_s = np.mean(np.diff(lp))
    u = (lp - lp[0]) / mean_s
    span = u[-1] - u[0]
    for L in kep_Ls:
        if L >= span: continue
        starts = np.linspace(0.0, span - L, 40)
        c = np.searchsorted(u, starts + L, side="left") - np.searchsorted(u, starts, side="left")
        kep_counts[L].extend(c)
print("\nKepler 4+ planet systems (within-system unfolded log-periods, N_sys=84):")
for L in kep_Ls:
    arr = np.array(kep_counts[L])
    print(f"  L={L:3.1f}: mean N={arr.mean():.3f}, Var={arr.var():.3f}, F(L)=Var/mean={arr.var()/arr.mean():.3f}")
