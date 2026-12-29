import os, glob, csv, json, re, datetime
import numpy as np

def renyi_P(vals, m_max=10):
    # vals: 1D array of log-sizes (or magnitudes) in ONE group, sorted descending
    x = np.sort(np.asarray(vals, dtype=np.float64))[::-1]
    n = len(x)
    if n < 4:
        return np.nan, np.nan
    m = min(m_max, n - 1)
    # D_k = k * (x_(k) - x_(k+1)) for k = 1..m (1-indexed)
    ks = np.arange(1, m + 1, dtype=np.float64)
    D = ks * (x[:m] - x[1:m+1])
    denom = np.mean(D[1:])
    if denom <= 1e-12:
        return np.nan, float(D[0])
    return float(D[0] / denom), float(D[0])

def eval_groups(name, groups, m_max=10, n_perm=200, seed=42):
    # groups: list of 1D arrays (each len >= 4)
    rng = np.random.default_rng(seed)
    groups = [np.asarray(g, dtype=np.float64) for g in groups if len(g) >= 4]
    sizes = [len(g) for g in groups]
    pool = np.concatenate(groups)
    obs_P, obs_D1 = [], []
    for g in groups:
        p, d1 = renyi_P(g, m_max=m_max)
        if np.isfinite(p): obs_P.append(p)
        if np.isfinite(d1): obs_D1.append(d1)
    obs_P, obs_D1 = np.array(obs_P), np.array(obs_D1)
    med_P = float(np.median(obs_P))
    mean_D1 = float(np.mean(obs_D1))

    # Null: randomly regroup pooled values into the EXACT same group sizes!
    # This cancels 100% of marginal tail shape (Pareto, lognormal, Gaussian, truncated, etc.)!
    null_med_P, null_mean_D1 = [], []
    for _ in range(n_perm):
        perm = rng.permutation(pool)
        ps, d1s = [], []
        idx = 0
        for sz in sizes:
            p, d1 = renyi_P(perm[idx:idx+sz], m_max=m_max)
            idx += sz
            if np.isfinite(p): ps.append(p)
            if np.isfinite(d1): d1s.append(d1)
        null_med_P.append(np.median(ps))
        null_mean_D1.append(np.mean(d1s))
    null_med_P = np.array(null_med_P)
    null_mean_D1 = np.array(null_mean_D1)
    z_P = (med_P - np.mean(null_med_P)) / (np.std(null_med_P) + 1e-12)
    z_D1 = (mean_D1 - np.mean(null_mean_D1)) / (np.std(null_mean_D1) + 1e-12)
    print(f"{name:<28} G={len(groups):>4} N={len(pool):>6} | medP={med_P:.3f} vs pool {np.mean(null_med_P):.3f} (dP={med_P-np.mean(null_med_P):+.3f}, z={z_P:+6.2f}) | D1={mean_D1:.3f} vs {np.mean(null_mean_D1):.3f} (z={z_D1:+6.2f})")
    return dict(name=name, n_groups=len(groups), n_items=len(pool), med_P=med_P, null_med_P=float(np.mean(null_med_P)),
                delta_P=float(med_P - np.mean(null_med_P)), z_P=float(z_P),
                mean_D1=mean_D1, null_D1=float(np.mean(null_mean_D1)), z_D1=float(z_D1))

results = []

# 1. Kepler multi-planet systems (log planet radii grouped by host star, k>=4)
kep_sys = {}
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    lines = [l for l in f if not l.startswith("#")]
for row in csv.DictReader(lines):
    if row["koi_disposition"] in ("CONFIRMED", "CANDIDATE") and row["koi_prad"]:
        try:
            r = float(row["koi_prad"])
            if r > 0: kep_sys.setdefault(row["kepid"], []).append(np.log(r))
        except Exception: pass
results.append(eval_groups("Kepler log(R) by star", list(kep_sys.values()), m_max=6))

