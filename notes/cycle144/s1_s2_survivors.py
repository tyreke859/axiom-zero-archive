import json, time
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

def peak_metrics_64(x, break_ties=True, rng=None):
    if break_ties:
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
    return float(np.mean(L)), lam(4), lam(16), lam(64), len(peaks)

def eval_peak_rigidity(name, seq, n_surr=40, seed=123):
    rng = np.random.default_rng(seed)
    x = np.asarray(seq, dtype=np.float64)
    if len(x) % 2 == 1: x = x[:-1]
    mL, l4, l16, l64, npk = peak_metrics_64(x, True, rng)
    smL, sl4, sl16, sl64 = [], [], [], []
    for _ in range(n_surr):
        ys = iaaft_surrogate(x, n_iter=25, rng=rng)
        a, b, c, d, _ = peak_metrics_64(ys, True, rng)
        smL.append(a); sl4.append(b); sl16.append(c); sl64.append(d)
    def st(obs, arr):
        arr = np.array(arr)
        mu, sd = float(np.nanmean(arr)), float(np.nanstd(arr))
        return dict(obs=float(obs), surr=mu, sd=sd, z=float((obs - mu)/(sd + 1e-12)))
    out = dict(name=name, n=len(x), n_peaks=int(npk),
               E_L=st(mL, smL), L4=st(l4, sl4), L16=st(l16, sl16), L64=st(l64, sl64))
    print(f"{name:<26} N={len(x):>5} | E[L]={mL:.3f}(z={out['E_L']['z']:+.2f}) | L4={l4:.3f}({out['L4']['surr']:.3f}, z={out['L4']['z']:+.2f}) | L16={l16:.3f}({out['L16']['surr']:.3f}, z={out['L16']['z']:+.2f}) | L64={l64:.3f}({out['L64']['surr']:.3f}, z={out['L64']['z']:+.2f})")
    return out

def haar_cue_spacings(n_mat, mat_size, seed=777):
    rng = np.random.default_rng(seed)
    all_sp = []
    for _ in range(n_mat):
        Z = (rng.standard_normal((mat_size, mat_size)) + 1j * rng.standard_normal((mat_size, mat_size))) / np.sqrt(2.0)
        Q, R = np.linalg.qr(Z)
        d = np.diag(R)
        ph = d / np.abs(d)
        U = Q * ph
        eigs = np.linalg.eigvals(U)
        angles = np.sort(np.angle(eigs))
        # circular spacings (exact uniform density mat_size / 2pi)
        sp = np.diff(angles) * (mat_size / (2.0 * np.pi))
        all_sp.append(sp)
    return np.concatenate(all_sp)

def gue_bulk_spacings(n_mat, mat_size, seed=888):
    rng = np.random.default_rng(seed)
    all_sp = []
    for _ in range(n_mat):
        Z = (rng.standard_normal((mat_size, mat_size)) + 1j * rng.standard_normal((mat_size, mat_size))) / np.sqrt(2.0)
        H = (Z + Z.conj().T) / (2.0 * np.sqrt(mat_size))
        ev = np.linalg.eigvalsh(H)
        # Wigner semicircle unfolding on bulk [-1.0, 1.0] (strictly inside [-sqrt(2), sqrt(2)])
        # For H = (Z+Z*)/(2 sqrt(N)) with Var(Z_ij)=1, semicircle radius R = sqrt(2), density rho(x) = (1/pi)*sqrt(2 - x^2)
        # Cumulative N(x) = N * (0.5 + (x*sqrt(2-x^2) + 2*arcsin(x/sqrt(2))) / (2*pi))
        bulk = ev[(ev > -1.0) & (ev < 1.0)]
        u = mat_size * (0.5 + (bulk * np.sqrt(2.0 - bulk**2) + 2.0 * np.arcsin(bulk / np.sqrt(2.0))) / (2.0 * np.pi))
        sp = np.diff(u)
        all_sp.append(sp)
    return np.concatenate(all_sp)

print("=== S-1: RIEMANN ZEROS vs EXACT CUE & GUE (N=32,768) ===")
s1_res = []
with open("/workspace/axiom-zero/notes/cycle70/zeros1") as f:
    z_sp = np.diff([float(l.strip()) for l in f if l.strip()])
s1_res.append(eval_peak_rigidity("Riemann zeros (N=32768)", z_sp[:32768], n_surr=40, seed=123))

