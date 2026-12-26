import math, numpy as np

# LS-3 (Cycle 135): H45.24 — Primorial Sieve Convergence of Primes & Chaotic Return Times in 2D (Delta_r_marg, Delta_r_ord)

R_EXP = 2.0 * math.log(2.0) - 1.0

def gap_decomp(g, rng, n_perm=30):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp_list = []
    for _ in range(n_perm):
        gp = rng.permutation(g)
        rp_list.append(float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))))
    r_gp = float(np.mean(rp_list))
    se_gp = float(np.std(rp_list))
    rho1 = float(np.corrcoef(g[:-1], g[1:])[0, 1])
    return {"n_pairs": len(g)-1, "r_obs": r_obs, "r_gp": r_gp, "dmarg": r_gp - R_EXP, "dord": r_obs - r_gp, "se_gp": se_gp, "rho1": rho1}

# --- Part A: Primorial Sieve Convergence for Primes in [10^4, 1.5*10^6] ---
print("=== LS-3a: Primorial Sieve Convergence for Primes in [10^4, 1.5*10^6] ===")
N_MAX = 1500000
N_MIN = 10000
is_p = np.ones(N_MAX + 1, dtype=bool)
is_p[:2] = False
for i in range(2, int(N_MAX**0.5) + 1):
    if is_p[i]:
        is_p[i*i::i] = False
primes = np.nonzero(is_p)[0]
primes = primes[primes >= N_MIN]
g_primes = np.diff(primes)

rng = np.random.default_rng(13504)
st_p = gap_decomp(g_primes, rng, n_perm=40)
print(f"TRUE PRIMES [{N_MIN}, {N_MAX}] | N={len(primes)} | r_obs={st_p['r_obs']:.5f} | r_gp={st_p['r_gp']:.5f} | d_ord={st_p['dord']:+.5f} (perm_sd={st_p['se_gp']:.5f}) | rho1={st_p['rho1']:+.5f}")

# Cramér-Primorial models: keep integers in [N_MIN, N_MAX] coprime to P_k#, independently with prob p_n = (P_k# / phi(P_k#)) / ln(n)
primorials = [
    ("mod 1 (i.i.d. Cramer)", []),
    ("mod 2 (odd)", [2]),
    ("mod 6 (p<=3)", [2, 3]),
    ("mod 30 (p<=5)", [2, 3, 5]),
    ("mod 210 (p<=7)", [2, 3, 5, 7]),
    ("mod 2310 (p<=11)", [2, 3, 5, 7, 11]),
    ("mod 30030 (p<=13)", [2, 3, 5, 7, 11, 13]),
    ("mod 510510 (p<=17)", [2, 3, 5, 7, 11, 13, 17]),
]

n_arr = np.arange(N_MIN, N_MAX + 1, dtype=np.int64)
inv_ln = 1.0 / np.log(n_arr.astype(np.float64))

for label, plist in primorials:
    mask = np.ones(len(n_arr), dtype=bool)
    ratio = 1.0
    for q in plist:
        mask &= (n_arr % q != 0)
        ratio *= q / (q - 1.0)
    cand = n_arr[mask]
    probs = inv_ln[mask] * ratio
    # Run 10 independent Monte Carlo realizations for clean SE!
    dords = []; r_obs_l = []; r_gp_l = []; rhos = []
    for _ in range(10):
        sel = cand[rng.random(len(cand)) < probs]
        gd = gap_decomp(np.diff(sel), rng, n_perm=10)
        dords.append(gd["dord"]); r_obs_l.append(gd["r_obs"]); r_gp_l.append(gd["r_gp"]); rhos.append(gd["rho1"])
    md = float(np.mean(dords)); sd = float(np.std(dords) / math.sqrt(len(dords)))
    pct = 100.0 * md / st_p["dord"]
    z_res = (st_p["dord"] - md) / sd if sd > 0 else 0.0
    print(f"  {label:22s} | r_obs={np.mean(r_obs_l):.5f} r_gp={np.mean(r_gp_l):.5f} | d_ord={md:+.5f} +- {sd:.5f} ({pct:5.1f}% of primes) | res={st_p['dord']-md:+.5f} (z={z_res:+.1f}) | rho1={np.mean(rhos):+.5f}")

# --- Part B: Chaotic Map Return Times in 2D (Delta_r_marg, Delta_r_ord) ---
print("\n=== LS-3b: Chaotic Map Return Times in 2D (Delta_r_marg, Delta_r_ord) ===")
def map_report(name, hit_indices):
    g = np.diff(hit_indices)
    gd = gap_decomp(g, rng, n_perm=30)
    print(f"  {name:34s} | N_hits={len(hit_indices):6d} | mean_g={np.mean(g):6.2f} | d_marg={gd['dmarg']:+.5f} | d_ord={gd['dord']:+.5f} | rho1={gd['rho1']:+.5f}")

# 1. Logistic map r=4.0: x_{n+1} = 4 x (1-x), threshold x > 0.95 (mean gap ~ 10)
x = 0.123456789
hits = []
for t in range(300000):
    x = 4.0 * x * (1.0 - x)
    if x > 0.95: hits.append(t)
map_report("Logistic r=4.0 (x > 0.95)", hits)

# 2. Logistic map r=4.0, interior band 0.45 < x < 0.55 (no boundary tangency!)
x = 0.123456789
hits = []
for t in range(300000):
    x = 4.0 * x * (1.0 - x)
    if 0.45 < x < 0.55: hits.append(t)
map_report("Logistic r=4.0 (0.45 < x < 0.55)", hits)

# 3. Skew Tent map (hyperbolic): a=0.37, threshold x > 0.90
x = 0.123456789; a = 0.37
hits = []
for t in range(300000):
    x = x / a if x < a else (1.0 - x) / (1.0 - a)
    if x > 0.90: hits.append(t)
map_report("Tent map a=0.37 (x > 0.90)", hits)

# 4. Henon map (a=1.4, b=0.3), threshold x > 1.0
x, y = 0.1, 0.1
hits = []
for t in range(300000):
    xn = 1.0 - 1.4 * x * x + y
    y = 0.3 * x
    x = xn
    if x > 1.0: hits.append(t)
map_report("Henon a=1.4,b=0.3 (x > 1.0)", hits)

# 5. Chirikov Standard Map: p_{n+1} = (p_n + K sin(theta_n)) mod 2pi, theta_{n+1} = (theta_n + p_{n+1}) mod 2pi
#    K = 5.0 (strongly chaotic) vs K = 0.971635 (critical golden-KAM sticky!)
TWO_PI = 2.0 * math.pi
for K, lab in [(5.0, "Standard Map K=5.0 (chaotic)"), (1.5, "Standard Map K=1.5 (mixed)"), (0.971635, "Standard Map K=0.9716 (KAM)")]:
    p, th = 0.5, 3.14159 # start in chaotic sea near (pi, 0.5)
    hits = []
    for t in range(500000):
        p = (p + K * math.sin(th)) % TWO_PI
        th = (th + p) % TWO_PI
        if 2.8 < th < 3.5 and p < 1.0:
            hits.append(t)
    if len(hits) >= 200:
        map_report(lab, hits)
    else:
        print(f"  {lab:34s} | only {len(hits)} hits")
