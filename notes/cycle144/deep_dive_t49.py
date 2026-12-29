import os, glob, csv, json, time, datetime
import numpy as np

t0 = time.time()

def iaaft_surrogate(x, n_iter=25, rng=None):
    if rng is None: rng = np.random.default_rng()
    x_sorted = np.sort(x)
    amp = np.abs(np.fft.rfft(x))
    y = rng.permutation(x)
    for _ in range(n_iter):
        fy = np.fft.rfft(y)
        fy = amp * np.exp(1j * np.angle(fy))
        y = np.fft.irfft(fy, n=len(x))
        y = x_sorted[np.argsort(np.argsort(y))]
    return y

def elder_rule_0d(x, rng):
    s = np.std(x)
    y = x + rng.normal(0, 1e-10 * (s if s > 0 else 1.0), size=len(x))
    n = len(y)
    order = np.argsort(y, kind="mergesort")
    active = np.zeros(n, dtype=bool)
    parent = np.arange(n, dtype=np.int32)
    birth_idx = np.arange(n, dtype=np.int32)
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    pers, spans, dirs = [], [], []
    for idx in order:
        active[idx] = True
        l = (idx > 0 and active[idx - 1])
        r = (idx < n - 1 and active[idx + 1])
        if not l and not r: continue
        elif l and not r: parent[idx] = find(idx - 1)
        elif r and not l: parent[idx] = find(idx + 1)
        else:
            rl, rr = find(idx - 1), find(idx + 1)
            bl, br = birth_idx[rl], birth_idx[rr]
            if y[bl] < y[br]:
                pers.append(y[idx] - y[br]); spans.append(abs(int(idx) - int(br)))
                dirs.append(1 if idx > br else -1)
                parent[rr] = rl; parent[idx] = rl
            else:
                pers.append(y[idx] - y[bl]); spans.append(abs(int(idx) - int(bl)))
                dirs.append(1 if idx > bl else -1)
                parent[rl] = rr; parent[idx] = rr
    pers = np.array(pers); spans = np.array(spans); dirs = np.array(dirs)
    P_tot = float(np.sum(pers) / (n * (s if s > 0 else 1.0)))
    chi_all = float(np.mean(dirs > 0) - 0.5)
    hi = pers >= np.quantile(pers, 0.75)
    chi_hi = float(np.mean(dirs[hi] > 0) - 0.5)
    return P_tot, chi_all, chi_hi

def record_stats(x, W=64, rng=None):
    s = np.std(x)
    y = x + rng.normal(0, 1e-10 * (s if s > 0 else 1.0), size=len(x))
    nb = len(y) // W
    Y = y[:nb*W].reshape(nb, W)
    def count_upper(M):
        rm = np.maximum.accumulate(M, axis=1)
        return nb + int(np.sum(M[:, 1:] > rm[:, :-1]))
    Ruf, Rur = count_upper(Y), count_upper(Y[:, ::-1])
    Rdf, Rdr = count_upper(-Y), count_upper(-Y[:, ::-1])
    return (Ruf-Rur)/(Ruf+Rur), (Rdf-Rdr)/(Rdf+Rdr)

# ==========================================================
# 1. S-1c: RIEMANN ZEROS HEIGHT TRAJECTORY & ZERO-BOUNDARY GUE
# ==========================================================
print("=== 1. S-1c: RIEMANN ZEROS HEIGHT TRAJECTORY (N=8192 windows) & ZERO-BOUNDARY GUE ===")
zeros = np.array([float(l.strip()) for l in open("/workspace/axiom-zero/notes/cycle70/zeros1") if l.strip()], dtype=np.float64)
N_bar = (zeros / (2.0 * np.pi)) * np.log(zeros / (2.0 * np.pi * np.e)) + 0.875
sp_unf = np.diff(N_bar)

def lam_m(x, m_list=(4, 16, 32, 64), rng=None):
    s = np.std(x)
    y = x + rng.normal(0, 1e-10 * (s if s > 0 else 1.0), size=len(x))
    peaks = np.nonzero((y[1:-1] > y[:-2]) & (y[1:-1] > y[2:]))[0] + 1
    L = np.diff(peaks).astype(np.float64)
    vL = float(np.var(L, ddof=1))
    out = {}
    for m in m_list:
        nb = len(L) // m
        if nb < 8: out[m] = np.nan
        else:
            sb = L[:nb*m].reshape(nb, m).sum(axis=1)
            out[m] = float(np.var(sb, ddof=1) / (m * vL))
    return out

