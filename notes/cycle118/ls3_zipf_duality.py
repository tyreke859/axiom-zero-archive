#!/usr/bin/env python3
"""Cycle 118 LS-3: Cross-archive T29 x T43 Dual Fixed Point at 1 (Zipf zeta vs Urban Scaling beta under fragmentation)."""
import csv, pickle, collections
import numpy as np

rng = np.random.default_rng(11805)
D = "/workspace/axiom-zero/notes/"

def ols_slope(x, y):
    X = np.column_stack([np.ones(len(x)), x])
    return float(np.linalg.lstsq(X, y, rcond=None)[0][1])

def gi_zipf(vals, k):
    """Gabaix-Ibragimov (2011) OLS Zipf estimator: log(rank - 0.5) = a - zeta * log(size), SE = zeta * sqrt(2/k)."""
    s = np.sort(np.asarray(vals, float))[::-1][:k]
    r = np.arange(1, len(s) + 1, dtype=float) - 0.5
    lx = np.log10(s); ly = np.log10(r)
    zeta = -ols_slope(lx, ly)
    se = zeta * np.sqrt(2.0 / len(s))
    return zeta, se

def analyze_partition(name, groups_dict):
    """groups_dict: coarse_id -> list of fine populations."""
    fine_all = []
    coarse_P, Neff, n_sub, max_share = [], [], [], []
    shares_list = []
    for g, ps in sorted(groups_dict.items()):
        ps = np.array([p for p in ps if p > 0], float)
        if len(ps) == 0: continue
        P = ps.sum()
        sh = ps / P
        hhi = np.sum(sh ** 2)
        fine_all.extend(ps)
        coarse_P.append(P)
        Neff.append(1.0 / hhi)
        n_sub.append(len(ps))
        max_share.append(sh.max())
        shares_list.append(sh)

    coarse_P = np.array(coarse_P); Neff = np.array(Neff); n_sub = np.array(n_sub, float)
    fine_all = np.array(fine_all)
    lp = np.log10(coarse_P)
    alpha_neff = ols_slope(lp, np.log10(Neff))
    alpha_n = ols_slope(lp, np.log10(n_sub))

    # Compare to deterministic d_convex(beta)/(beta-1) at beta=1.15 and beta=0.85
    def dconv_ratio(beta):
        H = np.array([np.log10(np.sum(sh ** beta)) for sh in shares_list])
        d_conv = -ols_slope(lp, H)
        return d_conv / (beta - 1.0)

    c_115 = dconv_ratio(1.15)
    c_085 = dconv_ratio(0.85)
    # Local derivative at beta=1: d/dbeta H_beta |_{beta=1} = sum sh * log10(sh) = -Shannon_entropy(base 10)
    ent = np.array([-np.sum(sh * np.log10(sh)) for sh in shares_list])
    alpha_shannon = ols_slope(lp, ent)  # EXACT slope of log10(N_shannon) on log10(P)!

    print(f"\n=== PARTITION: {name} (coarse={len(coarse_P)}, fine={len(fine_all)}) ===")
    print(f"  Mean max_share (core dominance) = {np.mean(max_share):.3f} (median {np.median(max_share):.3f})")
    print(f"  Fragmentation exponents vs log10(P_G):")
    print(f"    alpha_Neff (1/HHI)   = {alpha_neff:.4f}")
    print(f"    alpha_Shannon (exp H)= {alpha_shannon:.4f}  <-- EXACT local beta->1 derivative of d_convex/(beta-1)!")
    print(f"    alpha_n (raw count)  = {alpha_n:.4f}")
    print(f"  Convexity contraction d_convex/(beta-1):")
    print(f"    at beta=1.15: {c_115:.4f}  (diff from alpha_Neff = {c_115 - alpha_neff:+.4f}, from alpha_Shannon = {c_115 - alpha_shannon:+.4f})")
    print(f"    at beta=0.85: {c_085:.4f}  (diff from alpha_Neff = {c_085 - alpha_neff:+.4f}, from alpha_Shannon = {c_085 - alpha_shannon:+.4f})")

    print(f"  Gabaix-Ibragimov Zipf exponents (zeta_coarse vs zeta_fine):")
    for k in (50, 100, 135, 200):
        if len(coarse_P) < k or len(fine_all) < k: continue
        zc, sec = gi_zipf(coarse_P, k)
        zf, sef = gi_zipf(fine_all, k)
        obs_diff = zf - zc
        pred_neff = (alpha_neff / (1.0 - alpha_neff)) * (zc - 1.0)
        pred_shan = (alpha_shannon / (1.0 - alpha_shannon)) * (zc - 1.0)
        print(f"    k={k:3d}: z_coarse={zc:.4f}±{sec:.4f}, z_fine={zf:.4f}±{sef:.4f} | obs(zf-zc)={obs_diff:+.4f} | pred(Neff)={pred_neff:+.4f}, pred(Shan)={pred_shan:+.4f}")

