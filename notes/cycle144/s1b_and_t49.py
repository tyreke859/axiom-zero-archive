import os, glob, csv, json, re, time, datetime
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

def peak_metrics_64(x, rng):
    s = np.std(x)
    x = x + rng.normal(0, 1e-10 * (s if s > 0 else 1.0), size=len(x))
    peaks = np.nonzero((x[1:-1] > x[:-2]) & (x[1:-1] > x[2:]))[0] + 1
    L = np.diff(peaks).astype(np.float64)
    var_L = float(np.var(L, ddof=1))
    def lam(m):
        nb = len(L) // m
        if nb < 10: return np.nan
        s = L[:nb*m].reshape(nb, m).sum(axis=1)
        return float(np.var(s, ddof=1) / (m * var_L))
    return float(np.mean(L)), lam(4), lam(16), lam(64)

# ==========================================================
# S-1b: RIEMANN ZEROS UNFOLDING & HEIGHT-WINDOW CONTROL
# ==========================================================
print("=== S-1b: RIEMANN ZEROS UNFOLDED & 3 DISJOINT HEIGHT WINDOWS ===")
zeros = np.array([float(l.strip()) for l in open("/workspace/axiom-zero/notes/cycle70/zeros1") if l.strip()], dtype=np.float64)
# Exact Riemann-von Mangoldt smooth counting function N_bar(t) = (t/(2pi))*log(t/(2pi*e)) + 7/8
N_bar = (zeros / (2.0 * np.pi)) * np.log(zeros / (2.0 * np.pi * np.e)) + 0.875
sp_unf = np.diff(N_bar)
sp_raw = np.diff(zeros)

s1b_res = []
for label, seq in [
    ("Riemann RAW [0:32768]", sp_raw[0:32768]),
    ("Riemann UNF [0:32768]", sp_unf[0:32768]),
    ("Riemann UNF [32768:65536]", sp_unf[32768:65536]),
    ("Riemann UNF [65536:98304]", sp_unf[65536:98304]),
]:
    rng = np.random.default_rng(123)
    mL, l4, l16, l64 = peak_metrics_64(seq, rng)
    sl4, sl16, sl64 = [], [], []
    for _ in range(40):
        ys = iaaft_surrogate(seq, n_iter=25, rng=rng)
        _, b, c, d = peak_metrics_64(ys, rng)
        sl4.append(b); sl16.append(c); sl64.append(d)
    z4 = (l4 - np.mean(sl4)) / (np.std(sl4) + 1e-12)
    z16 = (l16 - np.mean(sl16)) / (np.std(sl16) + 1e-12)
    z64 = (l64 - np.mean(sl64)) / (np.std(sl64) + 1e-12)
    print(f"{label:<28} | L4={l4:.3f}(z={z4:+.2f}) | L16={l16:.3f}(z={z16:+.2f}) | L64={l64:.3f}({np.mean(sl64):.3f}, z={z64:+.2f})")
    s1b_res.append(dict(label=label, L4=l4, z4=float(z4), L16=l16, z16=float(z16), L64=l64, surr_L64=float(np.mean(sl64)), z64=float(z64)))

# ==========================================================
# LOAD 15 DIVERSE ARCHIVE SERIES FOR LS-1 & LS-3
# ==========================================================
print("\n--- Loading 15 diverse archive datasets ---")
series = {}

# 1. Riemann zeros (unfolded, high window)
series["Riemann_unf"] = sp_unf[65536:65536+4096]

# 2. Prime gaps
N_sieve = 80000
is_p = np.ones(N_sieve, dtype=bool); is_p[:2] = False
for i in range(2, int(N_sieve**0.5) + 1):
    if is_p[i]: is_p[i*i::i] = False
primes = np.nonzero(is_p)[0]
series["Prime_gaps"] = np.diff(primes)[:4096].astype(np.float64)

# 3. Collatz stopping times
col = np.array([int(l.split()[1]) for l in open("/workspace/axiom-zero/notes/cycle8/a006577_b.txt") if len(l.split())==2 and l.split()[0].isdigit()], dtype=np.float64)
series["Collatz"] = col[:4096]

# 4-5. Fantasia Young Y1 & Elderly O1 (plus we'll check all 5+5 if signal appears)
series["Fantasia_Y1"] = np.loadtxt("/workspace/axiom-zero/notes/cycle141/data/fantasia_Y1.txt")[:4096]
series["Fantasia_O1"] = np.loadtxt("/workspace/axiom-zero/notes/cycle141/data/fantasia_O1.txt")[:4096]

