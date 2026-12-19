#!/usr/bin/env python3
"""LS-1: Kepler 3+ planet orbital log-period spacing repulsion & radius coupling."""
import csv, math
from collections import defaultdict
import numpy as np
from scipy import stats

rng = np.random.default_rng(42)

# Load KOIs (CONFIRMED or CANDIDATE, not FALSE POSITIVE)
systems = defaultdict(list)
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    reader = csv.DictReader(row for row in f if not row.startswith("#"))
    for r in reader:
        if r["koi_disposition"] == "FALSE POSITIVE":
            continue
        try:
            p = float(r["koi_period"])
            rad = float(r["koi_prad"])
        except (ValueError, TypeError):
            continue
        if p > 0 and rad > 0:
            systems[r["kepid"]].append((p, rad, r["koi_disposition"]))

# Sort planets by period within each system
multi3 = {k: sorted(v, key=lambda x: x[0]) for k, v in systems.items() if len(v) >= 3}
multi4 = {k: v for k, v in multi3.items() if len(v) >= 4}
conf3 = {k: sorted([x for x in v if x[2] == "CONFIRMED"], key=lambda x: x[0])
         for k, v in systems.items()}
conf3 = {k: v for k, v in conf3.items() if len(v) >= 3}

print(f"3+ planet systems (CONF+CAND): {len(multi3)} (4+: {len(multi4)}); CONFIRMED-only 3+: {len(conf3)}")

def analyze(sys_dict, label):
    all_s = []
    all_r = []
    sys_r = []
    sys_rad_sim = []
    sys_mean_s = []
    # For 4+ systems: within-system lag-1 spacing correlation
    pairs_raw = []
    pairs_demeaned = []
    within_perm_obs = []
    sys_spacings_4p = []

    for k, pl in sys_dict.items():
        ps = np.array([x[0] for x in pl])
        rs = np.array([x[1] for x in pl])
        s = np.diff(np.log(ps))
        if np.any(s <= 0):
            continue
        all_s.extend(s)
        r_vals = np.minimum(s[:-1], s[1:]) / np.maximum(s[:-1], s[1:])
        all_r.extend(r_vals)
        sys_r.append(np.mean(r_vals))
        sys_mean_s.append(np.mean(s))
        dlnr = np.abs(np.diff(np.log(rs)))
        sys_rad_sim.append(-np.mean(dlnr))
        for i in range(len(s) - 1):
            pairs_raw.append((s[i], s[i+1]))
        if len(s) >= 3:  # 4+ planets
            sys_spacings_4p.append(s)
            sd = s - np.mean(s)
            for i in range(len(sd) - 1):
                pairs_demeaned.append((sd[i], sd[i+1]))

    all_s = np.array(all_s)
    all_r = np.array(all_r)
    sys_r = np.array(sys_r)
    sys_rad_sim = np.array(sys_rad_sim)

    # Hard-core renewal null: i.i.d. draws from empirical marginal of s (preserving system sizes)
    null_r_means = []
    for _ in range(2000):
        sim_r = []
        for k, pl in sys_dict.items():
            m = len(pl) - 1
            if m < 2: continue
            s_sim = rng.choice(all_s, size=m, replace=True)
            sim_r.extend(np.minimum(s_sim[:-1], s_sim[1:]) / np.maximum(s_sim[:-1], s_sim[1:]))
        null_r_means.append(np.mean(sim_r))
    null_r_means = np.array(null_r_means)

    # Bootstrap CI on observed mean r_tilde (cluster bootstrap over systems)
    sys_r_list = []
    for k, pl in sys_dict.items():
        s = np.diff(np.log([x[0] for x in pl]))
        if np.any(s <= 0): continue
        sys_r_list.append(np.minimum(s[:-1], s[1:]) / np.maximum(s[:-1], s[1:]))
    boot_r = []
    n_sys = len(sys_r_list)
    for _ in range(2000):
        idx = rng.integers(0, n_sys, size=n_sys)
        vals = np.concatenate([sys_r_list[i] for i in idx])
        boot_r.append(np.mean(vals))
    ci_r = np.percentile(boot_r, [2.5, 97.5])

    # Raw lag-1 corr across all adjacent pairs
    pr = np.array(pairs_raw)
    r_raw, p_raw = stats.pearsonr(pr[:,0], pr[:,1])
    rho_raw, prho_raw = stats.spearmanr(pr[:,0], pr[:,1])

    # Within-system demeaned lag-1 corr in 4+ systems vs within-system permutation null
    pd = np.array(pairs_demeaned)
    r_dm, _ = stats.pearsonr(pd[:,0], pd[:,1])
    perm_dm = []
    for _ in range(5000):
        p_pairs = []
        for s in sys_spacings_4p:
            sp = rng.permutation(s)
            sd = sp - np.mean(sp)
            for i in range(len(sd) - 1):
                p_pairs.append((sd[i], sd[i+1]))
        pp = np.array(p_pairs)
        perm_dm.append(np.corrcoef(pp[:,0], pp[:,1])[0,1])
    perm_dm = np.array(perm_dm)
    p_perm = np.mean(np.abs(perm_dm - np.mean(perm_dm)) >= np.abs(r_dm - np.mean(perm_dm)))

    # Coupling between spacing regularity and radius similarity
    rho_coup, p_coup = stats.spearmanr(sys_r, sys_rad_sim)
    # Also control for system mean spacing (partial rank correlation via residuals)
    rk_r = stats.rankdata(sys_r)
    rk_rad = stats.rankdata(sys_rad_sim)
    rk_ms = stats.rankdata(sys_mean_s)
    res_r = rk_r - np.polyval(np.polyfit(rk_ms, rk_r, 1), rk_ms)
    res_rad = rk_rad - np.polyval(np.polyfit(rk_ms, rk_rad, 1), rk_ms)
    rho_part, p_part = stats.pearsonr(res_r, res_rad)

    print(f"\n--- {label} (N_sys={n_sys}, N_pairs={len(all_r)}) ---")
    print(f"s = ln(P_i+1/P_i): min={all_s.min():.4f} (P_ratio={math.exp(all_s.min()):.3f}), median={np.median(all_s):.4f}, mean={all_s.mean():.4f}, std={all_s.std():.4f}")
    print(f"mean(r_tilde) = {all_r.mean():.4f} [95% sys-boot CI: {ci_r[0]:.4f}, {ci_r[1]:.4f}]")
    print(f"  vs Poisson=0.3863, GOE=0.5307, GUE=0.5996")
    print(f"  vs Empirical-marginal i.i.d. renewal null: {null_r_means.mean():.4f} (sd={null_r_means.std():.4f}), P_null(>=obs)={np.mean(null_r_means >= all_r.mean()):.4f}")
    print(f"Raw adjacent spacing corr: Pearson r={r_raw:.4f} (p={p_raw:.2e}), Spearman rho={rho_raw:.4f} (p={prho_raw:.2e})")
    print(f"Within-system demeaned lag-1 (4+ pl, N_sys={len(sys_spacings_4p)}, N_pairs={len(pd)}): r={r_dm:.4f} vs perm-null mean={perm_dm.mean():.4f} (sd={perm_dm.std():.4f}), two-sided p={p_perm:.4f}")
    print(f"Spacing regularity vs radius similarity: Spearman rho={rho_coup:.4f} (p={p_coup:.4f}); partial (ctrl mean_s) r={rho_part:.4f} (p={p_part:.4f})")

analyze(multi3, "ALL 3+ KOIs (CONF+CAND)")
analyze(conf3, "CONFIRMED-ONLY 3+ KOIs")
