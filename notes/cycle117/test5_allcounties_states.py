#!/usr/bin/env python3
"""Cycle 117 Addendum 1 — Test 5 (LS-5): All US Counties (~3,140) -> US States (51), 2023."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11705)
D = "/workspace/axiom-zero/notes/cycle117"

tot, age5 = {}, {}
with open(f"{D}/co-est2023-alldata.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "050":
            tot[r["STATE"].zfill(2) + r["COUNTY"].zfill(3)] = r
with open(f"{D}/cc-est2023-agesex-all.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        if r["SUMLEV"] == "050" and r["YEAR"] == "5":
            age5[r["STATE"].zfill(2) + r["COUNTY"].zfill(3)] = r

states = collections.defaultdict(list)
for f in sorted(tot.keys()):
    if f in age5:
        states[f[:2]].append(f)
st_list = sorted(states.keys())
zero_a65 = [f for f in tot if f in age5 and float(age5[f]["AGE65PLUS_TOT"]) <= 0]
print(f"=== LS-5: ALL US COUNTIES -> STATES (2023) [states={len(st_list)}, counties={sum(len(v) for v in states.values())}, zero_a65={zero_a65}] ===")

def ols(y, x, cov=None):
    X = np.column_stack([np.ones(len(x)), x]) if cov is None else np.column_stack([np.ones(len(x)), x, cov])
    return np.linalg.lstsq(X, y, rcond=None)[0]

def run_st(label, get_y, use_s65=False, n_boot=2000):
    recs = []
    for st in st_list:
        c_rows = []
        for f in states[st]:
            p = float(tot[f]["POPESTIMATE2023"])
            y = get_y(f)
            a65 = float(age5[f]["AGE65PLUS_TOT"])
            if p > 0 and y > 0 and (not use_s65 or a65 > 0):
                c_rows.append((p, y, a65))
        sp = sum(r[0] for r in c_rows)
        sy = sum(r[1] for r in c_rows)
        sa65 = sum(r[2] for r in c_rows)
        recs.append((sp, sy, sa65, c_rows))
    nS = len(recs)
    def calc(idxs):
        sp = np.array([recs[i][0] for i in idxs])
        sy = np.array([recs[i][1] for i in idxs])
        sa65 = np.array([recs[i][2] for i in idxs])
        c_all = [r for i in idxs for r in recs[i][3]]
        cp = np.array([r[0] for r in c_all])
        cy = np.array([r[1] for r in c_all])
        ca65 = np.array([r[2] for r in c_all])
        lx_c, ly_c = np.log10(cp), np.log10(cy)
        lx_s, ly_s = np.log10(sp), np.log10(sy)
        if use_s65:
            zc = np.log10(ca65 / cp); zs = np.log10(sa65 / sp)
            bc = ols(ly_c, lx_c, zc); bs = ols(ly_s, lx_s, zs)
            return bc[1], bs[1], bc[1] - bs[1], bc[2], bs[2]
        bc = ols(ly_c, lx_c); bs = ols(ly_s, lx_s)
        return bc[1], bs[1], bc[1] - bs[1], np.nan, np.nan

    pt = calc(np.arange(nS))
    ds = [calc(rng.integers(0, nS, nS))[2] for _ in range(n_boot)]
    lo, hi = np.percentile(ds, [2.5, 97.5])
    se = np.std(ds, ddof=1)
    ex = f" | gc={pt[3]:+.3f}, gs={pt[4]:+.3f}" if use_s65 else ""
    print(f"{label:28s}: b_cty={pt[0]:.4f}, b_st={pt[1]:.4f}, d={pt[2]:+.4f} (SE={se:.4f}, 95%CI=[{lo:+.4f}, {hi:+.4f}]){ex}")
    return pt

r_s65 = run_st("log(share65) [beta-1=grad]", lambda f: float(age5[f]["AGE65PLUS_TOT"]), False)
print(f"   -> share65 gradient: s_cty={r_s65[0]-1:+.4f}, s_state={r_s65[1]-1:+.4f}, diff={r_s65[2]:+.4f}")

r_d0 = run_st("2023 DEATHS (raw)", lambda f: float(tot[f]["DEATHS2023"]), False)
r_d1 = run_st("2023 DEATHS + log(share65)", lambda f: float(tot[f]["DEATHS2023"]), True)
print(f"   -> DEATHS |d| reduction by share65: {(1 - abs(r_d1[2])/abs(r_d0[2]))*100:.1f}%")

r_b0 = run_st("2023 BIRTHS (raw)", lambda f: float(tot[f]["BIRTHS2023"]), False)
r_b1 = run_st("2023 BIRTHS + log(share65)", lambda f: float(tot[f]["BIRTHS2023"]), True)
print(f"   -> BIRTHS |d| reduction by share65: {(1 - abs(r_b1[2])/abs(r_b0[2]))*100:.1f}%")
