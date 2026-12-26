import csv, math
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

# =========================================================================
# Verification & Disconfirmation Script (Cycle 134)
#   V1: F1 SH Peak MJO-Active vs Quiet: 1000-rep year-shuffle p-value,
#       ROMI SH Peak check, WMO_WIND/WMO_PRES SH Peak MJO check, MJO Phase
#   V2: LS-1c Sunspot group births blind thinning (p = 1.0 -> 0.02)
#   V3: LS-2 Primes mod-6 Cramér control & discrete-null check for Collatz/Primes
# =========================================================================

def motif_counts_s(g):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 4: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3)))
    c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2)))
    c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3)))
    c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    d = np.diff(g)
    return np.array([c123, c321, c132, c231, c213, c312], dtype=np.float64), int(np.sum(d > 0)), int(np.sum(d < 0))

def stats_from_cm(cm, npos, nneg):
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(cm[0], cm[1]), pz(cm[2], cm[3]), pz(cm[4], cm[5])
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = float(np.sum(cm))
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return n3, chi2, a3, sinc, (zm, zp, zt)

rng = np.random.default_rng(13405)

# --- Load OMI & ROMI ---
omi = {}
with open("/workspace/axiom-zero/notes/cycle134/omi_7921.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 7: omi[(int(p[0]), int(p[1]), int(p[2]))] = (float(p[4]), float(p[5]), float(p[6]))
with open("/workspace/axiom-zero/notes/cycle134/omi_9126.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 6:
            k = (int(p[0]), int(p[1]), int(p[2]))
            if k not in omi: omi[k] = (float(p[3]), float(p[4]), float(p[5]))
romi = {}
with open("/workspace/axiom-zero/notes/cycle134/romi.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 7: romi[(int(p[0]), int(p[1]), int(p[2]))] = (float(p[4]), float(p[5]), float(p[6]))

# --- Load IBTrACS ---
t0 = datetime(1980, 1, 1, tzinfo=timezone.utc)
storms = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    r = csv.DictReader(f); next(r)
    for row in r:
        if row.get("TRACK_TYPE","").strip() != "main": continue
        sid = row["SID"].strip()
        try: dt = datetime.strptime(row["ISO_TIME"].strip(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        except: continue
        td = (dt - t0).total_seconds() / 86400.0
        def pf(k):
            try: return float(row.get(k,"").strip())
            except: return math.nan
        uw, ww, wp = pf("USA_WIND"), pf("WMO_WIND"), pf("WMO_PRES")
        if sid not in storms:
            storms[sid] = {"u34": None, "w34": None, "wp1004": None}
        if storms[sid]["u34"] is None and not math.isnan(uw) and uw >= 34.0: storms[sid]["u34"] = (td, dt)
        if storms[sid]["w34"] is None and not math.isnan(ww) and ww >= 34.0: storms[sid]["w34"] = (td, dt)
        if storms[sid]["wp1004"] is None and not math.isnan(wp) and wp <= 1004.0: storms[sid]["wp1004"] = (td, dt)

print("=== V1: SH Peak (Dec-Mar) MJO Verification ===")
def eval_sh_mjo(key, idx_dict, label, M=100):
    evs = []
    for s in storms.values():
        if s[key] is None: continue
        td, dt = s[key]
        val = idx_dict.get((dt.year, dt.month, dt.day))
        if val is not None:
            evs.append((td, dt.year, dt.month, dt.day, val[2]))
    evs.sort(key=lambda x: x[0])
    times = np.array([e[0] for e in evs])
    amps = np.array([e[4] for e in evs])
    months = np.array([e[2] for e in evs])
    # Average over M jitter draws
    res_act = [np.zeros(6), 0.0, 0.0]
    res_qui = [np.zeros(6), 0.0, 0.0]
    for _ in range(M):
        tj = times + rng.uniform(-0.125, 0.125, len(times))
        ord_i = np.argsort(tj)
        ts = tj[ord_i]; am = amps[ord_i]; mo = months[ord_i]
        g = np.diff(ts)
        for i in range(len(g) - 2):
            if mo[i] not in (12, 1, 2, 3): continue
            m_amp = 0.25 * (am[i] + am[i+1] + am[i+2] + am[i+3])
            tgt = res_act if m_amp >= 1.0 else res_qui
            s1, s2, s3 = g[i], g[i+1], g[i+2]
            if s1 < s2 < s3: tgt[0][0] += 1
            elif s1 > s2 > s3: tgt[0][1] += 1
            elif s1 < s3 < s2: tgt[0][2] += 1
            elif s3 < s1 < s2: tgt[0][3] += 1
            elif s2 < s1 < s3: tgt[0][4] += 1
            elif s2 < s3 < s1: tgt[0][5] += 1
            if s2 > s1: tgt[1] += 1
            elif s2 < s1: tgt[2] += 1
    sa = stats_from_cm(res_act[0]/M, res_act[1]/M, res_act[2]/M)
    sq = stats_from_cm(res_qui[0]/M, res_qui[1]/M, res_qui[2]/M)
    print(f"{label:28s} | Active: n3={sa[0]:5.1f} chi2={sa[1]:5.2f} A3={sa[2]:.4f} S={sa[3]:+.4f} | Quiet: n3={sq[0]:5.1f} chi2={sq[1]:5.2f} A3={sq[2]:.4f} S={sq[3]:+.4f}")

eval_sh_mjo("u34", omi,  "USA>=34kt + OMI (1980-2025)")
eval_sh_mjo("u34", romi, "USA>=34kt + ROMI (1991-2025)")
eval_sh_mjo("w34", omi,  "WMO>=34kt + OMI (1980-2025)")
eval_sh_mjo("wp1004", omi, "WMO_PRES<=1004 + OMI")

# Year-permutation null for SH Peak USA>=34kt + OMI Active-Quiet difference
# Fix one representative jittered sequence (or 10 draws) and shuffle OMI years 1000 times
evs = sorted([(s["u34"][0], s["u34"][1].year, s["u34"][1].month, s["u34"][1].day) for s in storms.values() if s["u34"] is not None])
years_avail = sorted(set(y for (y, m, d) in omi.keys() if 1980 <= y <= 2025))
# Precompute 3-gap motif type & sign for each SH-peak triplet on 1 jitter draw (and verify stability)
times = np.array([e[0] for e in evs])
tj = times + rng.uniform(-0.125, 0.125, len(times))
ord_i = np.argsort(tj)
ts = tj[ord_i]
g = np.diff(ts)
sh_idx = []
for i in range(len(g) - 2):
    if evs[ord_i[i]][2] not in (12, 1, 2, 3): continue
    s1, s2, s3 = g[i], g[i+1], g[i+2]
    if s1 < s2 < s3: mt = 0
    elif s1 > s2 > s3: mt = 1
    elif s1 < s3 < s2: mt = 2
    elif s3 < s1 < s2: mt = 3
    elif s2 < s1 < s3: mt = 4
    elif s2 < s3 < s1: mt = 5
    else: continue
    sgn = 1 if s2 > s1 else -1
    ev4 = [evs[ord_i[i+k]] for k in range(4)]
    sh_idx.append((mt, sgn, ev4))

def eval_year_map(ymap):
    ca = np.zeros(6); cq = np.zeros(6); spa = 0; sna = 0; spq = 0; snq = 0
    for mt, sgn, ev4 in sh_idx:
        vals = [omi.get((ymap[y], m, min(d, 28 if m==2 else d)), (0,0,1.0))[2] for (_, y, m, d) in ev4]
        if 0.25 * sum(vals) >= 1.0:
            ca[mt] += 1
            if sgn > 0: spa += 1
            else: sna += 1
        else:
            cq[mt] += 1
            if sgn > 0: spq += 1
            else: snq += 1
    sa = stats_from_cm(ca, spa, sna); sq = stats_from_cm(cq, spq, snq)
    return sa[1], sa[2] - sq[2], sa[3] - sq[3]

id_map = {y: y for y in years_avail}
obs_chi2, obs_da3, obs_ds = eval_year_map(id_map)
ge_chi2 = 0; ge_da3 = 0; ge_ds = 0
N_PERM = 1000
for _ in range(N_PERM):
    perm_y = rng.permutation(years_avail)
    ym = {y: int(py) for y, py in zip(years_avail, perm_y)}
    c2, da3, ds = eval_year_map(ym)
    if c2 >= obs_chi2: ge_chi2 += 1
    if da3 >= obs_da3: ge_da3 += 1
    if ds >= obs_ds: ge_ds += 1
print(f"SH Peak OMI Year-Shuffle Null (N={N_PERM}): obs chi2_act={obs_chi2:.2f} (p={ge_chi2/N_PERM:.4f}), dA3={obs_da3:+.4f} (p={ge_da3/N_PERM:.4f}), dS_inc={obs_ds:+.4f} (p={ge_ds/N_PERM:.4f})")

# --- V2: Sunspot Group Births Blind Thinning (LS-1c) ---
print("\n=== V2: Sunspot Group Births Blind Thinning (T36) ===")
npz = np.load("/workspace/axiom-zero/notes/cycle97/groups.npz", allow_pickle=True)
R = npz["R"]; G = npz["G"]
first_t = {}
for i in range(len(G)):
    g = str(G[i]); t = float(R[i, 0])
    if g not in first_t or t < first_t[g]:
        first_t[g] = t
sun_births = np.sort(np.array(list(first_t.values()), dtype=np.float64))
print(f"Sunspot births N={len(sun_births)}, min_t={sun_births[0]:.1f}, max_t={sun_births[-1]:.1f}")
for p in [1.0, 0.5, 0.25, 0.1, 0.05, 0.02]:
    reps = 40
    cm_sum = np.zeros(6); npos_s = 0.0; nneg_s = 0.0
    for _ in range(reps):
        sub = sun_births[rng.random(len(sun_births)) < p] if p < 1.0 else sun_births
        tj = np.sort(sub + rng.uniform(-0.5, 0.5, len(sub)))
        res = motif_counts_s(np.diff(tj))
        if res is not None:
            cm_sum += res[0]; npos_s += res[1]; nneg_s += res[2]
    n3, chi2, a3, sinc, _ = stats_from_cm(cm_sum/reps, npos_s/reps, nneg_s/reps)
    print(f"  p={p:4.2f} | n3={n3:7.1f} | chi2_mc={chi2:6.2f} | A3_mc={a3:.4f} | S_inc={sinc:+.4f}")

# --- V3: LS-2 Primes Mod-6 Cramér Control & Discrete Null Check ---
print("\n=== V3: Primes Mod-6 Cramér Control (LS-2 Disconfirmation) ===")
def gap_ord(g, rng, n_perm=30):
    g = np.asarray(g, dtype=np.float64)
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    r_gp = float(np.mean([np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])) for gp in (rng.permutation(g) for _ in range(n_perm))]))
    rho1 = float(np.corrcoef(g[:-1], g[1:])[0, 1])
    return r_obs, r_gp, r_obs - r_gp, rho1

N_max = 1000000
sieve = np.ones(N_max + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(N_max**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
primes = np.nonzero(sieve)[0]
p_hi = primes[primes >= 10000]
ro, rgp, dord, rho1 = gap_ord(np.diff(p_hi), rng)
print(f"Real Primes [10^4..10^6]  | r_obs={ro:.5f} | r_gp={rgp:.5f} | d_ord={dord:+.5f} | rho1={rho1:+.4f}")

# Mod-6 Cramér model: integers in [10^4..10^6] == 1 or 5 mod 6, kept independently with prob 3 / ln(n)
cand = np.arange(10000, N_max + 1)
cand6 = cand[(cand % 6 == 1) | (cand % 6 == 5)]
probs6 = 3.0 / np.log(cand6)
syn6 = cand6[rng.random(len(cand6)) < probs6]
ro6, rgp6, dord6, rho6 = gap_ord(np.diff(syn6), rng)
print(f"Mod-6 Cramér Model        | r_obs={ro6:.5f} | r_gp={rgp6:.5f} | d_ord={dord6:+.5f} | rho1={rho6:+.4f}")

# Mod-30 Cramér model: integers coprime to 30, kept with prob (30/8) / ln(n)
cand30 = cand[(cand % 2 != 0) & (cand % 3 != 0) & (cand % 5 != 0)]
probs30 = (30.0 / 8.0) / np.log(cand30)
syn30 = cand30[rng.random(len(cand30)) < probs30]
ro30, rgp30, dord30, rho30 = gap_ord(np.diff(syn30), rng)
print(f"Mod-30 Cramér Model       | r_obs={ro30:.5f} | r_gp={rgp30:.5f} | d_ord={dord30:+.5f} | rho1={rho30:+.4f}")

# Mod-210 Cramér model: coprime to 210 (phi=48), kept with prob (210/48) / ln(n)
cand210 = cand[(cand % 2 != 0) & (cand % 3 != 0) & (cand % 5 != 0) & (cand % 7 != 0)]
probs210 = (210.0 / 48.0) / np.log(cand210)
syn210 = cand210[rng.random(len(cand210)) < probs210]
ro210, rgp210, dord210, rho210 = gap_ord(np.diff(syn210), rng)
print(f"Mod-210 Cramér Model      | r_obs={ro210:.5f} | r_gp={rgp210:.5f} | d_ord={dord210:+.5f} | rho1={rho210:+.4f}")

# Pure Cramér (all integers, prob 1/ln(n))
syn1 = cand[rng.random(len(cand)) < (1.0 / np.log(cand))]
ro1, rgp1, dord1, rho1_c = gap_ord(np.diff(syn1), rng)
print(f"Pure Cramér (mod 1)       | r_obs={ro1:.5f} | r_gp={rgp1:.5f} | d_ord={dord1:+.5f} | rho1={rho1_c:+.4f}")
