import os, glob, csv, json, re, datetime
import numpy as np

def renyi_P(vals, m_max=10):
    x = np.sort(np.asarray(vals, dtype=np.float64))[::-1]
    n = len(x)
    if n < 4: return np.nan, np.nan
    m = min(m_max, n - 1)
    ks = np.arange(1, m + 1, dtype=np.float64)
    D = ks * (x[:m] - x[1:m+1])
    denom = np.mean(D[1:])
    if denom <= 1e-12: return np.nan, float(D[0])
    return float(D[0] / denom), float(D[0])

def eval_groups(name, groups, m_max=10, n_perm=200, seed=42):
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
    null_med_P = np.array(null_med_P); null_mean_D1 = np.array(null_mean_D1)
    z_P = (med_P - np.mean(null_med_P)) / (np.std(null_med_P) + 1e-12)
    z_D1 = (mean_D1 - np.mean(null_mean_D1)) / (np.std(null_mean_D1) + 1e-12)
    print(f"{name:<30} G={len(groups):>4} N={len(pool):>6} | medP={med_P:.3f} vs {np.mean(null_med_P):.3f} (dP={med_P-np.mean(null_med_P):+.3f}, z={z_P:+6.2f}) | D1={mean_D1:.3f} vs {np.mean(null_mean_D1):.3f} (z={z_D1:+6.2f})")
    return dict(name=name, n_groups=len(groups), n_items=len(pool), med_P=med_P, null_med_P=float(np.mean(null_med_P)),
                delta_P=float(med_P - np.mean(null_med_P)), z_P=float(z_P), mean_D1=mean_D1, null_D1=float(np.mean(null_mean_D1)), z_D1=float(z_D1))

results = []

# 1. UNCONDITIONAL single-linkage earthquake clustering (ZERO M>=6.5 seed bias!)
# All USGS M>=5.5 events (1973-2025): link two events if |dt| <= 10 days and dist <= 100 km
eqs = []
with open("/workspace/axiom-zero/notes/cycle57/usgs_m55_1973_2025.csv") as f:
    for r in csv.DictReader(f):
        try:
            t = datetime.datetime.fromisoformat(r["time"].replace("Z", "+00:00")).timestamp()
            eqs.append((t, float(r["latitude"]), float(r["longitude"]), float(r["mag"])))
        except Exception: pass
eqs.sort(key=lambda x: x[0])  # time-sorted!
n_eq = len(eqs)
parent = list(range(n_eq))
def find(i):
    while parent[i] != i:
        parent[i] = parent[parent[i]]
        i = parent[i]
    return i
def union(i, j):
    ri, rj = find(i), find(j)
    if ri != rj: parent[ri] = rj

DT_MAX = 10 * 86400.0
DEG_MAX2 = (100.0 / 111.0) ** 2
for i in range(n_eq):
    ti, lati, loni, _ = eqs[i]
    coslat = np.cos(np.radians(lati))
    j = i + 1
    while j < n_eq and eqs[j][0] - ti <= DT_MAX:
        dlat = eqs[j][1] - lati
        if abs(dlat) <= 1.0:
            dlon = (eqs[j][2] - loni) * coslat
            if dlon > 180: dlon -= 360
            elif dlon < -180: dlon += 360
            if dlat*dlat + dlon*dlon <= DEG_MAX2:
                union(i, j)
        j += 1

clusters = {}
for i in range(n_eq):
    clusters.setdefault(find(i), []).append(eqs[i][3])
eq_uncond = [c for c in clusters.values() if len(c) >= 5]
results.append(eval_groups("USGS M>=5.5 UNCOND clusters", eq_uncond, m_max=10))

# Also check M>=5.5 unconditional clusters with k>=8 (larger aftershock sequences)
eq_uncond8 = [c for c in clusters.values() if len(c) >= 8]
results.append(eval_groups("USGS M>=5.5 UNCOND (k>=8)", eq_uncond8, m_max=10))

