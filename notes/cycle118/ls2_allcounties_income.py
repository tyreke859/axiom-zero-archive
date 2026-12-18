#!/usr/bin/env python3
"""Cycle 118 LS-2: All 3,144 US counties -> 51 states deaths & births residual with BEA per-capita income + share65 + H_beta."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11804)
D = "/workspace/axiom-zero/notes/"

# 1. Load BEA 2023 L30 (per-capita personal income) and L20 (pop) by GeoFIPS
pcinc = {}
with open(D + "cycle118/CAINC4__ALL_AREAS_1969_2025.csv", encoding="latin-1") as fp:
    rd = csv.reader(fp)
    hdr = next(rd)
    y23 = hdr.index("2023")
    for r in rd:
        if len(r) < 10: continue
        if r[4].strip() == "30":
            g = r[0].strip().strip('"').strip()
            try: pcinc[g] = float(r[y23])
            except Exception: pass

# 2. Load Census PEP 2023 counties (deaths, births, pop) & agesex (share65)
# Check exact column names from cycle117/test5_allcounties_states.py conventions
pop23, deaths23, births23, st_of = {}, {}, {}, {}
with open(D + "cycle117/co-est2023-alldata.csv", encoding="latin-1") as fp:
    for r in csv.DictReader(fp):
        if r["SUMLEV"] != "050": continue
        fips = r["STATE"].zfill(2) + r["COUNTY"].zfill(3)
        pop23[fips] = float(r["POPESTIMATE2023"])
        deaths23[fips] = float(r["DEATHS2023"])
        births23[fips] = float(r["BIRTHS2023"])
        st_of[fips] = r["STATE"].zfill(2)

# Share65 from cc-est2023-agesex-all.csv (YEAR == 5 -> 2023)
s65 = {}
with open(D + "cycle117/cc-est2023-agesex-all.csv", encoding="latin-1") as fp:
    for r in csv.DictReader(fp):
        if r["YEAR"] != "5": continue
        fips = r["STATE"].zfill(2) + r["COUNTY"].zfill(3)
        tot = float(r["POPESTIMATE"])
        p65 = float(r["AGE65PLUS_TOT"])
        if tot > 0:
            s65[fips] = p65 / tot

# Group by state
by_st = collections.defaultdict(list)
for fips in sorted(pop23):
    if fips in s65 and fips in pcinc and pop23[fips] > 0 and pcinc[fips] > 0 and s65[fips] > 0:
        by_st[st_of[fips]].append(fips)

states = sorted(by_st)
print(f"Matched counties: {sum(len(by_st[s]) for s in states)} across {len(states)} states (of {len(pop23)} PEP counties)")

def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]

def run_outcome(name, ydict, B_boot=2000):
    st_data = []
    for s in states:
        cs = [c for c in by_st[s] if ydict[c] > 0]
        if not cs: continue
        ps = np.array([pop23[c] for c in cs], float)
        ys = np.array([ydict[c] for c in cs], float)
        a65 = np.array([s65[c] for c in cs], float)
        inc = np.array([pcinc[c] for c in cs], float)
        P = ps.sum(); Y = ys.sum()
        S65 = np.sum(a65 * ps) / P
        INC = np.sum(inc * ps) / P
        st_data.append((np.log10(ps), np.log10(ys), np.log10(a65), np.log10(inc),
                        np.log10(P), np.log10(Y), np.log10(S65), np.log10(INC), ps / P))

    nS = len(st_data)
    def calc(idx):
        lpc = np.concatenate([st_data[i][0] for i in idx])
        lyc = np.concatenate([st_data[i][1] for i in idx])
        lsc = np.concatenate([st_data[i][2] for i in idx])
        lic = np.concatenate([st_data[i][3] for i in idx])

        lpb = np.array([st_data[i][4] for i in idx])
        lyb = np.array([st_data[i][5] for i in idx])
        lsb = np.array([st_data[i][6] for i in idx])
        lib = np.array([st_data[i][7] for i in idx])

        # Raw
        bc0 = ols(np.column_stack([np.ones(len(lpc)), lpc]), lyc)[1]
        bb0 = ols(np.column_stack([np.ones(len(lpb)), lpb]), lyb)[1]
        d0 = bc0 - bb0

        # +share65
        bc_s = ols(np.column_stack([np.ones(len(lpc)), lpc, lsc]), lyc)[1]
        bb_s = ols(np.column_stack([np.ones(len(lpb)), lpb, lsb]), lyb)[1]
        d_s = bc_s - bb_s

        # +pc_income
        bc_i = ols(np.column_stack([np.ones(len(lpc)), lpc, lic]), lyc)[1]
        bb_i = ols(np.column_stack([np.ones(len(lpb)), lpb, lib]), lyb)[1]
        d_i = bc_i - bb_i

        # +share65 + pc_income
        c_si = ols(np.column_stack([np.ones(len(lpc)), lpc, lsc, lic]), lyc)
        b_si = ols(np.column_stack([np.ones(len(lpb)), lpb, lsb, lib]), lyb)
        d_si = c_si[1] - b_si[1]

        # H_beta using bc_si (after covariates) and bc0 (raw)
        H0 = np.array([np.log10(np.sum(st_data[i][8] ** bc0)) for i in idx])
        Hsi = np.array([np.log10(np.sum(st_data[i][8] ** c_si[1])) for i in idx])

        # +H_beta raw
        b_H0 = ols(np.column_stack([np.ones(len(lpb)), lpb, H0]), lyb)
        d_H0 = bc0 - b_H0[1]; th0 = b_H0[2]

        # +share65 + pc_income + H_beta
        b_all = ols(np.column_stack([np.ones(len(lpb)), lpb, lsb, lib, Hsi]), lyb)
        d_all = c_si[1] - b_all[1]; th_all = b_all[4]

        # Covariate slopes on log10(pop)
        s_inc_c = ols(np.column_stack([np.ones(len(lpc)), lpc]), lic)[1]
        s_inc_b = ols(np.column_stack([np.ones(len(lpb)), lpb]), lib)[1]
        return (bc0, bb0, d0, d_s, d_i, d_si, d_H0, th0, d_all, th_all, c_si[2], c_si[3], s_inc_c, s_inc_b)

    pt = calc(np.arange(nS))
    boots = np.array([calc(rng.integers(0, nS, nS)) for _ in range(B_boot)])
    ci = lambda j: (np.percentile(boots[:, j], 2.5), np.percentile(boots[:, j], 97.5))
    red_all = (1 - pt[8] / pt[2]) * 100 if abs(pt[2]) > 1e-6 else np.nan
    red_si = (1 - pt[5] / pt[2]) * 100 if abs(pt[2]) > 1e-6 else np.nan

    print(f"\n=== ALL-COUNTIES -> STATES: {name} (n_states={nS}, n_cty={sum(len(st_data[i][0]) for i in range(nS))}) ===")
    print(f"  Raw:             beta_cty={pt[0]:.4f}, beta_st={pt[1]:.4f}, d_raw={pt[2]:+.4f} [{ci(2)[0]:+.4f}, {ci(2)[1]:+.4f}]")
    print(f"  +share65:        d_s65={pt[3]:+.4f} [{ci(3)[0]:+.4f}, {ci(3)[1]:+.4f}]")
    print(f"  +pc_income:      d_inc={pt[4]:+.4f} [{ci(4)[0]:+.4f}, {ci(4)[1]:+.4f}]")
    print(f"  +s65+pc_income:  d_si={pt[5]:+.4f} [{ci(5)[0]:+.4f}, {ci(5)[1]:+.4f}] (red={red_si:+.1f}%) | gamma_s65={pt[10]:+.3f}, gamma_inc={pt[11]:+.3f}")
    print(f"  +H_beta (raw):   d_H0={pt[6]:+.4f} [{ci(6)[0]:+.4f}, {ci(6)[1]:+.4f}], theta0={pt[7]:+.3f} [{ci(7)[0]:+.3f}, {ci(7)[1]:+.3f}]")
    print(f"  +s65+inc+H_beta: d_all={pt[8]:+.4f} [{ci(8)[0]:+.4f}, {ci(8)[1]:+.4f}] (red={red_all:+.1f}%), theta_all={pt[9]:+.3f} [{ci(9)[0]:+.3f}, {ci(9)[1]:+.3f}]")
    print(f"  Income gradient: s_inc_cty={pt[12]:+.4f}, s_inc_st={pt[13]:+.4f}, diff={pt[12]-pt[13]:+.4f}")

run_outcome("Deaths 2023", deaths23)
run_outcome("Births 2023", births23)
