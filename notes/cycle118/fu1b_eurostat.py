#!/usr/bin/env python3
"""Cycle 118 FU-1b: Eurostat 2021 joint H_beta + share65 (NUTS3->NUTS2) & H43.2 hospital beds (NUTS2->NUTS1)."""
import pickle, collections
import numpy as np
from scipy import stats

rng = np.random.default_rng(11802)
with open("/workspace/axiom-zero/notes/cycle116/eurostat.pkl", "rb") as f:
    ep = pickle.load(f)

print("Keys in eurostat.pkl:", sorted(ep.keys()))

def get_t(key, t="2021"):
    return {g: v for (g, tm), v in ep[key].items() if tm == t and v is not None and v > 0}

pop = get_t("pop", "2021")
old = get_t("old", "2021")
is_pct_n3 = np.median([old[g] for g in old if len(g) == 5]) < 100
is_pct_n2 = np.median([old[g] for g in old if len(g) == 4]) < 100
print(f"old is_pct: NUTS3={is_pct_n3}, NUTS2={is_pct_n2}")

def demean_by_group(arr, grps):
    out = arr.astype(float).copy()
    for g in set(grps):
        m = grps == g
        out[m] -= out[m].mean()
    return out

def fe_ols(X_cols, y, grps):
    yd = demean_by_group(y, grps)
    Xd = np.column_stack([demean_by_group(c, grps) for c in X_cols])
    b, *_ = np.linalg.lstsq(Xd, yd, rcond=None)
    return b

def analyze_nuts(key, label, fine_len=5, B_boot=1000):
    Y = get_t(key, "2021")
    coarse_len = fine_len - 1
    is_pct = is_pct_n3 if fine_len == 5 else is_pct_n2

    # Valid fine units
    f_geos = sorted(g for g in Y if len(g) == fine_len and g in pop and g in old and not g.endswith("Z"))
    c_map = collections.defaultdict(list)
    for g in f_geos:
        c_map[g[:coarse_len]].append(g)
    # Require >= 2 coarse units per country for country FE
    ctry_c = collections.Counter(cg[:2] for cg in c_map)
    valid_ctries = sorted(c for c, cnt in ctry_c.items() if cnt >= 2)
    c_list = sorted(cg for cg in c_map if cg[:2] in valid_ctries)
    c_ctry = np.array([cg[:2] for cg in c_list])

    # Precompute arrays per coarse unit
    f_lp, f_ly, f_ls65, f_ctry = [], [], [], []
    b_lp, b_ly, b_ls65, b_ln, b_shares = [], [], [], [], []
    for cg in c_list:
        ch = c_map[cg]
        ps = np.array([pop[g] for g in ch], float)
        ys = np.array([Y[g] for g in ch], float)
        s65s = np.array([old[g]/100.0 if is_pct else old[g]/pop[g] for g in ch], float)
        f_lp.append(np.log10(ps)); f_ly.append(np.log10(ys)); f_ls65.append(np.log10(s65s))
        f_ctry.append(np.array([cg[:2]] * len(ch)))
        P = ps.sum(); Ysum = ys.sum()
        s65_c = np.sum(s65s * ps) / P
        b_lp.append(np.log10(P)); b_ly.append(np.log10(Ysum)); b_ls65.append(np.log10(s65_c))
        b_ln.append(np.log10(len(ch))); b_shares.append(ps / P)

    b_lp = np.array(b_lp); b_ly = np.array(b_ly); b_ls65 = np.array(b_ls65); b_ln = np.array(b_ln)
    nC = len(c_list)

    # Cluster bootstrap over coarse units (preserving countries with >=2 sampled)
    def calc(idx):
        lp_f = np.concatenate([f_lp[i] for i in idx])
        ly_f = np.concatenate([f_ly[i] for i in idx])
        ls_f = np.concatenate([f_ls65[i] for i in idx])
        ct_f = np.concatenate([f_ctry[i] for i in idx])

        lp_b = b_lp[idx]; ly_b = b_ly[idx]; ls_b = b_ls65[idx]; ln_b = b_ln[idx]; ct_b = c_ctry[idx]

        bf_raw = fe_ols([lp_f], ly_f, ct_f)[0]
        bb_raw = fe_ols([lp_b], ly_b, ct_b)[0]
        d_raw = bf_raw - bb_raw

        bf_s65 = fe_ols([lp_f, ls_f], ly_f, ct_f)[0]
        bb_s65 = fe_ols([lp_b, ls_b], ly_b, ct_b)[0]
        d_s65 = bf_s65 - bb_s65

        # H_beta using bf_raw and bf_s65
        H_raw = np.array([np.log10(np.sum(b_shares[i] ** bf_raw)) for i in idx])
        H_s65 = np.array([np.log10(np.sum(b_shares[i] ** bf_s65)) for i in idx])
        d_conv = -fe_ols([lp_b], H_raw, ct_b)[0]

        c_H = fe_ols([lp_b, H_raw], ly_b, ct_b)
        d_H = bf_raw - c_H[0]; th_raw = c_H[1]

        c_both = fe_ols([lp_b, ls_b, H_s65], ly_b, ct_b)
        d_both = bf_s65 - c_both[0]; th_both = c_both[2]

        c_Hn = fe_ols([lp_b, H_raw, ln_b], ly_b, ct_b)
        th_Hn = c_Hn[1]; gn_Hn = c_Hn[2]
        return (bf_raw, bb_raw, d_raw, d_conv, d_s65, th_raw, d_H, th_both, d_both, th_Hn, gn_Hn)

    pt = calc(np.arange(nC))
    # Stratified bootstrap within country so country FE always valid
    ctry_idx = collections.defaultdict(list)
    for i, c in enumerate(c_ctry):
        ctry_idx[c].append(i)
    boots = []
    for _ in range(B_boot):
        idx = []
        for c in valid_ctries:
            arr = ctry_idx[c]
            idx.extend(rng.choice(arr, size=len(arr), replace=True))
        boots.append(calc(np.array(idx)))
    boots = np.array(boots)
    ci = lambda j: (np.percentile(boots[:, j], 2.5), np.percentile(boots[:, j], 97.5))

    print(f"\n=== EUROSTAT 2021 {label} (NUTS{fine_len-2}->NUTS{coarse_len-2}, {len(valid_ctries)} ctries, {nC} coarse, {sum(len(x) for x in f_lp)} fine) ===")
    print(f"  beta_fine={pt[0]:.4f}, beta_coarse={pt[1]:.4f}, d_raw={pt[2]:+.4f} [{ci(2)[0]:+.4f}, {ci(2)[1]:+.4f}]")
    print(f"  d_convex={pt[3]:+.4f}")
    print(f"  +share65: d_s65={pt[4]:+.4f} [{ci(4)[0]:+.4f}, {ci(4)[1]:+.4f}]")
    print(f"  +H_beta:  theta={pt[5]:+.3f} [{ci(5)[0]:+.3f}, {ci(5)[1]:+.3f}], d_H={pt[6]:+.4f} [{ci(6)[0]:+.4f}, {ci(6)[1]:+.4f}]")
    print(f"  +s65+H:   theta|s65={pt[7]:+.3f} [{ci(7)[0]:+.3f}, {ci(7)[1]:+.3f}], d_both={pt[8]:+.4f} [{ci(8)[0]:+.4f}, {ci(8)[1]:+.4f}]")
    print(f"  +H+logn:  theta|n={pt[9]:+.3f} [{ci(9)[0]:+.3f}, {ci(9)[1]:+.3f}], gamma_n={pt[10]:+.4f} [{ci(10)[0]:+.4f}, {ci(10)[1]:+.4f}]")

    return c_map, Y

