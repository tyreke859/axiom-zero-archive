import os, glob, json, csv, re, math
import numpy as np
from datetime import datetime

def analyze_gaps(name, gaps_list):
    # gaps_list: list of 1D arrays (so multi-system data like Kepler doesn't cross boundaries)
    u_all = []
    # 3-gap strict ordinal motif counts:
    # 0: 123 (s1<s2<s3), 1: 321 (s1>s2>s3)
    # 2: 132 (s1<s3<s2), 3: 231 (s3<s1<s2)
    # 4: 213 (s2<s1<s3), 5: 312 (s2<s3<s1)
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64)
        g = g[g > 0]
        if len(g) < 3: continue
        u_all.append(np.log(g[1:] / g[:-1]))
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    u = np.concatenate(u_all)
    n_pos = int(np.sum(u > 1e-12))
    n_neg = int(np.sum(u < -1e-12))
    z_u = (n_pos - n_neg) / math.sqrt(n_pos + n_neg) if (n_pos + n_neg) > 0 else 0.0
    skew = float(np.mean(((u - np.mean(u)) / np.std(u))**3)) if np.std(u) > 0 else 0.0

    def pair_z(a, b):
        return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    z_mono = pair_z(c123, c321)
    z_peak = pair_z(c132, c231)
    z_trgh = pair_z(c213, c312)
    chi2_3 = z_mono**2 + z_peak**2 + z_trgh**2
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    print(f"{name:<28} | N_u={len(u):>9,} z_u={z_u:+6.2f} skew={skew:+6.3f} | N3={n3:>9,} z_mono={z_mono:+6.2f} z_peak={z_peak:+6.2f} z_trgh={z_trgh:+6.2f} chi2_3={chi2_3:7.2f}")

print("=== LS-3: Signed Log-Gap-Ratio u_n & 3-Gap Ordinal Motif Irreversibility Across 7 Archive Domains ===")

# 1. Riemann zeros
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
analyze_gaps("1. Riemann zeros (100k)", [np.diff(np.array(z_vals[:100000]))])

# 2. Prime gaps up to 9e7 (5.14M primes in [1e6, 9e7])
N_LIM = 90_000_000
s = np.ones(N_LIM + 1, dtype=bool); s[:2] = False
for i in range(2, int(N_LIM**0.5) + 1):
    if s[i]: s[i*i::i] = False
primes = np.flatnonzero(s)
p_sub = primes[primes >= 1_000_000]
analyze_gaps("2. Prime gaps [1M,90M]", [np.diff(p_sub)])
# Also check primes [1e4, 1e6] and [1e6, 1e7] separately to test height dependence!
analyze_gaps("   Prime gaps [10k,1M]", [np.diff(primes[(primes>=10_000)&(primes<1_000_000)])])
analyze_gaps("   Prime gaps [1M,10M]", [np.diff(primes[(primes>=1_000_000)&(primes<10_000_000)])])

# 3. Kepler >=4-planet systems
koi_sys = {}
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    rdr = csv.DictReader(line for line in f if not line.startswith("#"))
    for row in rdr:
        disp = row.get("koi_disposition", "") or row.get("koi_pdisposition", "")
        if "FALSE POSITIVE" in disp.upper(): continue
        try:
            per = float(row["koi_period"])
            if per > 0: koi_sys.setdefault(row["kepid"], []).append(per)
        except: pass
k_gaps = [np.diff(np.log(np.sort(ps))) for ps in koi_sys.values() if len(ps) >= 4]
analyze_gaps("3. Kepler >=4p d(ln P)", k_gaps)

# 4. CNEOS fireballs
with open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json") as f:
    fb = json.load(f)
d_idx = fb["fields"].index("date")
ts_fb = np.sort([datetime.strptime(r[d_idx], "%Y-%m-%d %H:%M:%S").timestamp() for r in fb["data"] if r[d_idx]])
analyze_gaps("4. CNEOS fireballs dt", [np.diff(ts_fb)])

# 5. ComCat M>=4.5 2025
ts_eq = []
with open("/workspace/axiom-zero/notes/cycle100/glob_2025.csv") as f:
    for row in csv.DictReader(f):
        try: ts_eq.append(datetime.fromisoformat(row["time"].replace("Z", "+00:00")).timestamp())
        except: pass
analyze_gaps("5. ComCat M>=4.5 2025 dt", [np.diff(np.sort(ts_eq))])

# 6. Tropical Cyclones
ts_tc = []
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    for row in csv.DictReader(f):
        if row.get("def") == "usa":
            try: ts_tc.append(float(row["t"]))
            except: pass
analyze_gaps("6. Tropical Cyclones dt", [np.diff(np.sort(ts_tc))])

# 5b. Local 1-deg cell ComCat M>=4.5 2025 (testing E161 spatial-superposition erasure!)
eq_cells = {}
with open("/workspace/axiom-zero/notes/cycle100/glob_2025.csv") as f:
    for row in csv.DictReader(f):
        try:
            t = datetime.fromisoformat(row["time"].replace("Z", "+00:00")).timestamp()
            lat = int(math.floor(float(row["latitude"])))
            lon = int(math.floor(float(row["longitude"])))
            eq_cells.setdefault((lat, lon), []).append(t)
        except: pass
local_eq_gaps = [np.diff(np.sort(ts)) for ts in eq_cells.values() if len(ts) >= 4]
analyze_gaps("5b. ComCat 1-deg local dt", local_eq_gaps)

# 7. Gutenberg "the" gaps
pg_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))[:10]
the_gaps = []
for fp in pg_files:
    with open(fp, errors='replace') as f:
        toks = re.findall(r"[a-z]+", f.read().lower())
    pos = np.where(np.array(toks) == "the")[0]
    if len(pos) > 50: the_gaps.append(np.diff(pos))
analyze_gaps("7. Gutenberg 'the' gaps", the_gaps)
