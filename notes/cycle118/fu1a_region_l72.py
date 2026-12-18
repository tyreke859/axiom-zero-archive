#!/usr/bin/env python3
"""Cycle 118 Follow-up check on FU-1a: BEA L72 (Nonfarm proprietors) + Census-Region FE check on negative theta."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11806)
D = "/workspace/axiom-zero/notes/"
c2b, lsad = {}, {}
for r in csv.DictReader(open(D + "cycle112/cbsa_pop.csv", encoding="latin-1")):
    if r["STCOU"]: c2b[r["STCOU"]] = r["CBSA"]
    elif not r["MDIV"]: lsad[r["CBSA"]] = r["LSAD"]
met = {b for b, l in lsad.items() if l.startswith("Metropolitan")}

# Census region by state FIPS
NE = {"09","23","25","33","34","36","42","44","50"}
MW = {"17","18","19","20","26","27","29","31","38","39","46","55"}
SO = {"01","05","10","11","12","13","21","22","24","28","37","40","45","47","48","51","54"}
WE = {"02","04","06","08","15","16","30","32","35","41","49","53","56"}
def st_reg(st):
    if st in NE: return "NE"
    if st in MW: return "MW"
    if st in SO: return "SO"
    return "WE"

V = collections.defaultdict(dict)
with open(D + "cycle118/CAINC4__ALL_AREAS_1969_2025.csv", encoding="latin-1") as fp:
    rd = csv.reader(fp)
    hdr = next(rd)
    y23 = hdr.index("2023")
    for r in rd:
        if len(r) < 10: continue
        lc = r[4].strip()
        if lc in ("20", "35", "36", "42", "45", "50", "72"):
            g = r[0].strip().strip('"').strip()
            try: V[lc][g] = float(r[y23])
            except Exception: pass

mets = collections.defaultdict(list)
for c, b in c2b.items():
    if b in met: mets[b].append(c)

def ols(X, y): return np.linalg.lstsq(X, y, rcond=None)[0]

def run_reg_check(code, label):
    req = ("35","36","20") if code == "NW" else (code, "20")
    get_y = (lambda c: V["35"][c] - V["36"][c]) if code == "NW" else (lambda c: V[code][c])
    cbs = [b for b in sorted(mets) if all(all(c in V[l] for l in req) and V["20"][c]>0 and get_y(c)>0 for c in mets[b])]
    c_lp, c_ly, b_lp, b_ly, b_sh, b_reg, b_ln = [], [], [], [], [], [], []
    for b in cbs:
        cs = mets[b]
        ps = np.array([V["20"][c] for c in cs], float)
        ys = np.array([get_y(c) for c in cs], float)
        c_lp.append(np.log10(ps)); c_ly.append(np.log10(ys))
        P = ps.sum(); Y = ys.sum()
        b_lp.append(np.log10(P)); b_ly.append(np.log10(Y)); b_sh.append(ps / P); b_ln.append(np.log10(len(cs)))
        # Principal county (largest pop) determines Census Region
        p_st = cs[int(np.argmax(ps))][:2]
        b_reg.append(st_reg(p_st))
    b_lp = np.array(b_lp); b_ly = np.array(b_ly); b_ln = np.array(b_ln); b_reg = np.array(b_reg)
    all_clp = np.concatenate(c_lp); all_cly = np.concatenate(c_ly)
    beta_c = ols(np.column_stack([np.ones(len(all_clp)), all_clp]), all_cly)[1]
    beta_b = ols(np.column_stack([np.ones(len(b_lp)), b_lp]), b_ly)[1]
    H = np.array([np.log10(np.sum(s ** beta_c)) for s in b_sh])
    # Raw theta
    th_raw = ols(np.column_stack([np.ones(len(b_lp)), b_lp, H]), b_ly)[2]
    # Region FE dummies (3 dummies for MW, SO, WE; NE baseline)
    R = np.column_stack([(b_reg == r).astype(float) for r in ("MW", "SO", "WE")])
    b_r = ols(np.column_stack([np.ones(len(b_lp)), b_lp, H, R]), b_ly)
    th_reg = b_r[2]
    d_reg = beta_c - b_r[1]
    # Also check mean n_counties and mean per-capita Y by Region
    print(f"\n[{code}] {label} (CBSAs={len(cbs)}): beta_c={beta_c:.4f}, beta_b={beta_b:.4f}, d_raw={beta_c-beta_b:+.4f}")
    print(f"  theta_raw={th_raw:+.3f} -> with Region-FE: theta_reg={th_reg:+.3f}, d_reg={d_reg:+.4f}")
    for reg in ("NE", "MW", "SO", "WE"):
        m = b_reg == reg
        print(f"    {reg} (n={m.sum():3d}): mean_log10n={b_ln[m].mean():.3f}, mean_H={H[m].mean():+.4f}, mean_log(Y/P)={(b_ly[m]-b_lp[m]).mean():+.4f}")

run_reg_check("35", "Workplace earnings")
run_reg_check("50", "Wages & salaries")
run_reg_check("72", "Nonfarm proprietors' income")