# 6. HadCET daily mean temp (recent 4096 days)
cet = []
for line in open("/workspace/axiom-zero/notes/cycle124/hadcet_mean.txt"):
    p = line.split()
    if len(p) == 2 and "-" in p[0]:
        try:
            v = float(p[1])
            if v > -90: cet.append(v)
        except Exception: pass
series["HadCET_daily"] = np.array(cet[-4096:], dtype=np.float64)

# 7. OMNI2 2024 hourly IMF |B| (col 8) and Solar Wind Speed (col 24)
omni_B, omni_V = [], []
for line in open("/workspace/axiom-zero/notes/cycle139/omni/omni2_2024.dat"):
    p = line.split()
    if len(p) >= 25:
        b = float(p[8]); v = float(p[24])
        if b < 900: omni_B.append(b)
        if v < 9000: omni_V.append(v)
series["OMNI_IMF_B"] = np.array(omni_B[:4096], dtype=np.float64)
series["OMNI_SW_V"] = np.array(omni_V[:4096], dtype=np.float64)

# 8. S&P 500 daily log-returns
sp_vals = []
with open("/workspace/axiom-zero/notes/cycle140/data/fred_sp500.csv") as f:
    for r in csv.DictReader(f):
        if r["SP500"]:
            try: sp_vals.append(float(r["SP500"]))
            except Exception: pass
sp_ret = np.diff(np.log(np.array(sp_vals, dtype=np.float64)))
series["SP500_logret"] = sp_ret[:2048]

# 9. Monthly sunspot numbers
sn = []
for line in open("/workspace/axiom-zero/notes/cycle39/SN_m_tot_V2.0.csv"):
    p = line.split(";")
    if len(p) >= 4:
        try: sn.append(float(p[3]))
        except Exception: pass
series["Sunspots_mo"] = np.array(sn[:3072], dtype=np.float64)

# 10-11. Geysers: Old Faithful & Daisy intervals
for g in ["Old_Faithful", "Daisy"]:
    ts = np.load(f"/workspace/axiom-zero/notes/cycle142/geyser_{g}.npy")
    dt = np.diff(np.sort(ts)); med = np.median(dt)
    dt = dt[(dt > 0.3*med) & (dt < 2.5*med)]
    series[f"Geyser_{g[:4]}"] = dt[:4096]

# 12-13. USGS M>=5.5 earthquake magnitudes & log inter-event times
eq_t, eq_m = [], []
with open("/workspace/axiom-zero/notes/cycle57/usgs_m55_1973_2025.csv") as f:
    for r in csv.DictReader(f):
        try:
            t = datetime.datetime.fromisoformat(r["time"].replace("Z", "+00:00")).timestamp()
            eq_t.append(t); eq_m.append(float(r["mag"]))
        except Exception: pass
idx_sort = np.argsort(eq_t)
eq_t = np.array(eq_t)[idx_sort]; eq_m = np.array(eq_m)[idx_sort]
eq_dt = np.diff(eq_t)
eq_dt = eq_dt[eq_dt > 0]
series["USGS_mags"] = eq_m[:4096]
series["USGS_logdt"] = np.log(eq_dt[:4096])

# 14. FRB 20201124A log waiting times
frb_w = []
for line in open("/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_wait.txt"):
    if line.startswith("#") or not line.strip(): continue
    try:
        v = float(line.split()[0])
        if v > 0: frb_w.append(v)
    except Exception: pass
series["FRB201124A_logw"] = np.log(np.array(frb_w[:1536], dtype=np.float64))

# 15. Moby Dick word lengths
md_words = re.findall(r"[A-Za-z]+", open("/workspace/axiom-zero/notes/cycle139/moby_dick.txt", errors="ignore").read())
series["MobyDick_wlen"] = np.array([len(w) for w in md_words[1000:5096]], dtype=np.float64)

for k, v in series.items():
    print(f"  {k:<18}: N={len(v)}")