# 2. Football league seasons from cycle79 CSVs (HomeTeam, AwayTeam, FTHG, FTAG)
fb_csvs = sorted(glob.glob("/workspace/axiom-zero/notes/cycle79/*.csv"))
fb_groups = []
for cf in fb_csvs:
    pts = {}
    with open(cf, errors="ignore") as f:
        rd = csv.DictReader(f)
        if not rd.fieldnames or "HomeTeam" not in rd.fieldnames or "FTHG" not in rd.fieldnames:
            continue
        for r in rd:
            try:
                ht, at = r["HomeTeam"], r["AwayTeam"]
                hg, ag = int(r["FTHG"]), int(r["FTAG"])
                if hg > ag: pts[ht] = pts.get(ht,0)+3; pts[at] = pts.get(at,0)
                elif ag > hg: pts[at] = pts.get(at,0)+3; pts[ht] = pts.get(ht,0)
                else: pts[ht] = pts.get(ht,0)+1; pts[at] = pts.get(at,0)+1
            except Exception: pass
    if len(pts) >= 16:
        fb_groups.append(list(pts.values()))
results.append(eval_groups("Football team pts by lg-yr", fb_groups, m_max=10))

# 3. Books (cycle119/pg*.txt, log relative freq of top-50 content words len>=4)
pg_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))[:30]
book_groups = []
for pf in pg_files:
    txt = open(pf, errors="ignore").read().lower()
    words = re.findall(r"[a-z]{4,}", txt)
    if len(words) < 10000: continue
    counts = {}
    for w in words: counts[w] = counts.get(w, 0) + 1
    top50 = sorted(counts.values(), reverse=True)[:50]
    book_groups.append(np.log(np.array(top50, dtype=np.float64) / len(words)))
results.append(eval_groups("Books log(relfreq) top50", book_groups, m_max=10))

# 4. Collatz blocks of 50 (log stopping times, mathematical control!)
col = np.array([int(l.split()[1]) for l in open("/workspace/axiom-zero/notes/cycle8/a006577_b.txt") if len(l.split())==2 and l.split()[0].isdigit()], dtype=np.float64)
col = col[col > 0]
nb = len(col) // 50
results.append(eval_groups("Collatz log(stop) blk50", [np.log(col[i*50:(i+1)*50]) for i in range(nb)], m_max=10))

# 5. Also quick check of Riemann zeros at N=32768 for LS-2!
with open("/workspace/axiom-zero/notes/cycle70/zeros1") as f:
    z_sp = np.diff([float(l.strip()) for l in f if l.strip()])[:32768]
rng = np.random.default_rng(123)
def pm(x):
    pk = np.nonzero((x[1:-1] > x[:-2]) & (x[1:-1] > x[2:]))[0] + 1
    L = np.diff(pk).astype(np.float64); v = np.var(L, ddof=1)
    def lam(m):
        nb = len(L)//m; s = L[:nb*m].reshape(nb, m).sum(axis=1)
        return float(np.var(s, ddof=1)/(m*v))
    return float(np.mean(L)), lam(4), lam(16), lam(64)
def iaaft(x, n_iter=25):
    xs = np.sort(x); amp = np.abs(np.fft.rfft(x)); y = rng.permutation(x)
    for _ in range(n_iter):
        fy = np.fft.rfft(y); y = np.fft.irfft(amp * np.exp(1j*np.angle(fy)), n=len(x))
        y = xs[np.argsort(np.argsort(y))]
    return y
obs_r = pm(z_sp)
surrs = np.array([pm(iaaft(z_sp)) for _ in range(30)])
print("\n--- RIEMANN ZEROS N=32768 PEAK RIGIDITY vs IAAFT (30 surr) ---")
for idx, lbl in enumerate(["E[L]", "L4", "L16", "L64"]):
    m, sd = np.mean(surrs[:, idx]), np.std(surrs[:, idx])
    z = (obs_r[idx] - m) / (sd + 1e-12)
    print(f"  {lbl}: obs={obs_r[idx]:.4f} vs IAAFT={m:.4f} ± {sd:.4f} (z={z:+.2f})")

with open("/workspace/axiom-zero/notes/cycle143/ls3_deep_results.json", "w") as f:
    json.dump(results, f, indent=2)
