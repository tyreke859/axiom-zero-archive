#!/usr/bin/env python3
"""Cycle 117 Test 3 (LS-3): Pure Aggregation Convexity (Herfindahl Fragmentation Artifact)."""
import csv, collections, pickle
import numpy as np

D = "/workspace/axiom-zero/notes"

def ols_slope(y, x):
    X = np.column_stack([np.ones(len(x)), x])
    return np.linalg.lstsq(X, y, rcond=None)[0][1]

def fe_slope(y, x, grp):
    # Within-group demeaned OLS (country fixed effects)
    u, ii = np.unique(grp, return_inverse=True)
    n = np.bincount(ii)
    xd = x - (np.bincount(ii, x) / n)[ii]
    yd = y - (np.bincount(ii, y) / n)[ii]
    return (xd * yd).sum() / (xd * xd).sum()

# --- Part A: US 2023 County -> Metro CBSA partition ---
c2b = {}
lsad = {}
with open(f"{D}/cycle112/cbsa_pop.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["STCOU"]:
            c2b[r["STCOU"].zfill(5)] = r["CBSA"]
        elif not r["MDIV"]:
            lsad[r["CBSA"]] = r["LSAD"]
met_cbsas = {b for b, l in lsad.items() if l.startswith("Metropolitan")}

pop23 = {}
with open(f"{D}/cycle117/co-est2023-alldata.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "050":
            pop23[r["STATE"].zfill(2) + r["COUNTY"].zfill(3)] = float(r["POPESTIMATE2023"])

mets = collections.defaultdict(list)
for fips, b in c2b.items():
    if b in met_cbsas and fips in pop23:
        mets[b].append(pop23[fips])

# Keep complete CBSAs
exp_cnt = collections.Counter(b for f, b in c2b.items() if b in met_cbsas)
mets = {b: ps for b, ps in mets.items() if len(ps) == exp_cnt[b]}

print(f"=== LS-3a: US 2023 County -> CBSA Pure Convexity (B={len(mets)}, C={sum(len(v) for v in mets.values())}) ===")
# Also check correlation between #counties / Herfindahl and log10(P_G)
bp = np.array([sum(ps) for ps in mets.values()])
nc = np.array([len(ps) for ps in mets.values()])
h2 = np.array([sum((p / sum(ps))**2 for p in ps) for ps in mets.values()])
print(f"  corr(log10(P_CBSA), n_counties) = {np.corrcoef(np.log10(bp), nc)[0,1]:+.4f}")
print(f"  corr(log10(P_CBSA), HHI)        = {np.corrcoef(np.log10(bp), h2)[0,1]:+.4f}")
print(f"  fraction single-county CBSAs    = {(nc == 1).mean():.3f} ({(nc==1).sum()}/{len(nc)})")

for beta in (0.80, 0.90, 1.00, 1.10, 1.15, 1.25):
    by = np.array([sum(p**beta for p in ps) for ps in mets.values()])
    b_cbsa = ols_slope(np.log10(by), np.log10(bp))
    d_conv = beta - b_cbsa
    # Also check multi-county CBSAs only
    m = nc >= 2
    b_cbsa_m = ols_slope(np.log10(by[m]), np.log10(bp[m]))
    print(f"  beta={beta:.2f}: b_CBSA={b_cbsa:.5f}, d_convex={d_conv:+.5f}  (multi-county only: d={beta-b_cbsa_m:+.5f})")

# --- Part B: Eurostat 2021 NUTS3 -> NUTS2 partition (country-FE) ---
with open(f"{D}/cycle116/eurostat.pkl", "rb") as f:
    ep = pickle.load(f)
pop_eu = {g: v for (g, t), v in ep["pop"].items() if t == "2021" and v and v > 0}
# Group NUTS3 (len 5) into NUTS2 (len 4), and country (len 2)
n2_groups = collections.defaultdict(list)
for g, v in pop_eu.items():
    if len(g) == 5 and not g.endswith("Z"):
        n2_groups[g[:4]].append(v)

# Keep countries with >= 2 NUTS2 regions (as in E154)
ctry_n2 = collections.Counter(g[:2] for g in n2_groups)
n2_use = {g: ps for g, ps in n2_groups.items() if ctry_n2[g[:2]] >= 2}
n2_keys = sorted(n2_use.keys())
n2_bp = np.array([sum(n2_use[g]) for g in n2_keys])
n2_ctry = np.array([g[:2] for g in n2_keys])
n2_nc = np.array([len(n2_use[g]) for g in n2_keys])

print(f"\n=== LS-3b: Eurostat 2021 NUTS3 -> NUTS2 Pure Convexity (N2={len(n2_use)}, N3={sum(len(v) for v in n2_use.values())}, countries={len(set(n2_ctry))}) ===")
print(f"  fraction single-NUTS3 NUTS2 = {(n2_nc == 1).mean():.3f} ({(n2_nc==1).sum()}/{len(n2_nc)})")
for beta in (0.80, 0.90, 1.00, 1.10, 1.15, 1.25):
    by = np.array([sum(p**beta for p in n2_use[g]) for g in n2_keys])
    b_n2 = fe_slope(np.log10(by), np.log10(n2_bp), n2_ctry)
    d_conv = beta - b_n2
    print(f"  beta={beta:.2f}: b_NUTS2_FE={b_n2:.5f}, d_convex={d_conv:+.5f}")
