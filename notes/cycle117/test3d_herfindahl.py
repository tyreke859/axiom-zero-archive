#!/usr/bin/env python3
"""Cycle 117 Addendum 1 — Test 3d (LS-3d): Herfindahl Generator-Scale Test on US PEP & Eurostat."""
import csv, collections, pickle
import numpy as np

rng = np.random.default_rng(11734)
D = "/workspace/axiom-zero/notes"

def ols(y, X):
    X1 = np.column_stack([np.ones(len(y)), X])
    return np.linalg.lstsq(X1, y, rcond=None)[0]

# --- Part A: US 2023 Counties -> Metro CBSAs ---
c2b, lsad = {}, {}
with open(f"{D}/cycle112/cbsa_pop.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["STCOU"]: c2b[r["STCOU"].zfill(5)] = r["CBSA"]
        elif not r["MDIV"]: lsad[r["CBSA"]] = r["LSAD"]
met_cbsas = {b for b, l in lsad.items() if l.startswith("Metropolitan")}

tot, age5 = {}, {}
with open(f"{D}/cycle117/co-est2023-alldata.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "050":
            tot[r["STATE"].zfill(2) + r["COUNTY"].zfill(3)] = r
with open(f"{D}/cycle117/cc-est2023-agesex-all.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "050" and r["YEAR"] == "5":
            age5[r["STATE"].zfill(2) + r["COUNTY"].zfill(3)] = r

mets = collections.defaultdict(list)
for f, b in c2b.items():
    if b in met_cbsas and f in tot and f in age5:
        mets[b].append(f)
exp_cnt = collections.Counter(b for f, b in c2b.items() if b in met_cbsas)
mets = {b: cs for b, cs in mets.items() if len(cs) == exp_cnt[b]}

def run_herf_us(label, get_y, use_s65=False, n_boot=2000):
    b_list = sorted(mets.keys())
    # Prepare per-CBSA records
    recs = []
    for b in b_list:
        cs = mets[b]
        c_rows = []
        for f in cs:
            p = float(tot[f]["POPESTIMATE2023"])
            y = get_y(f)
            a65 = float(age5[f]["AGE65PLUS_TOT"])
            if p > 0 and y > 0:
                c_rows.append((p, y, a65))
        if not c_rows:
            continue
        bp = sum(r[0] for r in c_rows)
        by = sum(r[1] for r in c_rows)
        ba65 = sum(r[2] for r in c_rows)
        if by <= 0:
            continue
        # Note: for H_beta we use ALL constituent counties' populations (or the positive ones for INTMIG)
        ps_all = np.array([r[0] for r in c_rows])
        recs.append((bp, by, ba65, ps_all, c_rows))

    nB = len(recs)
    def calc(idxs):
        bp = np.array([recs[i][0] for i in idxs])
        by = np.array([recs[i][1] for i in idxs])
        ba65 = np.array([recs[i][2] for i in idxs])
        c_all = [r for i in idxs for r in recs[i][4]]
        cp = np.array([r[0] for r in c_all])
        cy = np.array([r[1] for r in c_all])
        ca65 = np.array([r[2] for r in c_all])
        lx_c, ly_c = np.log10(cp), np.log10(cy)
        lx_b, ly_b = np.log10(bp), np.log10(by)
        if use_s65:
            zc = np.log10(ca65 / cp); zb = np.log10(ba65 / bp)
            b_cty = ols(ly_c, np.column_stack([lx_c, zc]))[1]
            b_cbsa_raw = ols(ly_b, np.column_stack([lx_b, zb]))[1]
            # Generalized Herfindahl at beta = b_cty
            H = np.array([np.log10(np.sum((recs[i][3] / recs[i][0])**b_cty)) for i in idxs])
            fit_h = ols(ly_b, np.column_stack([lx_b, zb, H]))
            b_cbsa_h, theta = fit_h[1], fit_h[3]
        else:
            b_cty = ols(ly_c, lx_c)[1]
            b_cbsa_raw = ols(ly_b, lx_b)[1]
            H = np.array([np.log10(np.sum((recs[i][3] / recs[i][0])**b_cty)) for i in idxs])
            fit_h = ols(ly_b, np.column_stack([lx_b, H]))
            b_cbsa_h, theta = fit_h[1], fit_h[2]
        # Pure deterministic convexity drift at b_cty
        by_syn = np.array([np.sum(recs[i][3]**b_cty) for i in idxs])
        d_conv = b_cty - ols(np.log10(by_syn), lx_b)[1]
        return b_cty, b_cbsa_raw, b_cty - b_cbsa_raw, b_cbsa_h, b_cty - b_cbsa_h, theta, d_conv

    pt = calc(np.arange(nB))
    th_b, dh_b = [], []
    for _ in range(n_boot):
        res = calc(rng.integers(0, nB, nB))
        th_b.append(res[5]); dh_b.append(res[4])
    th_ci = np.percentile(th_b, [2.5, 97.5])
    dh_ci = np.percentile(dh_b, [2.5, 97.5])
    red = (1 - abs(pt[4]) / abs(pt[2])) * 100
    print(f"{label:32s}: b_cty={pt[0]:.4f}, d_raw={pt[2]:+.4f}, d_conv(b_cty)={pt[6]:+.4f}")
    print(f"    +H_beta -> b_cbsa_H={pt[3]:.4f}, d_H={pt[4]:+.4f} [{dh_ci[0]:+.4f}, {dh_ci[1]:+.4f}] (red={red:+.1f}%), theta={pt[5]:+.3f} [{th_ci[0]:+.3f}, {th_ci[1]:+.3f}]")

print("=== LS-3d: US 2023 HERFINDAHL GENERATOR-SCALE TEST ===")
run_herf_us("2023 DEATHS (raw)", lambda f: float(tot[f]["DEATHS2023"]), False)
run_herf_us("2023 DEATHS (+share65)", lambda f: float(tot[f]["DEATHS2023"]), True)
run_herf_us("2023 BIRTHS (raw)", lambda f: float(tot[f]["BIRTHS2023"]), False)
run_herf_us("2023 INTMIG>0 (raw)", lambda f: float(tot[f]["INTERNATIONALMIG2023"]), False)

# --- Part B: Eurostat 2021 NUTS3 -> NUTS2 (country-FE) ---
with open(f"{D}/cycle116/eurostat.pkl", "rb") as f:
    ep = pickle.load(f)
pop_eu = {g: v for (g, t), v in ep["pop"].items() if t == "2021" and v and v > 0}
dth_eu = {g: v for (g, t), v in ep["deaths"].items() if t == "2021" and v and v > 0}
gdp_eu = {g: v for (g, t), v in ep["gdp"].items() if t == "2021" and v and v > 0}

def fe_ols(y, X, grp):
    u, ii = np.unique(grp, return_inverse=True)
    n = np.bincount(ii)
    yd = y - (np.bincount(ii, y) / n)[ii]
    if X.ndim == 1:
        Xd = (X - (np.bincount(ii, X) / n)[ii])[:, None]
    else:
        Xd = np.column_stack([X[:, j] - (np.bincount(ii, X[:, j]) / n)[ii] for j in range(X.shape[1])])
    return np.linalg.lstsq(Xd, yd, rcond=None)[0]

def run_herf_eu(label, ydict):
    n2_ch = collections.defaultdict(list)
    for g in pop_eu:
        if len(g) == 5 and not g.endswith("Z") and g in ydict:
            n2_ch[g[:4]].append(g)
    ctry_cnt = collections.Counter(g[:2] for g in n2_ch)
    valid_c = sorted(c for c, cnt in ctry_cnt.items() if cnt >= 2)
    n2_keys = sorted(g for g in n2_ch if g[:2] in valid_c)
    n3_keys = [g3 for g2 in n2_keys for g3 in n2_ch[g2]]

    x3 = np.log10([pop_eu[g] for g in n3_keys])
    y3 = np.log10([ydict[g] for g in n3_keys])
    c3 = np.array([g[:2] for g in n3_keys])
    b3 = fe_ols(y3, x3, c3)[0]

    p2 = np.array([sum(pop_eu[g3] for g3 in n2_ch[g2]) for g2 in n2_keys])
    y2 = np.log10([sum(ydict[g3] for g3 in n2_ch[g2]) for g2 in n2_keys])
    x2 = np.log10(p2)
    c2 = np.array([g2[:2] for g2 in n2_keys])
    b2_raw = fe_ols(y2, x2, c2)[0]
    H = np.array([np.log10(sum((pop_eu[g3] / p2[i])**b3 for g3 in n2_ch[g2])) for i, g2 in enumerate(n2_keys)])
    fit_h = fe_ols(y2, np.column_stack([x2, H]), c2)
    b2_h, theta = fit_h[0], fit_h[1]
    y2_syn = np.log10([sum(pop_eu[g3]**b3 for g3 in n2_ch[g2]) for g2 in n2_keys])
    d_conv = b3 - fe_ols(y2_syn, x2, c2)[0]
    d_raw = b3 - b2_raw; d_h = b3 - b2_h
    red = (1 - abs(d_h) / abs(d_raw)) * 100
    print(f"{label:32s}: b_N3={b3:.4f}, b_N2={b2_raw:.4f}, d32={d_raw:+.4f}, d_conv(b_N3)={d_conv:+.4f}")
    print(f"    +H_beta -> b_N2_H={b2_h:.4f}, d32_H={d_h:+.4f} (red={red:+.1f}%), theta={theta:+.3f} [ctry={len(valid_c)}, N2={len(n2_keys)}, N3={len(n3_keys)}]")

print("\n=== LS-3d: EUROSTAT 2021 NUTS3->NUTS2 HERFINDAHL TEST ===")
run_herf_eu("Eurostat 2021 DEATHS (raw)", dth_eu)
run_herf_eu("Eurostat 2021 GDP (raw)", gdp_eu)
