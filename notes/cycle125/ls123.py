import csv, glob, json, math, re
from collections import Counter, defaultdict
from datetime import datetime
import numpy as np
from scipy import stats

def s_inc_tau(x):
    dx = np.diff(x)
    pos = int((dx > 0).sum()); neg = int((dx < 0).sum()); nz = pos + neg
    S = (pos - neg) / (2.0 * nz) if nz > 0 else 0.0
    zS = S / (0.5 / math.sqrt(nz)) if nz > 0 else 0.0
    tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
    tau = float(tr.mean())
    se_tau = float(tr.std(ddof=1) / math.sqrt(len(tr))) if len(tr) > 1 else 1.0
    zT = tau / se_tau if se_tau > 0 else 0.0
    sk = float(stats.skew(dx)) if len(dx) > 2 else 0.0
    return S, zS, tau, zT, sk, nz

# =====================================================================
# BONUS CHECK FOR FU-1: Stationary 2005-2025 ComCat sub-era
# =====================================================================
print("=== FU-1 BONUS: Stationary ComCat 2005-2025 (excluding 2000-2004 jump) ===")
rows = []
for fn in sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv")):
    with open(fn, newline="", errors="ignore") as f:
        for row in csv.DictReader(f):
            try:
                m = float(row["mag"])
                if m < 5.0: continue
                dt_obj = datetime.fromisoformat(row["time"].replace("Z", "+00:00"))
                if dt_obj.year < 2005: continue
                rows.append((dt_obj.timestamp()/86400.0, float(row["latitude"]), float(row["longitude"]), m))
            except Exception:
                continue
rows.sort(key=lambda x: x[0])
arr = np.array(rows)
t, la, lo, m = arr[:,0], arr[:,1], arr[:,2], arr[:,3]
keys = np.floor(la/0.25).astype(np.int64)*1000000 + np.floor(lo/0.25).astype(np.int64)
o = np.argsort(keys, kind="mergesort")
sk, st, sm = keys[o], t[o], m[o]
bnds = np.flatnonzero(np.diff(sk) != 0) + 1
dms, dts, Ns = [], [], []
for s, e in zip(np.concatenate(([0], bnds)), np.concatenate((bnds, [len(sk)]))):
    if e - s >= 2:
        dms.append(np.diff(sm[s:e])); dts.append(np.diff(st[s:e])); Ns.append(np.full(e-s-1, e-s))
dms = np.concatenate(dms); dts = np.concatenate(dts); Ns = np.concatenate(Ns)
def s_only(x):
    p=int((x>0).sum()); n=int((x<0).sum()); nz=p+n
    S=(p-n)/(2.0*nz) if nz else 0.0
    return S, S/(0.5/math.sqrt(nz)) if nz else 0.0, nz
for lbl, mk in [("ALL", np.ones(len(dms), bool)), ("N<=9", Ns<=9), ("N>=20", Ns>=20),
                ("<1h", dts<1/24), ("1-24h", (dts>=1/24)&(dts<1)), ("1-7d", (dts>=1)&(dts<7)), (">7d", dts>=7), (">30d", dts>=30)]:
    S, z, nz = s_only(dms[mk])
    print(f"  2005-2025 {lbl:6s}: S={S:+.5f} (z={z:+6.2f}, nz={nz:5d})")

# =====================================================================
# LS-1: T45 x T04 x T44 — Exact n -> -n 2-adic Conjugation Theorem
# =====================================================================
print("\n=== LS-1: Exact n -> -n 2-adic Conjugation Theorem (V_K on Z / 2^(K+1) Z) ===")
def v2_step_sum(n_arr, a, b, K):
    # Compute V_K(n) = sum_{j=0}^{K-1} nu_2_step(T^j(n)) on exact 2-adic residues:
    # Compressed Collatz step: if x even -> x//2 (adds 1 to valuation count); if x odd -> (a*x+b)//2 (adds 0)
    # Wait: define V_K(n) = number of odd steps in K compressed steps (equiv to K - #even steps),
    # which depends ONLY on n mod 2^K!
    x = n_arr.copy()
    odd_cnt = np.zeros_like(x, dtype=np.int64)
    for _ in range(K):
        odd = (x & 1) == 1
        odd_cnt += odd
        x = np.where(odd, (a * x + b) >> 1, x >> 1)
    return odd_cnt.astype(np.float64)

K = 14  # period = 2^14 = 16384 (exact full period!)
period = 1 << K
n_full = np.arange(period, dtype=np.int64)
# Note: on the cyclic ring Z/2^K Z, wrap around to include the pair (period-1, 0) for exact periodicity!
def cyclic_stats(v):
    dv = np.diff(np.append(v, v[0]))
    pos = int((dv > 0).sum()); neg = int((dv < 0).sum()); nz = pos + neg
    S = (pos - neg) / (2.0 * nz) if nz else 0.0
    dv2 = np.append(dv, dv[0])
    tr = np.sign(dv2[:-1]) * dv2[1:] - dv2[:-1] * np.sign(dv2[1:])
    return S, float(tr.mean()), nz