# Check 6 disjoint windows of N=16384 across zeros1 (t from 14 to 75,000)
s1c_windows = []
for w in range(6):
    seq = sp_unf[w*16384:(w+1)*16384]
    t_mid = float(zeros[w*16384 + 8192])
    rng = np.random.default_rng(100 + w)
    obs = lam_m(seq, (16, 32, 64), rng)
    s16, s32, s64 = [], [], []
    for _ in range(30):
        d = lam_m(iaaft_surrogate(seq, 25, rng), (16, 32, 64), rng)
        s16.append(d[16]); s32.append(d[32]); s64.append(d[64])
    z16 = (obs[16]-np.mean(s16))/(np.std(s16)+1e-12)
    z32 = (obs[32]-np.mean(s32))/(np.std(s32)+1e-12)
    z64 = (obs[64]-np.mean(s64))/(np.std(s64)+1e-12)
    print(f"Riemann w{w} (t~{t_mid:7.0f}) | L16={obs[16]:.3f}(z={z16:+.2f}) | L32={obs[32]:.3f}(z={z32:+.2f}) | L64={obs[64]:.3f}({np.mean(s64):.3f}, z={z64:+.2f})")
    s1c_windows.append(dict(w=w, t_mid=t_mid, L16=obs[16], z16=float(z16), L32=obs[32], z32=float(z32), L64=obs[64], surr_L64=float(np.mean(s64)), z64=float(z64)))

# Zero-boundary-crossing GUE: 3 independent 3000x3000 Hermitian GUE matrices (each gives ~2100 bulk spacings -> ~750 peaks -> L32 has 23 blocks, L64 has 11 blocks!)
rng_g = np.random.default_rng(555)
gue_l32, gue_l64, gue_s32, gue_s64 = [], [], [], []
for k in range(3):
    M = 3000
    Z = (rng_g.standard_normal((M, M)) + 1j * rng_g.standard_normal((M, M))) / np.sqrt(2.0)
    H = (Z + Z.conj().T) / (2.0 * np.sqrt(M))
    ev = np.linalg.eigvalsh(H)
    bulk = ev[(ev > -1.0) & (ev < 1.0)]
    u = M * (0.5 + (bulk * np.sqrt(2.0 - bulk**2) + 2.0 * np.arcsin(bulk / np.sqrt(2.0))) / (2.0 * np.pi))
    sp = np.diff(u)
    if len(sp) % 2 == 1: sp = sp[:-1]
    obs = lam_m(sp, (32, 64), rng_g)
    ss32, ss64 = [], []
    for _ in range(25):
        d = lam_m(iaaft_surrogate(sp, 25, rng_g), (32, 64), rng_g)
        ss32.append(d[32]); ss64.append(d[64])
    gue_l32.append(obs[32]); gue_l64.append(obs[64])
    gue_s32.append(np.mean(ss32)); gue_s64.append(np.mean(ss64))
    print(f"GUE SINGLE M=3000 #{k} (N_bulk={len(sp)}) | L32={obs[32]:.3f}({np.mean(ss32):.3f}) | L64={obs[64]:.3f}({np.mean(ss64):.3f})")
print(f"GUE SINGLE M=3000 MEAN: L32={np.mean(gue_l32):.3f} vs IAAFT {np.mean(gue_s32):.3f} | L64={np.mean(gue_l64):.3f} vs IAAFT {np.mean(gue_s64):.3f}")

# ==========================================================
# 2. LS-1 DEEP DIVE: S&P500 & NASDAQ SIGN-FLIP + GARCH CONTROL
# ==========================================================
print("\n=== 2. LS-1 DEEP DIVE: EQUITIES (S&P500 & NASDAQ) LEVERAGE TEST ===")
def load_fred_logret(path, col):
    vals = []
    with open(path) as f:
        for r in csv.DictReader(f):
            if r.get(col):
                try: vals.append(float(r[col]))
                except Exception: pass
    return np.diff(np.log(np.array(vals, dtype=np.float64)))

sp_r = load_fred_logret("/workspace/axiom-zero/notes/cycle140/data/fred_sp500.csv", "SP500")
nq_r = load_fred_logret("/workspace/axiom-zero/notes/cycle138/fred_nasdaqcom.csv", "NASDAQCOM")[-4096:]

# Simulate symmetric GARCH(1,1) vs asymmetric GJR-GARCH(1,1) (leverage)
def sim_garch(n=4096, omega=1e-6, alpha=0.06, gamma_lev=0.0, beta=0.88, seed=7):
    rng = np.random.default_rng(seed)
    r = np.zeros(n); s2 = np.zeros(n)
    s2[0] = omega / max(1e-3, 1 - alpha - 0.5*gamma_lev - beta)
    for t in range(1, n):
        lev = gamma_lev if r[t-1] < 0 else 0.0
        s2[t] = omega + (alpha + lev) * r[t-1]**2 + beta * s2[t-1]
        r[t] = np.sqrt(s2[t]) * rng.standard_normal()
    return r