# 2. US incorporated places by State (log 2023 pop, top 50 per state to avoid tiny-town noise, or all >=1000)
state_cities = {}
with open("/workspace/axiom-zero/notes/cycle74/sub-est2023.csv", encoding="latin1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "162":  # incorporated place
            try:
                pop = int(r["POPESTIMATE2023"])
                if pop >= 1000:
                    state_cities.setdefault(r["STNAME"], []).append(np.log(pop))
            except Exception: pass
results.append(eval_groups("US cities log(pop) by state", list(state_cities.values()), m_max=10))

# 3. Earthquake mainshock-aftershock clusters (USGS M>=5.5, simple greedy 30d / 100km around M>=6.5)
eqs = []
with open("/workspace/axiom-zero/notes/cycle57/usgs_m55_1973_2025.csv") as f:
    for r in csv.DictReader(f):
        try:
            t = datetime.datetime.fromisoformat(r["time"].replace("Z", "+00:00")).timestamp()
            eqs.append((t, float(r["latitude"]), float(r["longitude"]), float(r["mag"])))
        except Exception: pass
eqs.sort(key=lambda x: -x[3])  # sort by magnitude descending to seed clusters at mainshocks
used = np.zeros(len(eqs), dtype=bool)
ts = np.array([e[0] for e in eqs])
lats = np.array([e[1] for e in eqs])
lons = np.array([e[2] for e in eqs])
mags = np.array([e[3] for e in eqs])
eq_clusters = []
for i in range(len(eqs)):
    if used[i] or mags[i] < 6.5: continue
    # find events within 30 days after (or +-1d before for foreshocks) and ~1.5 deg (~150km)
    dt = ts - ts[i]
    dlat = lats - lats[i]
    dlon = (lons - lons[i]) * np.cos(np.radians(lats[i]))
    mask = (~used) & (dt >= -86400) & (dt <= 30*86400) & (dlat*dlat + dlon*dlon <= 2.25)
    idx = np.nonzero(mask)[0]
    if len(idx) >= 5:
        eq_clusters.append(mags[idx])
        used[idx] = True
results.append(eval_groups("USGS M>=5.5 eq clusters", eq_clusters, m_max=10))

# 4. Atlantic Hurricane Seasons (peak wind per storm grouped by year, 1950-2025)
hur_by_yr = {}
with open("/workspace/axiom-zero/notes/cycle76/hurdat2.txt") as f:
    cur_yr, cur_max = None, -1
    for line in f:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) >= 3 and parts[0].startswith(("AL", "EP")) and len(parts[0]) == 8:
            if cur_yr is not None and cur_yr >= 1950 and cur_max > 0:
                hur_by_yr.setdefault(cur_yr, []).append(cur_max)
            cur_yr = int(parts[0][4:8])
            cur_max = -1
        elif len(parts) >= 7:
            try:
                w = int(parts[6])
                if w > cur_max: cur_max = w
            except Exception: pass
    if cur_yr is not None and cur_yr >= 1950 and cur_max > 0:
        hur_by_yr.setdefault(cur_yr, []).append(cur_max)
results.append(eval_groups("HURDAT2 storm maxW by yr", list(hur_by_yr.values()), m_max=8))

# 5. Football league seasons (team total points grouped by league-season)
with open("/workspace/axiom-zero/notes/cycle79/matches.json") as f:
    matches = json.load(f)
# Inspect keys if needed: hg, ag, lg, s, plus team names? Let's check keys first
sample_keys = list(matches[0].keys())
print("  [matches.json keys:", sample_keys, "]")
# If team names exist, aggregate team points; else skip
ht_key = next((k for k in ["ht", "home", "HomeTeam", "h"] if k in sample_keys), None)
at_key = next((k for k in ["at", "away", "AwayTeam", "a"] if k in sample_keys), None)
if ht_key and at_key:
    pts = {}
    for m in matches:
        ls = (m["lg"], m["s"])
        d = pts.setdefault(ls, {})
        hg, ag = m["hg"], m["ag"]
        ht, at = m[ht_key], m[at_key]
        if hg > ag: d[ht] = d.get(ht, 0) + 3; d[at] = d.get(at, 0)
        elif ag > hg: d[at] = d.get(at, 0) + 3; d[ht] = d.get(ht, 0)
        else: d[ht] = d.get(ht, 0) + 1; d[at] = d.get(at, 0) + 1
    results.append(eval_groups("Football team pts by lg-yr", [list(d.values()) for d in pts.values() if len(d)>=16], m_max=10))

# 6. Novels (log word frequencies of top-50 content words per book, 15 Gutenberg books in cycle30)
pg_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle30/pg*.txt"))
book_groups = []
for pf in pg_files:
    txt = open(pf, errors="ignore").read().lower()
    words = re.findall(r"[a-z]{4,}", txt)
    if len(words) < 10000: continue
    counts = {}
    for w in words: counts[w] = counts.get(w, 0) + 1
    top50 = sorted(counts.values(), reverse=True)[:50]
    # normalize by total words so books of different lengths share the same scale (relative frequency!)
    freqs = np.log(np.array(top50, dtype=np.float64) / len(words))
    book_groups.append(freqs)
results.append(eval_groups("Books log(relfreq) top50", book_groups, m_max=10))

# 7. Collatz blocks of size 50 (log stopping times, mathematical control!)
col = np.array([int(l.split()[1]) for l in open("/workspace/axiom-zero/notes/cycle8/a006577_b.txt") if len(l.split())==2 and l.split()[0].isdigit()], dtype=np.float64)
col = col[col > 0]
nb = len(col) // 50
col_groups = [np.log(col[i*50:(i+1)*50]) for i in range(nb)]
results.append(eval_groups("Collatz log(stop) blk50", col_groups, m_max=10))

with open("/workspace/axiom-zero/notes/cycle143/ls3_results.json", "w") as f:
    json.dump(results, f, indent=2)
