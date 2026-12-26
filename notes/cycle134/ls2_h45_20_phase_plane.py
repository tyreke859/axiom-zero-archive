import csv, glob, gzip, math, os, re
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

# =========================================================================
# LS-2 (Cycle 134): H45.20 — The 2D (Delta_r_marg, Delta_r_ord) Phase Plane
#   Exact additive decomposition:
#     r_obs      = <min(g_i, g_{i+1}) / max(g_i, g_{i+1})>
#     r_gap_perm = E[r] over random permutations of the gap multiset {g_i}
#     r_exp      = 2 ln 2 - 1 = 0.3862943611198906 (exact Poisson / i.i.d. Exp)
#     Delta_r_marg = r_gap_perm - r_exp   (pure marginal gap-shape repulsion/clustering)
#     Delta_r_ord  = r_obs - r_gap_perm   (pure consecutive-gap ordering correlation)
#     Delta_r_tot  = r_obs - r_exp = Delta_r_marg + Delta_r_ord
# =========================================================================

R_EXP = 2.0 * math.log(2.0) - 1.0 # 0.3862943611198906

def gap_decomp(gaps_list, rng, n_perm=30):
    # gaps_list: list of 1D arrays of positive gaps (one per sequence/cell)
    obs_num = 0.0; obs_den = 0
    perm_num = 0.0; perm_den = 0
    rho_num = 0.0; rho_den = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64)
        g = g[g > 0]
        if len(g) < 5: continue
        r = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
        obs_num += float(np.sum(r)); obs_den += len(r)
        # Lag-1 Spearman/Pearson on log(g) or raw g
        if np.std(g[:-1]) > 0 and np.std(g[1:]) > 0:
            c = float(np.corrcoef(g[:-1], g[1:])[0, 1])
            rho_num += c * (len(g) - 1); rho_den += (len(g) - 1)
        for _ in range(n_perm):
            gp = rng.permutation(g)
            rp = np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])
            perm_num += float(np.sum(rp)); perm_den += len(rp)
    r_obs = obs_num / obs_den
    r_gp = perm_num / perm_den
    rho1 = rho_num / rho_den if rho_den > 0 else 0.0
    return {
        "n_pairs": obs_den,
        "r_obs": r_obs,
        "r_gp": r_gp,
        "dmarg": r_gp - R_EXP,
        "dord": r_obs - r_gp,
        "dtot": r_obs - R_EXP,
        "rho1": rho1,
    }

rng = np.random.default_rng(13403)
rows = []

# 1. Synthetic References: Poisson, Gamma(k=3) renewal, GUE-like (from zeros)
g_pois = rng.exponential(1.0, size=20000)
rows.append(("Ref: Poisson (i.i.d. Exp)", gap_decomp([g_pois], rng)))
g_gam = rng.gamma(3.0, 1.0, size=20000)
rows.append(("Ref: Gamma(k=3) Renewal", gap_decomp([g_gam], rng)))

# 2. Riemann Zeta Zeros (Odlyzko zeros1..zeros5)
z_gaps = []
for fn in ["zeros1", "zeros2", "zeros3", "zeros4", "zeros5"]:
    fp = f"/workspace/axiom-zero/notes/cycle70/{fn}"
    if os.path.exists(fp):
        vals = []
        with open(fp) as f:
            for line in f:
                s = line.strip()
                if not s: continue
                try: vals.append(float(s))
                except: pass
        if len(vals) > 100:
            z_gaps.append(np.diff(np.array(vals[:10000], dtype=np.float64)))
rows.append(("T24: Riemann Zeros (zeros1-5)", gap_decomp(z_gaps, rng)))