# ==========================================================
# LS-1 (H49.1): ELDER-RULE 0D PERSISTENT HOMOLOGY vs IAAFT
# ==========================================================
def elder_rule_0d(x, rng):
    """Exact 0D sublevel persistent homology via Elder Rule Union-Find on 1D chain.
    Returns (pers, spans, dirs) for all finite persistence pairs, where:
      pers = death_val - birth_val,
      spans = |t_death - t_birth|,
      dirs = +1 if t_death > t_birth else -1."""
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
        left_act = (idx > 0 and active[idx - 1])
        right_act = (idx < n - 1 and active[idx + 1])
        if not left_act and not right_act:
            continue
        elif left_act and not right_act:
            rl = find(idx - 1)
            parent[idx] = rl
        elif right_act and not left_act:
            rr = find(idx + 1)
            parent[idx] = rr
        else:
            rl = find(idx - 1)
            rr = find(idx + 1)
            bl = birth_idx[rl]
            br = birth_idx[rr]
            # Elder rule: younger (higher birth value) dies at idx; older survives
            if y[bl] < y[br]:
                # rr dies at idx
                pers.append(y[idx] - y[br])
                spans.append(abs(int(idx) - int(br)))
                dirs.append(1 if idx > br else -1)
                parent[rr] = rl
                parent[idx] = rl
            else:
                # rl dies at idx
                pers.append(y[idx] - y[bl])
                spans.append(abs(int(idx) - int(bl)))
                dirs.append(1 if idx > bl else -1)
                parent[rl] = rr
                parent[idx] = rr
    pers = np.array(pers, dtype=np.float64)
    spans = np.array(spans, dtype=np.float64)
    dirs = np.array(dirs, dtype=np.int8)
    P_tot = float(np.sum(pers) / (n * (s if s > 0 else 1.0)))
    chi_all = float(np.mean(dirs > 0) - 0.5) if len(dirs) > 0 else 0.0
    q75 = np.quantile(pers, 0.75) if len(pers) > 10 else 0.0
    hi = pers >= q75
    chi_hi = float(np.mean(dirs[hi] > 0) - 0.5) if np.sum(hi) > 5 else 0.0
    # OLS log(pers) vs log(spans) for spans >= 1
    m = (spans >= 1) & (pers > 0)
    gamma = float(np.polyfit(np.log(spans[m]), np.log(pers[m]), 1)[0]) if np.sum(m) > 20 else np.nan
    return P_tot, chi_all, chi_hi, gamma