print(f"  Full exact 2-adic period Z/2^{K}Z (N={period}):")
for a in [3, 5, 7]:
    for b in [1, 5]:
        vp = v2_step_sum(n_full, a, +b, K)
        vm = v2_step_sum(n_full, a, -b, K)
        Sp, Tp, nzp = cyclic_stats(vp)
        Sm, Tm, nzm = cyclic_stats(vm)
        print(f"    ({a}n+{b} vs {a}n-{b}): S(+b)={Sp:+.8f}, S(-b)={Sm:+.8f}, sum={Sp+Sm:+.2e} | tau(+b)={Tp:+.8f}, tau(-b)={Tm:+.8f}, sum={Tp+Tm:+.2e}")

# Also test P-LS1b on positive integers n in [1, 200000] for K=20 (non-periodic window)
n_pos = np.arange(1, 200001, dtype=np.int64)
print("  Positive integers n in [1, 200000], K=20 steps (P-LS1b):")
for a in [3, 5, 7]:
    vp = v2_step_sum(n_pos, a, +1, 20)
    vm = v2_step_sum(n_pos, a, -1, 20)
    Sp, zSp, Tp, zTp, _, _ = s_inc_tau(vp)
    Sm, zSm, Tm, zTm, _, _ = s_inc_tau(vm)
    ratio = abs(Sm / Sp) if abs(Sp) > 1e-9 else float("nan")
    print(f"    {a}n+1: S={Sp:+.5f}(z={zSp:+6.2f}), tau={Tp:+.5f}(z={zTp:+6.2f}) | {a}n-1: S={Sm:+.5f}(z={zSm:+6.2f}), tau={Tm:+.5f}(z={zTm:+6.2f}) | |S-/S+|={ratio:.4f}")

# =====================================================================
# LS-2: T45 x T13 — Syntactic Function-Word Sawtooth in Zipf Log-Rank
# =====================================================================
print("\n=== LS-2: Syntactic Function-Word Sawtooth in Zipf Log-Rank (40 Gutenberg Novels) ===")
books = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))
raw_S, raw_sk, raw_tau = [], [], []
abl_S = []
m1_S = []
lag_S = {L: [] for L in [1, 2, 3, 5, 10]}
rng_ls2 = np.random.default_rng(123)

for bp in books:
    with open(bp, errors="ignore") as f:
        words = re.findall(r"[a-z]+", f.read().lower())
    if len(words) < 5000: continue
    cnt = Counter(words)
    # Assign Zipf rank 1..V (ties broken deterministically by word)
    ranked = [w for w, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))]
    rmap = {w: i + 1 for i, w in enumerate(ranked)}
    lr = np.array([math.log(rmap[w]) for w in words], dtype=np.float64)
    S, zS, tau, zT, sk, nz = s_inc_tau(lr)
    raw_S.append(S); raw_sk.append(sk); raw_tau.append(tau)

    # Lag-L S_inc(log r_{t+L} - log r_t)
    for L in [1, 2, 3, 5, 10]:
        dL = lr[L:] - lr[:-L]
        p = int((dL > 0).sum()); n = int((dL < 0).sum())
        lag_S[L].append((p - n) / (2.0 * (p + n)))

    # P-LS2b: Ablate top-50 most frequent words
    top50 = set(ranked[:50])
    lr_abl = np.array([math.log(rmap[w]) for w in words if w not in top50], dtype=np.float64)
    Sa, _, _, _, _, _ = s_inc_tau(lr_abl)
    abl_S.append(Sa)

    # P-LS2c: Exact Markov-1 (bigram) analytical expectation!
    # Wait: S_inc of a Markov-1 chain with the EXACT empirical bigram transition counts
    # is IDENTICAL to the empirical S_inc of the text!! Because S_inc depends ONLY on consecutive pairs (w_t, w_{t+1})!!
    # Let's verify that AND test tau_rev (which depends on 3-grams (w_{t-1}, w_t, w_{t+1})!) on a simulated Markov-1 surrogate!
    # Build bigram transitions
    nxt = defaultdict(list)
    for i in range(len(words) - 1):
        nxt[words[i]].append(words[i+1])
    # Simulate Markov-1 of length 30,000
    cur = words[0]
    sim_lr = [math.log(rmap[cur])]
    for _ in range(min(30000, len(words) - 1)):
        opts = nxt.get(cur)
        if not opts:
            cur = words[rng_ls2.integers(0, len(words))]
        else:
            cur = opts[rng_ls2.integers(0, len(opts))]
        sim_lr.append(math.log(rmap[cur]))
    sim_lr = np.array(sim_lr)
    Sm1, _, Tm1, _, _, _ = s_inc_tau(sim_lr)
    m1_S.append((Sm1, Tm1))