# 3. Primes up to 1,000,000 (sieve) & Primes mod 4
N_max = 1000000
sieve = np.ones(N_max + 1, dtype=bool)
sieve[:2] = False
for i in range(2, int(N_max**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
primes = np.nonzero(sieve)[0].astype(np.float64)
# Take primes >= 10000 so mean spacing is relatively smooth
p_hi = primes[primes >= 10000]
rows.append(("T24: Primes [10^4..10^6]", gap_decomp([np.diff(p_hi)], rng)))
p_1m4 = p_hi[(p_hi.astype(np.int64) % 4) == 1]
rows.append(("T24: Primes == 1 mod 4", gap_decomp([np.diff(p_1m4)], rng)))

# 4. Collatz high-stopping-time integers (n in [10000, 100000], steps > 90th pct)
memo = {1: 0}
def csteps(n):
    path = []
    x = n
    while x not in memo:
        path.append(x)
        x = x // 2 if x % 2 == 0 else 3 * x + 1
    d = memo[x]
    for v in reversed(path):
        d += 1
        if v <= 500000: memo[v] = d
    return d
ns = np.arange(10000, 100001)
st_arr = np.array([csteps(int(n)) for n in ns])
thr90 = np.percentile(st_arr, 90)
col_hi = ns[st_arr >= thr90].astype(np.float64)
rows.append(("T04: Collatz top-10% steps", gap_decomp([np.diff(col_hi)], rng)))

# 5. ComCat 2000-2025 M>=4.5 (L=1 deg cells)
t0 = datetime(2000, 1, 1, tzinfo=timezone.utc)
cc_cells = defaultdict(list)
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_20*.csv")):
    with open(fp) as f:
        for row in csv.DictReader(f):
            try:
                lat = float(row["latitude"]); lon = float(row["longitude"])
                tsec = (datetime.fromisoformat(row["time"].replace("Z","+00:00")) - t0).total_seconds()
                cc_cells[(int(math.floor(lat)), int(math.floor(lon)))].append(tsec)
            except: continue
cc_gaps = [np.diff(np.sort(v)) for v in cc_cells.values() if len(v) >= 10]
rows.append(("T38: ComCat M>=4.5 (L=1 deg)", gap_decomp(cc_gaps, rng, n_perm=15)))

# 6. IBTrACS USA>=34kt (1980-2025, +/-3h jitter)
t0_ib = datetime(1980, 1, 1, tzinfo=timezone.utc)
ib_u34 = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    r = csv.DictReader(f); next(r)
    for row in r:
        if row.get("TRACK_TYPE","").strip() != "main": continue
        sid = row["SID"].strip()
        if sid in ib_u34: continue
        try:
            uw = float(row.get("USA_WIND","").strip())
            if uw >= 34.0:
                dt = datetime.strptime(row["ISO_TIME"].strip(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
                ib_u34[sid] = (dt - t0_ib).total_seconds() / 86400.0
        except: continue
ib_t = np.sort(np.array(list(ib_u34.values())) + rng.uniform(-0.125, 0.125, len(ib_u34)))
rows.append(("T35: IBTrACS USA>=34kt", gap_decomp([np.diff(ib_t)], rng)))

# 7. Sunspot Group Births (notes/cycle97/groups.npz: R[:,0] is year/day? Let's check!)
npz = np.load("/workspace/axiom-zero/notes/cycle97/groups.npz", allow_pickle=True)
R = npz["R"]; G = npz["G"]
first_t = {}
for i in range(len(G)):
    g = str(G[i]); t = float(R[i, 0])
    if g not in first_t or t < first_t[g]:
        first_t[g] = t
sun_t = np.sort(np.array(list(first_t.values()), dtype=np.float64))
sun_t = np.sort(sun_t + rng.uniform(-0.5, 0.5, len(sun_t)))
rows.append(("T36: Sunspot Group Births", gap_decomp([np.diff(sun_t)], rng)))

# 8. Proteomes (E. coli: G, I, L, C, P) — relative to exact Poisson AND seq-perm
CODON = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G',
}
def load_prots(fna_path, max_n=1500):
    prots = []
    seq = []
    with open(fna_path) as f:
        for line in f:
            if line.startswith(">"):
                if seq:
                    s = "".join(seq).upper()
                    aa = "".join(CODON.get(s[i:i+3], "") for i in range(0, len(s)-2, 3)).split("*")[0]
                    if len(aa) >= 100: prots.append(aa)
                    seq = []
                    if len(prots) >= max_n: break
            else:
                seq.append(line.strip())
    return prots

ecoli = load_prots("/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna", 1500)
for aa in ["G", "I", "L", "C", "P"]:
    gl = []
    for p in ecoli:
        idx = [i for i, ch in enumerate(p) if ch == aa]
        if len(idx) >= 6: gl.append(np.diff(idx))
    rows.append((f"T08: E.coli AA={aa} (raw gaps)", gap_decomp(gl, rng, n_perm=15)))

# 9. Wuthering Heights top 15 content words
with open("/workspace/axiom-zero/notes/cycle119/pg768.txt", errors="ignore") as f:
    words = re.findall(r"[a-z]+", f.read().lower())
from collections import Counter
wc = Counter(words)
cws = [w for w, c in wc.most_common(300) if len(w) >= 5 and c >= 100 and w not in ("there","their","which","would","could","should","about","after","before","never","other","where","while","again","through","being","under","between","without","against")][:15]
pm = defaultdict(list)
for i, w in enumerate(words):
    if w in cws: pm[w].append(i)
rows.append(("T13: Wuthering Heights words", gap_decomp([np.diff(pm[w]) for w in cws], rng)))

print(f"{'System':32s} | {'N_pairs':>8s} | {'r_obs':>7s} | {'r_gp':>7s} | {'d_marg':>8s} | {'d_ord':>8s} | {'rho_1':>7s} | Quadrant")
print("-" * 105)
for name, st in rows:
    dm, do = st["dmarg"], st["dord"]
    if abs(do) < 0.003: quad = "Renewal axis"
    elif dm > 0 and do < 0: quad = "Q4: Rigid (+,-)"
    elif dm <= 0 and do > 0: quad = "Q2: Bursty (-,+)"
    elif dm > 0 and do > 0: quad = "Q1: Rep+Pers (+,+)"
    else: quad = "Q3: Clust+Anti (-,-)"
    print(f"{name:32s} | {st['n_pairs']:8d} | {st['r_obs']:.5f} | {st['r_gp']:.5f} | {dm:+.5f} | {do:+.5f} | {st['rho1']:+.4f} | {quad}")