# 1. US Metro CBSAs (2023 PEP)
c2b, lsad = {}, {}
for r in csv.DictReader(open(D + "cycle112/cbsa_pop.csv", encoding="latin-1")):
    if r["STCOU"]: c2b[r["STCOU"]] = r["CBSA"]
    elif not r["MDIV"]: lsad[r["CBSA"]] = r["LSAD"]
met = {b for b, l in lsad.items() if l.startswith("Metropolitan")}

pop23 = {}
st_groups = collections.defaultdict(list)
for r in csv.DictReader(open(D + "cycle117/co-est2023-alldata.csv", encoding="latin-1")):
    if r["SUMLEV"] != "050": continue
    fips = r["STATE"].zfill(2) + r["COUNTY"].zfill(3)
    p = float(r["POPESTIMATE2023"])
    pop23[fips] = p
    st_groups[r["STATE"].zfill(2)].append(p)

cbsa_groups = collections.defaultdict(list)
for fips, b in c2b.items():
    if b in met and fips in pop23:
        cbsa_groups[b].append(pop23[fips])

analyze_partition("US Counties -> Metro CBSAs (2023)", cbsa_groups)
analyze_partition("US Counties -> States (2023)", st_groups)

# 2. Eurostat NUTS3 -> NUTS2 (2021)
with open(D + "cycle116/eurostat.pkl", "rb") as f:
    ep = pickle.load(f)
epop = {g: v for (g, tm), v in ep["pop"].items() if tm == "2021" and v is not None and v > 0}
n2_groups = collections.defaultdict(list)
for g, p in epop.items():
    if len(g) == 5 and not g.endswith("Z"):
        n2_groups[g[:4]].append(p)
analyze_partition("Eurostat NUTS3 -> NUTS2 (2021)", n2_groups)

# 3. Synthetic verification of the dual fixed point under uniform vs core-dominant fragmentation
print("\n=== SYNTHETIC CHECK: UNIFORM vs CORE-DOMINANT FRAGMENTATION (zeta_c=1.20, alpha=0.30) ===")
N_syn = 2000
u = rng.uniform(0, 1, N_syn)
P_syn = (1.0 - u) ** (-1.0 / 1.20) * 1e5  # exact Pareto zeta_c = 1.20
# Uniform split into round((P/Pmin)^0.30) equal pieces
pmin = P_syn.min()
uni_groups = {}
core_groups = {}
for i, P in enumerate(P_syn):
    m = max(1, int(round((P / pmin) ** 0.30)))
    uni_groups[i] = [P / m] * m
    # Core-dominant split: 60% in core county, 40% split among m-1 satellites
    if m == 1:
        core_groups[i] = [P]
    else:
        core_groups[i] = [0.6 * P] + [0.4 * P / (m - 1)] * (m - 1)

analyze_partition("Synthetic UNIFORM split (zeta_c=1.20, alpha=0.30)", uni_groups)
analyze_partition("Synthetic CORE-60% split (zeta_c=1.20, alpha=0.30)", core_groups)