raw_S = np.array(raw_S); raw_sk = np.array(raw_sk); raw_tau = np.array(raw_tau)
abl_S = np.array(abl_S)
m1_S_arr = np.array([x[0] for x in m1_S]); m1_T_arr = np.array([x[1] for x in m1_S])
t_S, p_S = stats.ttest_1samp(raw_S, 0.0)
t_T, p_T = stats.ttest_1samp(raw_tau, 0.0)
print(f"  Books N={len(raw_S)}")
print(f"  RAW S_inc(log r): mean={raw_S.mean():+.5f} +/- {raw_S.std(ddof=1)/math.sqrt(len(raw_S)):.5f} (t={t_S:+.2f}, p={p_S:.2e}) | >0: {(raw_S>0).sum()}/{len(raw_S)}")
print(f"  RAW skew(d log r): mean={raw_sk.mean():+.5f} | <0: {(raw_sk<0).sum()}/{len(raw_sk)}")
print(f"  RAW tau_rev(log r): mean={raw_tau.mean():+.5f} +/- {raw_tau.std(ddof=1)/math.sqrt(len(raw_tau)):.5f} (t={t_T:+.2f}, p={p_T:.2e}) | >0: {(raw_tau>0).sum()}/{len(raw_tau)}")
print(f"  ABLATED (no top-50): mean S_inc={abl_S.mean():+.5f} (reduction={(1 - abl_S.mean()/raw_S.mean())*100:.1f}%) | >0: {(abl_S>0).sum()}/{len(abl_S)}")
print(f"  MARKOV-1 surrogate: mean S_inc={m1_S_arr.mean():+.5f} ({m1_S_arr.mean()/raw_S.mean()*100:.1f}% of raw) | mean tau_rev={m1_T_arr.mean():+.5f} ({m1_T_arr.mean()/raw_tau.mean()*100:.1f}% of raw)")
print("  Lag-L S_inc(log r_{t+L} - log r_t):")
for L in [1, 2, 3, 5, 10]:
    a = np.array(lag_S[L])
    print(f"    L={L:2d}: mean={a.mean():+.5f} +/- {a.std(ddof=1)/math.sqrt(len(a)):.5f} | >0: {(a>0).sum()}/{len(a)}")

# =====================================================================
# LS-3: T39 — CNEOS .9-km Deficit Stratification
# =====================================================================
print("\n=== LS-3: CNEOS Post-2012.56 .9-km Deficit Analysis ===")
with open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json") as f:
    raw = json.load(f)
idx = {k: i for i, k in enumerate(raw["fields"])}
post = []
for r in raw["data"]:
    if r[idx["alt"]] is None: continue
    yr = int(r[idx["date"]][:4]) + (int(r[idx["date"]][5:7])-1)/12.0 + (int(r[idx["date"]][8:10])-1)/365.25
    if yr >= 2012.56:
        alt = float(r[idx["alt"]])
        tenth = int(round(alt * 10)) % 10
        post.append((yr, alt, tenth, r[idx["vel"]] is not None, float(r[idx["energy"]]) if r[idx["energy"]] is not None else np.nan))
cnts = np.bincount([x[2] for x in post], minlength=10)
print(f"  Post-2012.56 ALL (N={len(post)}, exp={len(post)/10:.1f}/bin): tenths 0..9 = {cnts.tolist()}")
print(f"  .0 excess = {cnts[0] - len(post)/10:+.1f} | .1 = {cnts[1]} | .8 = {cnts[8]} | .9 = {cnts[9]}")
print("  By altitude band:")
for lbl, lo, hi in [("<30 km", 0, 30), ("30-45 km", 30, 45), (">45 km", 45, 200)]:
    sub = [x[2] for x in post if lo <= x[1] < hi]
    c = np.bincount(sub, minlength=10)
    print(f"    {lbl:8s} (N={len(sub):3d}): 0..9 = {c.tolist()} | .9={c[9]}/{len(sub)}")
print("  By calendar era:")
for lbl, lo, hi in [("2012.56-2016", 2012.56, 2017), ("2017-2020", 2017, 2021), ("2021-2026", 2021, 2027)]:
    sub = [x[2] for x in post if lo <= x[0] < hi]
    c = np.bincount(sub, minlength=10)
    print(f"    {lbl:12s} (N={len(sub):3d}): 0..9 = {c.tolist()} | .9={c[9]}/{len(sub)}")
print("  Pre-2012.56 control:")
pre = []
for r in raw["data"]:
    if r[idx["alt"]] is None: continue
    yr = int(r[idx["date"]][:4]) + (int(r[idx["date"]][5:7])-1)/12.0 + (int(r[idx["date"]][8:10])-1)/365.25
    if yr < 2012.56:
        pre.append(int(round(float(r[idx["alt"]]) * 10)) % 10)
cpre = np.bincount(pre, minlength=10)
print(f"    Pre-2012.56 (N={len(pre):3d}): 0..9 = {cpre.tolist()} | .9={cpre[9]}/{len(pre)}")