print("\n=== LS-1 (H49.1): ELDER-RULE 0D PERSISTENT HOMOLOGY vs 30 IAAFT ===")
ls1_res = []
for name, seq in series.items():
    x = seq[: (len(seq)//2)*2]
    rng = np.random.default_rng(42)
    P, ca, ch, gm = elder_rule_0d(x, rng)
    sP, sca, sch, sgm = [], [], [], []
    for _ in range(30):
        ys = iaaft_surrogate(x, n_iter=25, rng=rng)
        a, b, c, d = elder_rule_0d(ys, rng)
        sP.append(a); sca.append(b); sch.append(c); sgm.append(d)
    zP = (P - np.mean(sP)) / (np.std(sP) + 1e-12)
    zca = (ca - np.mean(sca)) / (np.std(sca) + 1e-12)
    zch = (ch - np.mean(sch)) / (np.std(sch) + 1e-12)
    zgm = (gm - np.mean(sgm)) / (np.std(sgm) + 1e-12)
    print(f"{name:<16} | P={P:.3f}({np.mean(sP):.3f}, z={zP:+6.1f}) | chi_all={ca:+.3f}(z={zca:+5.1f}) | chi_hi={ch:+.3f}(z={zch:+5.1f}) | gam={gm:.3f}({np.mean(sgm):.3f}, z={zgm:+5.1f})")
    ls1_res.append(dict(name=name, n=len(x), P=P, sP=float(np.mean(sP)), zP=float(zP),
                        chi_all=ca, z_chi_all=float(zca), chi_hi=ch, z_chi_hi=float(zch),
                        gamma=gm, s_gamma=float(np.mean(sgm)), z_gamma=float(zgm)))

# ==========================================================
# LS-3 (H49.3): LOCAL W=64 FORWARD-vs-BACKWARD RECORDS vs IAAFT
# ==========================================================
def record_stats(x, W=64, rng=None):
    s = np.std(x)
    y = x + rng.normal(0, 1e-10 * (s if s > 0 else 1.0), size=len(x))
    nb = len(y) // W
    Y = y[:nb*W].reshape(nb, W)
    # Forward upper records: y[t] > max(y[0..t-1]) -> strictly increasing running max
    def count_upper(M):
        rm = np.maximum.accumulate(M, axis=1)
        # First element is always a record; subsequent if strictly greater than prev running max
        return nb + int(np.sum(M[:, 1:] > rm[:, :-1]))
    R_up_f = count_upper(Y)
    R_up_r = count_upper(Y[:, ::-1])
    R_dn_f = count_upper(-Y)
    R_dn_r = count_upper(-Y[:, ::-1])
    A_up = (R_up_f - R_up_r) / (R_up_f + R_up_r)
    A_dn = (R_dn_f - R_dn_r) / (R_dn_f + R_dn_r)
    R_tot = (R_up_f + R_up_r + R_dn_f + R_dn_r) / (4.0 * nb)
    return A_up, A_dn, R_tot

print("\n=== LS-3 (H49.3): LOCAL W=64 RECORD-BREAKING ASYMMETRY vs 30 IAAFT ===")
ls3_res = []
for name, seq in series.items():
    x = seq[: (len(seq)//64)*64]
    rng = np.random.default_rng(77)
    Au, Ad, Rt = record_stats(x, W=64, rng=rng)
    sAu, sAd, sRt = [], [], []
    for _ in range(30):
        ys = iaaft_surrogate(x, n_iter=25, rng=rng)
        a, b, c = record_stats(ys, W=64, rng=rng)
        sAu.append(a); sAd.append(b); sRt.append(c)
    zAu = (Au - np.mean(sAu)) / (np.std(sAu) + 1e-12)
    zAd = (Ad - np.mean(sAd)) / (np.std(sAd) + 1e-12)
    zRt = (Rt - np.mean(sRt)) / (np.std(sRt) + 1e-12)
    print(f"{name:<16} | A_up={Au:+.3f}(z={zAu:+5.1f}) | A_dn={Ad:+.3f}(z={zAd:+5.1f}) | R_tot={Rt:.2f}({np.mean(sRt):.2f}, z={zRt:+5.1f})")
    ls3_res.append(dict(name=name, n=len(x), A_up=float(Au), z_Aup=float(zAu),
                        A_dn=float(Ad), z_Adn=float(zAd), R_tot=float(Rt), s_Rtot=float(np.mean(sRt)), z_Rtot=float(zRt)))

# ==========================================================
# LS-2 (H49.2): PROJECTIVE PGL(2,R) CROSS-RATIO GEOMETRY
# ==========================================================
print("\n=== LS-2 (H49.2): PROJECTIVE CROSS-RATIO u = (d1*d3)/((d1+d2)*(d2+d3)) ===")
# Analytical/MC Poisson baseline (d1,d2,d3 ~ iid Exp(1))
rng_p = np.random.default_rng(2026)
e1, e2, e3 = rng_p.exponential(1.0, size=(3, 500000))
u_pois = (e1 * e3) / ((e1 + e2) * (e2 + e3))
print(f"Exact Poisson MC (500k): E[u]={np.mean(u_pois):.5f}, Std[u]={np.std(u_pois):.5f}, Med[u]={np.median(u_pois):.5f}")

def eval_cross_ratio(name, gaps, n_perm=100, seed=99):
    rng = np.random.default_rng(seed)
    d = np.asarray(gaps, dtype=np.float64)
    d = d[np.isfinite(d) & (d > 0)]
    if len(d) > 20000: d = d[:20000]
    u = (d[:-2] * d[2:]) / ((d[:-2] + d[1:-1]) * (d[1:-1] + d[2:]))
    mu, sd = float(np.mean(u)), float(np.std(u))
    smu, ssd = [], []
    for _ in range(n_perm):
        dp = rng.permutation(d)
        up = (dp[:-2] * dp[2:]) / ((dp[:-2] + dp[1:-1]) * (dp[1:-1] + dp[2:]))
        smu.append(np.mean(up)); ssd.append(np.std(up))
    zmu = (mu - np.mean(smu)) / (np.std(smu) + 1e-12)
    zsd = (sd - np.mean(ssd)) / (np.std(ssd) + 1e-12)
    print(f"{name:<22} N={len(d):>5} | E[u]={mu:.4f}({np.mean(smu):.4f}, d={mu-np.mean(smu):+.4f}, z={zmu:+6.1f}) | Std={sd:.4f}({np.mean(ssd):.4f}, z={zsd:+6.1f})")
    return dict(name=name, n=len(d), E_u=mu, null_Eu=float(np.mean(smu)), dEu=float(mu-np.mean(smu)), z_Eu=float(zmu),
                Std_u=sd, null_Std=float(np.mean(ssd)), z_Std=float(zsd))

ls2_res = []
ls2_res.append(eval_cross_ratio("Riemann zeros (unf)", sp_unf[65536:85536]))
ls2_res.append(eval_cross_ratio("Prime gaps", np.diff(primes).astype(np.float64)))
ls2_res.append(eval_cross_ratio("USGS M>=5.5 gaps", eq_dt))
ls2_res.append(eval_cross_ratio("FRB 20201124A waits", np.array(frb_w)))
ls2_res.append(eval_cross_ratio("Geyser Old Faithful", series["Geyser_Old_"]))
ls2_res.append(eval_cross_ratio("Geyser Daisy", series["Geyser_Dais"]))
ls2_res.append(eval_cross_ratio("Fantasia Y1 RR", series["Fantasia_Y1"]))
ls2_res.append(eval_cross_ratio("Fantasia O1 RR", series["Fantasia_O1"]))

# CNEOS fireballs inter-event times
fb_raw = json.load(open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json"))
fb_fields = fb_raw["fields"]
date_idx = fb_fields.index("date")
fb_ts = []
for row in fb_raw["data"]:
    try:
        fb_ts.append(datetime.datetime.strptime(row[date_idx], "%Y-%m-%d %H:%M:%S").timestamp())
    except Exception: pass
fb_dt = np.diff(np.sort(fb_ts))
ls2_res.append(eval_cross_ratio("CNEOS fireballs", fb_dt[fb_dt > 0]))

# IBTrACS genesis inter-event times
ib_ts = []
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    rd = csv.DictReader(f)
    tcol = next((c for c in rd.fieldnames if "time" in c.lower() or "date" in c.lower() or "iso" in c.lower()), None)
    if tcol:
        for r in rd:
            try:
                ib_ts.append(datetime.datetime.fromisoformat(r[tcol].replace("Z","").strip()).timestamp())
            except Exception: pass
if len(ib_ts) > 100:
    ib_dt = np.diff(np.sort(ib_ts))
    ls2_res.append(eval_cross_ratio("IBTrACS genesis", ib_dt[ib_dt > 0]))

# Order-statistic cross-ratios inside grouped catalogs: Kepler planet radii (k>=4) & US state cities
kepler_groups = {}
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    for r in csv.DictReader(f):
        if r.get("koi_disposition") in ("CONFIRMED", "CANDIDATE") and r.get("koi_prad"):
            try:
                rad = float(r["koi_prad"])
                if rad > 0:
                    kepler_groups.setdefault(r["kepid"], []).append(rad)
            except Exception: pass
kep4 = [np.sort(v) for v in kepler_groups.values() if len(v) >= 4]
def eval_grouped_cr(name, groups, n_perm=200, seed=42):
    rng = np.random.default_rng(seed)
    sizes = [len(g) for g in groups]
    pool = np.concatenate(groups)
    def grp_u(grps):
        us = []
        for g in grps:
            x = np.sort(g)
            # top-4 largest ordered values (x1 < x2 < x3 < x4)
            x4 = x[-4:]
            d1, d2, d3 = x4[1]-x4[0], x4[2]-x4[1], x4[3]-x4[2]
            denom = (d1 + d2) * (d2 + d3)
            if denom > 1e-12:
                us.append((d1 * d3) / denom)
        return float(np.mean(us)), float(np.median(us))
    mu, med = grp_u(groups)
    smu, smed = [], []
    for _ in range(n_perm):
        p = rng.permutation(pool)
        gs, idx = [], 0
        for sz in sizes:
            gs.append(p[idx:idx+sz]); idx += sz
        a, b = grp_u(gs)
        smu.append(a); smed.append(b)
    zmu = (mu - np.mean(smu)) / (np.std(smu) + 1e-12)
    print(f"[GROUPED] {name:<20} G={len(groups):>3} | E[u]={mu:.4f}({np.mean(smu):.4f}, z={zmu:+5.2f}) | Med={med:.4f}({np.mean(smed):.4f})")
    return dict(name=name, G=len(groups), E_u=mu, null_Eu=float(np.mean(smu)), z_Eu=float(zmu))

ls2_grp = []
if len(kep4) >= 10:
    ls2_grp.append(eval_grouped_cr("Kepler top-4 radii", kep4))

with open("/workspace/axiom-zero/notes/cycle144/t49_results.json", "w") as f:
    json.dump(dict(s1b=s1b_res, ls1=ls1_res, ls2=ls2_res, ls2_grp=ls2_grp, ls3=ls3_res), f, indent=2)

print(f"\n[ALL S-1b + LS-1/2/3 DONE in {time.time()-t0:.1f}s]")
