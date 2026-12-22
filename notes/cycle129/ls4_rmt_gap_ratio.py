import os, glob, json, csv, re
import numpy as np

rng = np.random.default_rng(42)

def r_tilde(gaps, n_shuf=50):
    g = np.asarray(gaps, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 10:
        return None
    s1, s2 = g[:-1], g[1:]
    rt = np.minimum(s1, s2) / np.maximum(s1, s2)
    obs = float(np.mean(rt))
    se_obs = float(np.std(rt, ddof=1) / np.sqrt(len(rt)))
    # Shuffled-gap null (isolates inter-gap correlation from marginal shape & discretization)
    shufs = []
    for _ in range(n_shuf):
        gs = rng.permutation(g)
        shufs.append(float(np.mean(np.minimum(gs[:-1], gs[1:]) / np.maximum(gs[:-1], gs[1:]))))
    shuf_m = float(np.mean(shufs))
    shuf_sd = float(np.std(shufs, ddof=1))
    delta = obs - shuf_m
    z = delta / shuf_sd if shuf_sd > 0 else 0.0
    # Signed log-ratio skewness / S_inc(gaps) without detrending
    lr = np.log(s2 / s1)
    n_pos = int(np.sum(lr > 1e-12))
    n_neg = int(np.sum(lr < -1e-12))
    z_rev = (n_pos - n_neg) / np.sqrt(n_pos + n_neg) if (n_pos + n_neg) > 0 else 0.0
    return len(rt), obs, se_obs, shuf_m, delta, z, z_rev

results = []

# 1. Riemann zeros (cycle70/zeros1..5)
z_vals = []
for fn in ["zeros1", "zeros2", "zeros3", "zeros4", "zeros5"]:
    p = f"/workspace/axiom-zero/notes/cycle70/{fn}"
    if os.path.exists(p):
        with open(p) as f:
            for line in f:
                s = line.strip()
                if s:
                    try: z_vals.append(float(s.split()[0]))
                    except: pass
z_vals = np.array(z_vals)
# Use first 100k zeros (or all if smaller)
z_gaps = np.diff(z_vals[:100000])
results.append(("1. Riemann zeros (T28)", r_tilde(z_gaps, 40)))

# 2. Prime gaps (p in [10^6, 10^7], ~586k primes)
s = np.ones(10_000_001, dtype=bool); s[:2] = False
for i in range(2, int(10_000_000**0.5) + 1):
    if s[i]: s[i*i::i] = False
primes = np.flatnonzero(s)
p_sub = primes[primes >= 1_000_000]
p_gaps = np.diff(p_sub)
results.append(("2. Prime gaps 1M..10M (T10)", r_tilde(p_gaps, 30)))

# 3. Kepler multi-planet period-ratio spacings (cycle60/koi.csv)
# Group confirmed/candidate planets by kepid, require >= 3 planets, compute d(ln P)
koi_sys = {}
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    rdr = csv.DictReader(line for line in f if not line.startswith("#"))
    for row in rdr:
        disp = row.get("koi_disposition", "") or row.get("koi_pdisposition", "")
        if "FALSE POSITIVE" in disp.upper(): continue
        try:
            kid = row["kepid"]
            per = float(row["koi_period"])
            if per > 0:
                koi_sys.setdefault(kid, []).append(per)
        except: continue
# Compute within-system r_tilde pairs (no cross-system jumps!)
k_rt = []
k_gaps_all = []
for kid, pers in koi_sys.items():
    if len(pers) >= 3:
        ps = np.sort(pers)
        gs = np.diff(np.log(ps))
        if np.all(gs > 1e-6):
            k_gaps_all.append(gs)
            for a, b in zip(gs[:-1], gs[1:]):
                k_rt.append(min(a, b) / max(a, b))
k_obs = float(np.mean(k_rt))
k_se = float(np.std(k_rt, ddof=1) / np.sqrt(len(k_rt)))
# Shuffled null: shuffle gaps across all >=3 systems while preserving system lengths
flat_k = np.concatenate(k_gaps_all)
shufs_k = []
for _ in range(200):
    perm = rng.permutation(flat_k)
    rts = []
    idx = 0
    for gs in k_gaps_all:
        L = len(gs)
        sub = perm[idx:idx+L]; idx += L
        for a, b in zip(sub[:-1], sub[1:]):
            rts.append(min(a, b) / max(a, b))
    shufs_k.append(float(np.mean(rts)))
k_shuf = float(np.mean(shufs_k))
k_z = (k_obs - k_shuf) / float(np.std(shufs_k, ddof=1))
results.append(("3. Kepler d(ln P) >=3p (T24)", (len(k_rt), k_obs, k_se, k_shuf, k_obs - k_shuf, k_z, 0.0)))

# 4. US Urban Areas log-size spacings (cycle75/ua2020.csv)
ua_pops = []
with open("/workspace/axiom-zero/notes/cycle75/ua2020.csv") as f:
    rdr = csv.DictReader(f)
    for row in rdr:
        for col in ["POP", "POP20", "pop", "POPULATION"]:
            if col in row and row[col]:
                try:
                    v = float(row[col].replace(",", ""))
                    if v > 0: ua_pops.append(v)
                    break
                except: pass
ua_pops = np.sort(ua_pops)[::-1][:500]  # top 500 urban areas
ua_gaps = -np.diff(np.log(ua_pops))
results.append(("4. US Urban Areas top500 (T29)", r_tilde(ua_gaps, 200)))

# 5. CNEOS fireballs inter-event times (cycle123/fireball_live_20261219.json)
from datetime import datetime
with open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json") as f:
    fb = json.load(f)
flds = fb["fields"]
d_idx = flds.index("date")
ts_fb = []
for row in fb["data"]:
    try:
        dt = datetime.strptime(row[d_idx], "%Y-%m-%d %H:%M:%S")
        ts_fb.append(dt.timestamp())
    except: pass
ts_fb = np.sort(ts_fb)
fb_gaps = np.diff(ts_fb)
results.append(("5. CNEOS fireballs dt (T39)", r_tilde(fb_gaps, 200)))

# 6. ComCat global earthquakes M>=4.5 2025 (cycle100/glob_2025.csv)
ts_eq = []
with open("/workspace/axiom-zero/notes/cycle100/glob_2025.csv") as f:
    rdr = csv.DictReader(f)
    for row in rdr:
        try:
            t_str = row["time"].replace("Z", "+00:00")
            ts_eq.append(datetime.fromisoformat(t_str).timestamp())
        except: pass
ts_eq = np.sort(ts_eq)
eq_gaps = np.diff(ts_eq)
results.append(("6. ComCat M>=4.5 2025 dt (T38)", r_tilde(eq_gaps, 100)))

# 7. Tropical Cyclone global genesis dt (cycle89/genesis.csv)
ts_tc = []
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    rdr = csv.DictReader(f)
    cols = rdr.fieldnames
    tcol = next((c for c in cols if "time" in c.lower() or "date" in c.lower() or "iso" in c.lower()), None)
    for row in rdr:
        if tcol and row[tcol]:
            try:
                ts_tc.append(datetime.fromisoformat(row[tcol].strip().replace(" ", "T")).timestamp())
            except: pass
ts_tc = np.sort(ts_tc)
tc_gaps = np.diff(ts_tc)
results.append(("7. Tropical Cyclones dt (T35)", r_tilde(tc_gaps, 100)))

# 8. Gutenberg novel inter-occurrence gaps of "the" (cycle119/pg*.txt)
pg_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))[:10]
the_gaps = []
for fp in pg_files:
    with open(fp, errors="replace") as f:
        toks = re.findall(r"[a-z]+", f.read().lower())
    pos = np.where(np.array(toks) == "the")[0]
    if len(pos) > 50:
        the_gaps.append(np.diff(pos))
the_gaps = np.concatenate(the_gaps)
results.append(("8. Gutenberg 'the' gaps (T13)", r_tilde(the_gaps, 50)))

print("=== LS-4: Unfolding-Free RMT Gap-Ratio Spectrum <r_tilde> Across 8 Archive Domains ===")
print("Benchmarks: Poisson = 0.38629 | GOE = 0.5307 | GUE = 0.5996")
print(f"{'Domain':<32} {'N_pairs':>8} {'<r_obs>':>9} {'SE':>7} {'<r_shuf>':>9} {'Delta_r':>9} {'z_corr':>8} {'z_rev':>7}")
for name, res in results:
    if res is None:
        print(f"{name:<32}  FAILED TO LOAD")
        continue
    n, obs, se, shuf, delta, z, zrev = res
    print(f"{name:<32} {n:>8,} {obs:9.5f} {se:7.5f} {shuf:9.5f} {delta:+9.5f} {z:+8.2f} {zrev:+7.2f}")