garch_sym = sim_garch(4096, alpha=0.10, gamma_lev=0.0, beta=0.85, seed=7)
garch_lev = sim_garch(4096, alpha=0.03, gamma_lev=0.14, beta=0.85, seed=8)

eq_deep = []
for name, seq in [
    ("SP500 (+r)", sp_r[:2048]),
    ("SP500 (-r flipped)", -sp_r[:2048]),
    ("NASDAQ (+r)", nq_r),
    ("NASDAQ (-r flipped)", -nq_r),
    ("GARCH(1,1) sym (+r)", garch_sym),
    ("GJR-GARCH lev (+r)", garch_lev),
    ("GJR-GARCH lev (-r)", -garch_lev),
]:
    rng = np.random.default_rng(42)
    P, ca, ch = elder_rule_0d(seq, rng)
    sP, sca, sch = [], [], []
    for _ in range(30):
        a, b, c = elder_rule_0d(iaaft_surrogate(seq, 25, rng), rng)
        sP.append(a); sca.append(b); sch.append(c)
    zP = (P-np.mean(sP))/(np.std(sP)+1e-12)
    zca = (ca-np.mean(sca))/(np.std(sca)+1e-12)
    zch = (ch-np.mean(sch))/(np.std(sch)+1e-12)
    print(f"{name:<22} | P={P:.3f}({np.mean(sP):.3f}, z={zP:+6.1f}) | chi_all={ca:+.3f}(z={zca:+5.1f}) | chi_hi={ch:+.3f}(z={zch:+5.1f})")
    eq_deep.append(dict(name=name, P=P, zP=float(zP), chi_all=ca, z_chi_all=float(zca), chi_hi=ch, z_chi_hi=float(zch)))

# ==========================================================
# 3. LS-1 DEEP DIVE: FANTASIA ALL 5 YOUNG vs ALL 5 ELDERLY
# ==========================================================
print("\n=== 3. LS-1 DEEP DIVE: FANTASIA ALL 5 YOUNG vs ALL 5 ELDERLY (ELDER-RULE chi_PH) ===")
fant_res = []
for grp in ["Y", "O"]:
    for i in range(1, 6):
        seq = np.loadtxt(f"/workspace/axiom-zero/notes/cycle141/data/fantasia_{grp}{i}.txt")[:4096]
        rng = np.random.default_rng(42 + i)
        P, ca, ch = elder_rule_0d(seq, rng)
        sca = [elder_rule_0d(iaaft_surrogate(seq, 25, rng), rng)[1] for _ in range(20)]
        zca = (ca - np.mean(sca)) / (np.std(sca) + 1e-12)
        print(f"Fantasia {grp}{i} | P={P:.3f} | chi_all={ca:+.4f} (z={zca:+5.1f}) | chi_hi={ch:+.4f}")
        fant_res.append(dict(id=f"{grp}{i}", P=P, chi_all=ca, z_chi=float(zca), chi_hi=ch))

# ==========================================================
# 4. LS-1 & LS-3 DEEP DIVE: OMNI SOLAR WIND ACROSS 5 SOLAR-CYCLE YEARS
# ==========================================================
print("\n=== 4. OMNI SOLAR WIND SPEED ACROSS 5 YEARS (2016, 2018, 2020, 2022, 2024) ===")
omni_yrs = []
for yr in [2016, 2018, 2020, 2022, 2024]:
    vals = []
    for line in open(f"/workspace/axiom-zero/notes/cycle139/omni/omni2_{yr}.dat"):
        p = line.split()
        if len(p) >= 25:
            v = float(p[24])
            if v < 9000: vals.append(v)
    seq = np.array(vals[:4096], dtype=np.float64)
    rng = np.random.default_rng(yr)
    _, ca, ch = elder_rule_0d(seq, rng)
    Au, Ad = record_stats(seq, 64, rng)
    sca, sAu, sAd = [], [], []
    for _ in range(25):
        ys = iaaft_surrogate(seq, 25, rng)
        sca.append(elder_rule_0d(ys, rng)[1])
        a, b = record_stats(ys, 64, rng)
        sAu.append(a); sAd.append(b)
    zca = (ca-np.mean(sca))/(np.std(sca)+1e-12)
    zAu = (Au-np.mean(sAu))/(np.std(sAu)+1e-12)
    zAd = (Ad-np.mean(sAd))/(np.std(sAd)+1e-12)
    print(f"OMNI_SW_V {yr} | chi_PH={ca:+.3f}(z={zca:+5.1f}) | A_up={Au:+.3f}(z={zAu:+5.1f}) | A_dn={Ad:+.3f}(z={zAd:+5.1f})")
    omni_yrs.append(dict(year=yr, chi_PH=ca, z_chi=float(zca), A_up=float(Au), z_Aup=float(zAu), A_dn=float(Ad), z_Adn=float(zAd)))

