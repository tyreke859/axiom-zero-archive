#!/usr/bin/env python3
"""Cycle 118 FU-1a & LS-1: Herfindahl generator-scale theta on BEA CAINC4 (2023 & 2000)."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11801)
D = "/workspace/axiom-zero/notes/"

c2b = {}; lsad = {}
for r in csv.DictReader(open(D + "cycle112/cbsa_pop.csv", encoding="latin-1")):
    if r["STCOU"]:
        c2b[r["STCOU"]] = r["CBSA"]
    elif not r["MDIV"]:
        lsad[r["CBSA"]] = r["LSAD"]
met = {b for b, l in lsad.items() if l.startswith("Metropolitan")}

f = D + "cycle118/CAINC4__ALL_AREAS_1969_2025.csv"
NEED = {"10", "20", "30", "35", "36", "42", "45", "46", "47", "50", "71"}
YEARS = ("2023", "2000")
V = {y: collections.defaultdict(dict) for y in YEARS}
desc = {}
with open(f, encoding="latin-1") as fp:
    rd = csv.reader(fp)
    hdr = next(rd)
    yi = {y: hdr.index(y) for y in YEARS}
    for r in rd:
        if len(r) < 10:
            continue
        lc = r[4].strip()
        if lc not in NEED:
            continue
        if lc not in desc:
            desc[lc] = r[5].strip()
        g = r[0].strip().strip('"').strip()
        for y in YEARS:
            try:
                V[y][lc][g] = float(r[yi[y]])
            except Exception:
                pass

print("=== BEA CAINC4 LINE CODES ===")
for lc in sorted(desc, key=lambda x: int(x)):
    print(f"  L{lc}: {desc[lc]}")

def ols_fit(X, y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    return b

def analyze_flow(year, code, label, B_boot=2000):
    v = V[year]
    mets = collections.defaultdict(list)
    for c, b in c2b.items():
        if b in met:
            mets[b].append(c)

    def get_y(c):
        if code == "NW":
            return v["35"][c] - v["36"][c]
        return v[code][c]

    req = ("35", "36", "20") if code == "NW" else (code, "20")
    cb_list = []
    for b in sorted(mets):
        cs = mets[b]
        if all(all(c in v[l] for l in req) for c in cs):
            if all(v["20"][c] > 0 and get_y(c) > 0 for c in cs):
                cb_list.append(b)

    # Pre-extract per-CBSA county arrays
    c_lp = []; c_ly = []
    b_lp = []; b_ly = []; b_n = []; b_shares = []
    for b in cb_list:
        cs = mets[b]
        ps = np.array([v["20"][c] for c in cs], float)
        ys = np.array([get_y(c) for c in cs], float)
        c_lp.append(np.log10(ps))
        c_ly.append(np.log10(ys))
        P = ps.sum(); Y = ys.sum()
        b_lp.append(np.log10(P))
        b_ly.append(np.log10(Y))
        b_n.append(len(cs))
        b_shares.append(ps / P)

    b_lp = np.array(b_lp); b_ly = np.array(b_ly); b_n = np.array(b_n, float)
    b_ln = np.log10(b_n)
    all_clp = np.concatenate(c_lp); all_cly = np.concatenate(c_ly)

    def compute_stats(idx):
        lp_c = np.concatenate([c_lp[i] for i in idx])
        ly_c = np.concatenate([c_ly[i] for i in idx])
        beta_c = ols_fit(np.column_stack([np.ones(len(lp_c)), lp_c]), ly_c)[1]
        lp_b = b_lp[idx]; ly_b = b_ly[idx]; ln_b = b_ln[idx]
        beta_b = ols_fit(np.column_stack([np.ones(len(lp_b)), lp_b]), ly_b)[1]
        d_raw = beta_c - beta_b
        # H_beta using beta_c
        H = np.array([np.log10(np.sum(b_shares[i] ** beta_c)) for i in idx])
        # Deterministic convexity: regress log10(sum P_i^beta_c) = beta_c*lp_b + H on lp_b
        d_conv = -ols_fit(np.column_stack([np.ones(len(lp_b)), lp_b]), H)[1]
        # Generator-scale regression: ly_b ~ 1 + lp_b + H
        coef_H = ols_fit(np.column_stack([np.ones(len(lp_b)), lp_b, H]), ly_b)
        beta_b_H, theta = coef_H[1], coef_H[2]
        d_H = beta_c - beta_b_H
        # Disconfirmation: ly_b ~ 1 + lp_b + H + log10(n)
        coef_Hn = ols_fit(np.column_stack([np.ones(len(lp_b)), lp_b, H, ln_b]), ly_b)
        beta_b_Hn, theta_n, gamma_n = coef_Hn[1], coef_Hn[2], coef_Hn[3]
        d_Hn = beta_c - beta_b_Hn
        # Also log10(n) alone: ly_b ~ 1 + lp_b + log10(n)
        coef_n = ols_fit(np.column_stack([np.ones(len(lp_b)), lp_b, ln_b]), ly_b)
        d_nonly = beta_c - coef_n[1]
        return (beta_c, beta_b, d_raw, d_conv, theta, d_H, theta_n, gamma_n, d_Hn, d_nonly)

    nB = len(cb_list)
    pt = compute_stats(np.arange(nB))
    boots = np.array([compute_stats(rng.integers(0, nB, nB)) for _ in range(B_boot)])
    ci = lambda j: (np.percentile(boots[:, j], 2.5), np.percentile(boots[:, j], 97.5))

    H_pt = np.array([np.log10(np.sum(s ** pt[0])) for s in b_shares])
    r_H_ln = np.corrcoef(H_pt, b_ln)[0, 1]
    red_H = (1 - pt[5] / pt[2]) * 100 if abs(pt[2]) > 1e-6 else np.nan

    print(f"\n[{year}] {code:3s} ({label}) | CBSAs={nB}, counties={len(all_clp)}")
    print(f"  beta_cty={pt[0]:.4f}, beta_CBSA={pt[1]:.4f}, d_raw={pt[2]:+.4f} [{ci(2)[0]:+.4f}, {ci(2)[1]:+.4f}]")
    print(f"  d_convex(beta_cty)={pt[3]:+.4f} | corr(H, log10 n)={r_H_ln:+.3f}")
    print(f"  +H_beta: theta={pt[4]:+.3f} [{ci(4)[0]:+.3f}, {ci(4)[1]:+.3f}], d_after_H={pt[5]:+.4f} [{ci(5)[0]:+.4f}, {ci(5)[1]:+.4f}] (red={red_H:+.1f}%)")
    print(f"  +H+logn: theta|n={pt[6]:+.3f} [{ci(6)[0]:+.3f}, {ci(6)[1]:+.3f}], gamma_n={pt[7]:+.4f} [{ci(7)[0]:+.4f}, {ci(7)[1]:+.4f}], d_Hn={pt[8]:+.4f}")
    print(f"  +logn_only: d_nonly={pt[9]:+.4f} [{ci(9)[0]:+.4f}, {ci(9)[1]:+.4f}]")

FLOWS = [
    ("L35", "35", "Earnings by place of work"),
    ("NW",  "NW", "Net workplace earnings (L35-L36)"),
    ("L50", "50", "Wages and salaries"),
    ("L45", "45", "Net earnings by place of residence"),
    ("L10", "10", "Total personal income"),
    ("L46", "46", "Dividends, interest, and rent"),
    ("L47", "47", "Personal current transfer receipts"),
    ("L71", "71", "Nonfarm proprietors' income"),
]
for y in YEARS:
    print(f"\n==================== YEAR {y} ====================")
    for _, code, label in FLOWS:
        analyze_flow(y, code, label, B_boot=1000)