for k, lbl in [("deaths", "Deaths"), ("births", "Births"), ("gdp", "GDP")]:
    if k in ep:
        analyze_nuts(k, lbl, fine_len=5, B_boot=1000)

c_map_beds, beds_Y = analyze_nuts("beds", "Hospital Beds (H43.2)", fine_len=4, B_boot=1000)

# Direct core-NUTS2 vs satellite-NUTS2 beds/pop concentration test for H43.2
core_rates, sat_rates = [], []
for n1, ch in sorted(c_map_beds.items()):
    if len(ch) < 2:
        continue
    ch_sorted = sorted(ch, key=lambda g: pop[g], reverse=True)
    core = ch_sorted[0]
    sats = ch_sorted[1:]
    r_core = beds_Y[core] / pop[core] * 1000.0
    r_sat = sum(beds_Y[g] for g in sats) / sum(pop[g] for g in sats) * 1000.0
    core_rates.append(r_core); sat_rates.append(r_sat)

core_rates = np.array(core_rates); sat_rates = np.array(sat_rates)
diff = core_rates - sat_rates
t_res = stats.ttest_rel(core_rates, sat_rates)
w_res = stats.wilcoxon(core_rates, sat_rates)
print(f"\n=== H43.2 CORE-vs-SATELLITE HOSPITAL BEDS/1000 POP (multi-NUTS2 NUTS1, n={len(diff)}) ===")
print(f"  Mean core={core_rates.mean():.3f}, Mean sat={sat_rates.mean():.3f}, Mean diff={diff.mean():+.3f} (median {np.median(diff):+.3f})")
print(f"  Core > Sat in {(diff > 0).sum()}/{len(diff)} ({100*(diff>0).mean():.1f}%)")
print(f"  Paired t={t_res.statistic:+.3f} (p={t_res.pvalue:.4g}), Wilcoxon p={w_res.pvalue:.4g}")