# ==========================================================
# 5. LS-2 DEEP DIVE: PROJECTIVE CROSS-RATIO u vs IAAFT (CONTROLLING FOR LINEAR rho_k!)
# ==========================================================
print("\n=== 5. LS-2 DEEP DIVE: PROJECTIVE CROSS-RATIO u vs 40 IAAFT SURROGATES ===")
def eval_cr_iaaft(name, gaps, n_surr=40, seed=99):
    rng = np.random.default_rng(seed)
    d = np.asarray(gaps, dtype=np.float64)
    d = d[np.isfinite(d) & (d > 0)]
    if len(d) > 8192: d = d[:8192]
    if len(d) % 2 == 1: d = d[:-1]
    u = (d[:-2] * d[2:]) / ((d[:-2] + d[1:-1]) * (d[1:-1] + d[2:]))
    mu, sd = float(np.mean(u)), float(np.std(u))
    rho1 = float(np.corrcoef(d[:-1], d[1:])[0, 1])
    smu, ssd = [], []
    for _ in range(n_surr):
        dp = iaaft_surrogate(d, 25, rng)
        up = (dp[:-2] * dp[2:]) / ((dp[:-2] + dp[1:-1]) * (dp[1:-1] + dp[2:]))
        smu.append(np.mean(up)); ssd.append(np.std(up))
    zmu = (mu - np.mean(smu)) / (np.std(smu) + 1e-12)
    zsd = (sd - np.mean(ssd)) / (np.std(ssd) + 1e-12)
    print(f"{name:<22} rho1={rho1:+.3f} | E[u]={mu:.4f}({np.mean(smu):.4f}, z={zmu:+6.1f}) | Std={sd:.4f}({np.mean(ssd):.4f}, z={zsd:+6.1f})")
    return dict(name=name, rho1=rho1, E_u=mu, iaaft_Eu=float(np.mean(smu)), z_Eu=float(zmu), Std_u=sd, iaaft_Std=float(np.mean(ssd)), z_Std=float(zsd))

N_sieve = 80000
is_p = np.ones(N_sieve, dtype=bool); is_p[:2] = False
for i in range(2, int(N_sieve**0.5) + 1):
    if is_p[i]: is_p[i*i::i] = False
primes = np.nonzero(is_p)[0]

eq_t = []
with open("/workspace/axiom-zero/notes/cycle57/usgs_m55_1973_2025.csv") as f:
    for r in csv.DictReader(f):
        try: eq_t.append(datetime.datetime.fromisoformat(r["time"].replace("Z", "+00:00")).timestamp())
        except Exception: pass
eq_dt = np.diff(np.sort(eq_t)); eq_dt = eq_dt[eq_dt > 0]

ls2_iaaft = []
ls2_iaaft.append(eval_cr_iaaft("Riemann zeros (unf)", sp_unf[65536:65536+8192]))
ls2_iaaft.append(eval_cr_iaaft("Prime gaps", np.diff(primes).astype(np.float64)))
ls2_iaaft.append(eval_cr_iaaft("USGS M>=5.5 gaps", eq_dt))
for g in ["Old_Faithful", "Daisy"]:
    ts = np.load(f"/workspace/axiom-zero/notes/cycle142/geyser_{g}.npy")
    dt = np.diff(np.sort(ts)); med = np.median(dt)
    dt = dt[(dt > 0.3*med) & (dt < 2.5*med)]
    ls2_iaaft.append(eval_cr_iaaft(f"Geyser {g[:8]}", dt))
ls2_iaaft.append(eval_cr_iaaft("Fantasia Y1 RR", np.loadtxt("/workspace/axiom-zero/notes/cycle141/data/fantasia_Y1.txt")[:4096]))
ls2_iaaft.append(eval_cr_iaaft("Fantasia O1 RR", np.loadtxt("/workspace/axiom-zero/notes/cycle141/data/fantasia_O1.txt")[:4096]))

with open("/workspace/axiom-zero/notes/cycle144/deep_dive_results.json", "w") as f:
    json.dump(dict(s1c_windows=s1c_windows, gue_single=dict(L32=gue_l32, L64=gue_l64, s32=gue_s32, s64=gue_s64),
                   eq_deep=eq_deep, fant_res=fant_res, omni_yrs=omni_yrs, ls2_iaaft=ls2_iaaft), f, indent=2)

print(f"\n[DEEP DIVE DONE in {time.time()-t0:.1f}s]")
