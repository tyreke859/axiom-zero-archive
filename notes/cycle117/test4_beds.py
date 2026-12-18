#!/usr/bin/env python3
"""Cycle 117 Test 4 (LS-4) FIXED: verify what 'old' is in eurostat.pkl, then re-run beds catchment check."""
import pickle, collections
import numpy as np

rng = np.random.default_rng(11704)
with open("/workspace/axiom-zero/notes/cycle116/eurostat.pkl", "rb") as f:
    ep = pickle.load(f)

# Inspect sample values of pop, old, beds, ework2021, eres2021
for k in ("pop", "old", "beds", "ework2021", "eres2021"):
    samp = [(g, v) for (g, t), v in ep[k].items() if t == "2021" and len(g) == 4][:5]
    print(f"Sample {k}:", samp)

def get_t(key, t="2021"):
    return {g: v for (g, tm), v in ep[key].items() if tm == t and v is not None and v > 0}

pop = get_t("pop", "2021")
beds = get_t("beds", "2021")
old = get_t("old", "2021")  # NOTE: check if share (0-100) or count!
ework = get_t("ework2021", "2021")
eres = get_t("eres2021", "2021")

# Determine if 'old' is a percentage (<100) or count (>1000)
med_old = np.median([old[g] for g in old if len(g) == 4])
is_pct = med_old < 100
print(f"Median old at NUTS2 = {med_old:.2f} -> is_pct={is_pct}")

n2_geos = sorted(g for g in beds if len(g) == 4 and g in pop and g in old and not g.endswith("Z"))

def run_beds(label, use_cov=None, require_commute=False):
    geos2 = [g for g in n2_geos if (not require_commute or (g in ework and g in eres))]
    n1_map = collections.defaultdict(list)
    for g in geos2:
        n1_map[g[:3]].append(g)
    ctry_n1 = collections.Counter(g[:2] for g in n1_map)
    valid_ctries = sorted(c for c, cnt in ctry_n1.items() if cnt >= 2)
    geos2 = [g for g in geos2 if g[:2] in valid_ctries]
    n1_list = sorted(g for g in n1_map if g[:2] in valid_ctries)

    def share65_n2(g):
        return old[g] / 100.0 if is_pct else old[g] / pop[g]

    def share65_n1(ch):
        p1 = sum(pop[g] for g in ch)
        if is_pct:
            return sum((old[g] / 100.0) * pop[g] for g in ch) / p1
        return sum(old[g] for g in ch) / p1

    def make_arrays(ctry_pick):
        x2, y2, z2, c2 = [], [], [], []
        x1, y1, z1, c1 = [], [], [], []
        for idx, c in enumerate(ctry_pick):
            g2s = [g for g in geos2 if g[:2] == c]
            g1s = [g for g in n1_list if g[:2] == c]
            for g in g2s:
                x2.append(np.log10(pop[g])); y2.append(np.log10(beds[g])); c2.append(idx)
                if use_cov == "share65":
                    z2.append(np.log10(share65_n2(g)))
                elif use_cov == "commute":
                    z2.append(np.log10(ework[g] / eres[g]))
                elif use_cov == "both":
                    z2.append([np.log10(share65_n2(g)), np.log10(ework[g] / eres[g])])
            for g1 in g1s:
                ch = n1_map[g1]
                p1 = sum(pop[g] for g in ch); b1 = sum(beds[g] for g in ch)
                x1.append(np.log10(p1)); y1.append(np.log10(b1)); c1.append(idx)
                if use_cov == "share65":
                    z1.append(np.log10(share65_n1(ch)))
                elif use_cov == "commute":
                    z1.append(np.log10(sum(ework[g] for g in ch) / sum(eres[g] for g in ch)))
                elif use_cov == "both":
                    z1.append([np.log10(share65_n1(ch)), np.log10(sum(ework[g] for g in ch) / sum(eres[g] for g in ch))])
        return (np.array(x2), np.array(y2), np.array(z2) if use_cov else None, np.array(c2)), \
               (np.array(x1), np.array(y1), np.array(z1) if use_cov else None, np.array(c1))

    def fe_beta(x, y, z, c):
        u, ii = np.unique(c, return_inverse=True)
        n = np.bincount(ii)
        xd = x - (np.bincount(ii, x) / n)[ii]
        yd = y - (np.bincount(ii, y) / n)[ii]
        if z is None:
            return (xd * yd).sum() / (xd * xd).sum(), None
        if z.ndim == 1:
            zd = z - (np.bincount(ii, z) / n)[ii]
            X = np.column_stack([xd, zd])
        else:
            zds = [z[:, j] - (np.bincount(ii, z[:, j]) / n)[ii] for j in range(z.shape[1])]
            X = np.column_stack([xd] + zds)
        b = np.linalg.lstsq(X, yd, rcond=None)[0]
        return b[0], b[1:]

    a2, a1 = make_arrays(valid_ctries)
    b2, g2 = fe_beta(*a2)
    b1, g1 = fe_beta(*a1)
    d = b2 - b1
    boots = []
    for _ in range(2000):
        pick = rng.choice(valid_ctries, len(valid_ctries))
        ba2, ba1 = make_arrays(pick)
        boots.append(fe_beta(*ba2)[0] - fe_beta(*ba1)[0])
    lo, hi = np.percentile(boots, [2.5, 97.5])
    se = np.std(boots, ddof=1)
    print(f"{label:36s}: b_N2={b2:.4f}, b_N1={b1:.4f}, d21={d:+.4f} (SE={se:.4f}, 95%CI=[{lo:+.4f}, {hi:+.4f}]) [ctry={len(valid_ctries)}, N2={len(geos2)}, N1={len(n1_list)}]")
    if g2 is not None:
        print(f"    gamma_N2={np.round(g2, 3)}, gamma_N1={np.round(g1, 3)}")

print("\n=== LS-4 FIXED: EUROSTAT 2021 HOSPITAL BEDS (NUTS2 vs NUTS1, country-FE) ===")
run_beds("Beds raw (all)", None, False)
run_beds("Beds + log(share65) (all)", "share65", False)
run_beds("Beds raw (commute sample)", None, True)
run_beds("Beds + log(share65) (commute smp)", "share65", True)
run_beds("Beds + log(E_work/E_res)", "commute", True)
run_beds("Beds + share65 + commute", "both", True)