# CUE: 64 x 512 (~32,704) and 32 x 1024 (~32,736) — check multiple independent seeds!
cue1 = haar_cue_spacings(65, 512, seed=101)[:32768]
s1_res.append(eval_peak_rigidity("CUE 65x512 (seed 101)", cue1, n_surr=40, seed=124))
cue2 = haar_cue_spacings(65, 512, seed=202)[:32768]
s1_res.append(eval_peak_rigidity("CUE 65x512 (seed 202)", cue2, n_surr=40, seed=125))
cue3 = haar_cue_spacings(44, 768, seed=303)[:32768]
s1_res.append(eval_peak_rigidity("CUE 44x768 (seed 303)", cue3, n_surr=40, seed=126))

# GUE bulk: 48 x 1024 (~33,000 bulk spacings)
gue1 = gue_bulk_spacings(105, 512, seed=404)[:32768]
s1_res.append(eval_peak_rigidity("GUE bulk 105x512", gue1, n_surr=40, seed=127))

# Independent control: i.i.d. Wigner surmise (same 1-point marginal as GUE, zero correlations!)
rng_w = np.random.default_rng(505)
wigner_iid = rng_w.permutation(cue1)
s1_res.append(eval_peak_rigidity("CUE shuffled (i.i.d.)", wigner_iid, n_surr=40, seed=128))

print(f"\n[S-1 done in {time.time()-t0:.1f}s]")

# ==========================================================
# S-2: EXACT BRANCHING ETAS SIMULATION FOR USGS RENYI medP
# ==========================================================
print("\n=== S-2: BRANCHING ETAS vs USGS M>=5.5 RENYI medP (k>=5) ===")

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

def eval_groups_renyi(name, groups, m_max=10, n_perm=200, seed=42):
    rng = np.random.default_rng(seed)
    groups = [np.asarray(g, dtype=np.float64) for g in groups if len(g) >= 4]
    if len(groups) < 10:
        print(f"{name:<32} TOO FEW GROUPS ({len(groups)})")
        return None
    sizes = [len(g) for g in groups]
    pool = np.concatenate(groups)
    obs_P, obs_D1 = [], []
    for g in groups:
        p, d1 = renyi_P(g, m_max=m_max)
        if np.isfinite(p): obs_P.append(p)
        if np.isfinite(d1): obs_D1.append(d1)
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
    null_med_P, null_mean_D1 = np.array(null_med_P), np.array(null_mean_D1)
    z_P = (med_P - np.mean(null_med_P)) / (np.std(null_med_P) + 1e-12)
    z_D1 = (mean_D1 - np.mean(null_mean_D1)) / (np.std(null_mean_D1) + 1e-12)
    print(f"{name:<34} G={len(groups):>4} N={len(pool):>6} | medP={med_P:.3f} vs {np.mean(null_med_P):.3f} (z={z_P:+6.2f}) | D1={mean_D1:.3f} vs {np.mean(null_mean_D1):.3f} (z={z_D1:+6.2f})")
    return dict(name=name, G=len(groups), N=len(pool), med_P=med_P, null_med_P=float(np.mean(null_med_P)),
                z_P=float(z_P), mean_D1=mean_D1, null_D1=float(np.mean(null_mean_D1)), z_D1=float(z_D1))

