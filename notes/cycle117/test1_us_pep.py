#!/usr/bin/env python3
"""Cycle 117 Test 1 (FU-1 / LS-1): H43.1 US County vs CBSA Deaths, Births, & Counter-cases (Census PEP 2021-2023)."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11701)
D = "/workspace/axiom-zero/notes"

# 1. Load 2023 OMB CBSA delineation (Metropolitan Statistical Areas)
c2b = {}
lsad = {}
with open(f"{D}/cycle112/cbsa_pop.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["STCOU"]:
            c2b[r["STCOU"].zfill(5)] = r["CBSA"]
        elif not r["MDIV"]:
            lsad[r["CBSA"]] = r["LSAD"]
met_cbsas = {b for b, l in lsad.items() if l.startswith("Metropolitan")}

# 2. Load PEP totals (SUMLEV == '050' for counties)
tot = {}
with open(f"{D}/cycle117/co-est2023-alldata.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "050":
            fips = r["STATE"].zfill(2) + r["COUNTY"].zfill(3)
            tot[fips] = r

# 3. Load PEP age-sex (verify YEAR codes against POPESTIMATE2021..2023)
age = collections.defaultdict(dict)  # age[year_code][fips] = row
with open(f"{D}/cycle117/cc-est2023-agesex-all.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "050":
            fips = r["STATE"].zfill(2) + r["COUNTY"].zfill(3)
            age[int(r["YEAR"])][fips] = r

# Verify YEAR code mapping
yr_map = {}
sample_fips = list(tot.keys())[:200]
for y_str in ("2021", "2022", "2023"):
    best_code, best_match = None, -1
    for code, rows in age.items():
        m = sum(1 for f in sample_fips if f in rows and abs(float(rows[f]["POPESTIMATE"]) - float(tot[f][f"POPESTIMATE{y_str}"])) < 1)
        if m > best_match:
            best_match, best_code = m, code
    yr_map[y_str] = best_code
    print(f"Verified YEAR code for {y_str}: YEAR={best_code} (matched {best_match}/{len(sample_fips)} counties)")

# Build CBSA -> list of constituent counties present in both files
mets = collections.defaultdict(list)
for fips, b in c2b.items():
    if b in met_cbsas and fips in tot and fips in age[yr_map["2023"]]:
        mets[b].append(fips)
# Keep only CBSAs with all constituent counties present
full_mets = {}
expected_counts = collections.Counter(b for f, b in c2b.items() if b in met_cbsas)
for b, cs in mets.items():
    if len(cs) == expected_counts[b]:
        full_mets[b] = cs
print(f"Metropolitan CBSAs matched: {len(full_mets)}/{len(met_cbsas)}, counties: {sum(len(v) for v in full_mets.values())}")
missing_cbsas = set(met_cbsas) - set(full_mets)
if missing_cbsas:
    print(f"Missing CBSAs (e.g. CT planning regions vs legacy counties): {len(missing_cbsas)}")

def ols_slope(y, x, cov=None):
    if cov is None:
        X = np.column_stack([np.ones(len(x)), x])
    else:
        X = np.column_stack([np.ones(len(x)), x, cov])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    return beta  # [intercept, slope_x, (slope_cov...)]

def run_drift(y_str, var_name, get_y, cov_fn=None, positive_only=True, n_boot=2000):
    yc = yr_map[y_str]
    cbsa_list = sorted(full_mets.keys())
    # Precompute county and CBSA records
    c_data = []  # (cbsa_idx, pop, y, cov_num, cov_den)
    b_data = []  # (cbsa_idx, pop, y, cov_num, cov_den)
    valid_cbsas = []
    for b in cbsa_list:
        cs = full_mets[b]
        c_rows = []
        for f in cs:
            p = float(tot[f][f"POPESTIMATE{y_str}"])
            yv = get_y(f, y_str, yc)
            cn = cov_fn(f, y_str, yc) if cov_fn else None
            c_rows.append((p, yv, cn))
        bp = sum(r[0] for r in c_rows)
        by = sum(r[1] for r in c_rows)
        bcn = sum(r[2] for r in c_rows) if cov_fn else None
        if positive_only and by <= 0:
            continue
        if positive_only:
            c_rows_use = [r for r in c_rows if r[1] > 0 and r[0] > 0]
            if not c_rows_use:
                continue
        else:
            c_rows_use = [r for r in c_rows if r[0] > 0]
        idx = len(valid_cbsas)
        valid_cbsas.append(b)
        b_data.append((idx, bp, by, bcn))
        for r in c_rows_use:
            c_data.append((idx, r[0], r[1], r[2]))

    nB = len(valid_cbsas)
    # Index county rows by cbsa_idx for fast cluster bootstrap
    by_b = [[] for _ in range(nB)]
    for row in c_data:
        by_b[row[0]].append(row)

    def calc(b_indices):
        bp = np.array([b_data[i][1] for i in b_indices])
        by = np.array([b_data[i][2] for i in b_indices])
        c_sel = [r for i in b_indices for r in by_b[i]]
        cp = np.array([r[1] for r in c_sel])
        cy = np.array([r[2] for r in c_sel])
        lx_b, ly_b = np.log10(bp), np.log10(by)
        lx_c, ly_c = np.log10(cp), np.log10(cy)
        if cov_fn is not None:
            bcov = np.log10(np.array([b_data[i][3] for i in b_indices]) / bp)
            ccov = np.log10(np.array([r[3] for r in c_sel]) / cp)
            bb = ols_slope(ly_b, lx_b, bcov)
            bc = ols_slope(ly_c, lx_c, ccov)
            return bc[1], bb[1], bc[1] - bb[1], bc[2], bb[2]
        else:
            bb = ols_slope(ly_b, lx_b)
            bc = ols_slope(ly_c, lx_c)
            return bc[1], bb[1], bc[1] - bb[1], np.nan, np.nan

    all_idx = np.arange(nB)
    bc, bb, d, gc, gb = calc(all_idx)
    boots = np.empty(n_boot)
    for k in range(n_boot):
        pick = rng.integers(0, nB, nB)
        boots[k] = calc(pick)[2]
    lo, hi = np.percentile(boots, [2.5, 97.5])
    se = boots.std(ddof=1)
    nC = len(c_data)
    extra = f" | gamma_c={gc:+.3f}, gamma_b={gb:+.3f}" if cov_fn else ""
    print(f"{y_str} {var_name:28s}: b_cty={bc:.4f}, b_cbsa={bb:.4f}, d={d:+.4f} (SE={se:.4f}, 95%CI=[{lo:+.4f}, {hi:+.4f}]) [B={nB}, C={nC}]{extra}")
    return dict(bc=bc, bb=bb, d=d, se=se, lo=lo, hi=hi, nB=nB, nC=nC, gc=gc, gb=gb)

# Covariate extractors
cov_65 = lambda f, y, yc: float(age[yc][f]["AGE65PLUS_TOT"])
cov_f1544 = lambda f, y, yc: float(age[yc][f]["AGE1544_FEM"])
cov_85 = lambda f, y, yc: float(age[yc][f]["AGE85PLUS_TOT"])

print("\n=== LS-1a: DEATHS (2021, 2022, 2023) ===")
for y in ("2021", "2022", "2023"):
    r0 = run_drift(y, "DEATHS (raw)", lambda f, y, yc: float(tot[f][f"DEATHS{y}"]))
    r1 = run_drift(y, "DEATHS + log(share65)", lambda f, y, yc: float(tot[f][f"DEATHS{y}"]), cov_65)
    pct = (1 - abs(r1["d"]) / abs(r0["d"])) * 100
    print(f"   -> {y} |d| reduction by share65: {pct:.1f}%")

print("\n=== LS-1b: BIRTHS (2021, 2022, 2023) ===")
for y in ("2021", "2022", "2023"):
    r0 = run_drift(y, "BIRTHS (raw)", lambda f, y, yc: float(tot[f][f"BIRTHS{y}"]))
    r1 = run_drift(y, "BIRTHS + log(share65)", lambda f, y, yc: float(tot[f][f"BIRTHS{y}"]), cov_65)
    r2 = run_drift(y, "BIRTHS + log(share_f1544)", lambda f, y, yc: float(tot[f][f"BIRTHS{y}"]), cov_f1544)
    p1 = (1 - abs(r1["d"]) / abs(r0["d"])) * 100
    p2 = (1 - abs(r2["d"]) / abs(r0["d"])) * 100
    print(f"   -> {y} |d| reduction: share65={p1:.1f}%, share_f1544={p2:.1f}%")

print("\n=== LS-1c: COVARIATE GRADIENTS ON LOG10(POP) (2023) ===")
for nm, fn in [("share65", cov_65), ("share_f1544", cov_f1544), ("share85", cov_85)]:
    # Note: slope of log10(cov/pop) on log10(pop) = slope of log10(cov) on log10(pop) - 1
    r = run_drift("2023", f"log({nm}) [beta-1=grad]", fn)
    print(f"   -> {nm} gradient: s_county={r['bc']-1:+.4f}, s_cbsa={r['bb']-1:+.4f}, diff={r['d']:+.4f} [{r['lo']:+.4f}, {r['hi']:+.4f}]")

print("\n=== LS-1d: REGISTERED COUNTER-CASES (2023) ===")
run_drift("2023", "TOT_FEMALE (neg control)", lambda f, y, yc: float(age[yc][f]["POPEST_FEM"]))
r_im0 = run_drift("2023", "INTERNATIONALMIG>0 (raw)", lambda f, y, yc: float(tot[f]["INTERNATIONALMIG2023"]))
r_im1 = run_drift("2023", "INTERNATIONALMIG>0 + s65", lambda f, y, yc: float(tot[f]["INTERNATIONALMIG2023"]), cov_65)
ret = (abs(r_im1["d"]) / abs(r_im0["d"])) * 100
print(f"   -> INTERNATIONALMIG |d| retained after share65: {ret:.1f}%")
# Also check 2021, 2022 for INTERNATIONALMIG
for y in ("2021", "2022"):
    r0 = run_drift(y, "INTERNATIONALMIG>0 (raw)", lambda f, y, yc: float(tot[f][f"INTERNATIONALMIG{y}"]))
    r1 = run_drift(y, "INTERNATIONALMIG>0 + s65", lambda f, y, yc: float(tot[f][f"INTERNATIONALMIG{y}"]), cov_65)
    print(f"   -> {y} INTERNATIONALMIG |d| retained after share65: {abs(r1['d'])/abs(r0['d'])*100:.1f}%")