def sim_etas_clusters(alpha, b=1.0, target_br=0.65, n_bg=3500, discretize=True, seed=42):
    """Simulate independent ETAS branching trees (exact cluster-level ETAS) in time+2D space,
    then run exact 10d/100km single-linkage clustering (k>=5) and >24h post-peak filter."""
    rng = np.random.default_rng(seed)
    # Calibrate K so expected offspring E[K * 10^(alpha*(M-5.5))] = target_br
    # For GR M-5.5 ~ Exp(beta), beta = b * ln(10), E[e^(a*X)] = beta / (beta - a) if a < beta
    # Truncate M at M_max = 9.2 (realistic global ceiling, avoids infinite mean at alpha >= b)
    beta = b * np.log(10.0)
    a = alpha * np.log(10.0)
    # Numerical expectation of 10^(alpha*(M-5.5)) for M in [5.5, 9.2]
    u_test = rng.random(200000)
    m_test = 5.5 - np.log(1.0 - u_test * (1.0 - np.exp(-beta * 3.7))) / beta
    K = target_br / float(np.mean(np.exp(a * (m_test - 5.5))))

    def sample_M(n):
        u = rng.random(n)
        m = 5.5 - np.log(1.0 - u * (1.0 - np.exp(-beta * 3.7))) / beta
        return np.round(m, 1) if discretize else m

    clusters_all = []
    clusters_gt24 = []
    # Simulate n_bg independent background seeds (sparse enough in global 50-yr space-time that distinct trees don't merge)
    # For each tree, run exact single-linkage 10d / 100km clustering!
    for _ in range(n_bg):
        m0 = float(sample_M(1)[0])
        events = [(0.0, 0.0, 0.0, m0)]  # (t_days, x_km, y_km, mag)
        queue = [(0.0, 0.0, 0.0, m0)]
        while queue and len(events) < 400:
            t_p, x_p, y_p, m_p = queue.pop()
            lam = K * np.exp(a * (m_p - 5.5))
            n_off = rng.poisson(lam)
            if n_off == 0: continue
            # Omori p=1.1, c=0.01 d, truncated at 365 d: CDF(t) = 1 - ((t+c)/c)^(-0.1)
            u_t = rng.random(n_off)
            c_om = 0.01
            p_m1 = 0.1
            max_cdf = 1.0 - ((365.0 + c_om) / c_om) ** (-p_m1)
            dt = c_om * ((1.0 - u_t * max_cdf) ** (-1.0 / p_m1) - 1.0)
            # Spatial offset: magnitude-scaled rupture radius d_km ~ 5 * 10^(0.35*(m_p-5.5))
            sig_r = 5.0 * (10.0 ** (0.35 * (m_p - 5.5)))
            dx = rng.normal(0, sig_r, size=n_off)
            dy = rng.normal(0, sig_r, size=n_off)
            ms = sample_M(n_off)
            for k in range(n_off):
                ev = (t_p + float(dt[k]), x_p + float(dx[k]), y_p + float(dy[k]), float(ms[k]))
                events.append(ev)
                if len(events) < 400:
                    queue.append(ev)
        if len(events) < 5:
            continue
        # Run exact 10d / 100km single-linkage on this tree's events
        events.sort(key=lambda z: z[0])
        ne = len(events)
        parent = list(range(ne))
        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        for i in range(ne):
            ti, xi, yi, _ = events[i]
            j = i + 1
            while j < ne and events[j][0] - ti <= 10.0:
                if (events[j][1]-xi)**2 + (events[j][2]-yi)**2 <= 100.0**2:
                    ri, rj = find(i), find(j)
                    if ri != rj: parent[ri] = rj
                j += 1
        comp = {}
        for i in range(ne):
            comp.setdefault(find(i), []).append(events[i])
        for c_evs in comp.values():
            if len(c_evs) >= 5:
                mags = [e[3] for e in c_evs]
                clusters_all.append(mags)
                # >24h post-peak filter (keep peak event + all events >1.0 day after peak)
                idx_max = int(np.argmax(mags))
                t_max = c_evs[idx_max][0]
                mags_24 = [c_evs[idx_max][3]] + [e[3] for k, e in enumerate(c_evs) if k != idx_max and (e[0] - t_max) > 1.0]
                if len(mags_24) >= 5:
                    clusters_gt24.append(mags_24)
    return clusters_all, clusters_gt24

s2_res = []
for alpha in [0.0, 0.6, 0.8, 1.0]:
    c_all, c_24 = sim_etas_clusters(alpha=alpha, b=1.0, target_br=0.65, n_bg=4000, discretize=True, seed=int(100+alpha*100))
    r1 = eval_groups_renyi(f"ETAS alpha={alpha:.1f} (all k>=5)", c_all)
    r2 = eval_groups_renyi(f"ETAS alpha={alpha:.1f} (>24h k>=5)", c_24)
    s2_res.extend([x for x in (r1, r2) if x])

# Also test alpha=0.8 continuous (no 0.1 rounding) to verify rounding isn't driving it
c_all_c, _ = sim_etas_clusters(alpha=0.8, b=1.0, target_br=0.65, n_bg=4000, discretize=False, seed=999)
r_cont = eval_groups_renyi("ETAS alpha=0.8 (continuous)", c_all_c)
if r_cont: s2_res.append(r_cont)

with open("/workspace/axiom-zero/notes/cycle144/s1_s2_results.json", "w") as f:
    json.dump(dict(s1=s1_res, s2=s2_res), f, indent=2)
print(f"\n[ALL S-1 & S-2 DONE in {time.time()-t0:.1f}s]")
