#!/usr/bin/env python3
"""LS-2: Beyond the Photoevaporation Valley — Within-System Exoplanet Size-Ordering (b_within)
for Outer Pairs (P1 > 20 d) & Mutual-Detectability SNR Censoring on Kepler KOI."""
import csv, math
from collections import defaultdict
import numpy as np
from scipy import stats

def load_pairs(confirmed_only=False):
    systems = defaultdict(list)
    with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
        reader = csv.DictReader(row for row in f if not row.startswith("#"))
        for r in reader:
            disp = r["koi_disposition"]
            if disp == "FALSE POSITIVE":
                continue
            if confirmed_only and disp != "CONFIRMED":
                continue
            try:
                p = float(r["koi_period"])
                rad = float(r["koi_prad"])
                snr = float(r.get("koi_model_snr", "nan") or "nan")
            except (ValueError, TypeError):
                continue
            if p > 0 and rad > 0 and not math.isnan(snr) and snr > 0:
                systems[r["kepid"]].append((p, rad, snr))
    pairs = []
    for kepid, pls in systems.items():
        if len(pls) < 2:
            continue
        pls.sort(key=lambda x: x[0])
        for i in range(len(pls) - 1):
            p1, r1, snr1 = pls[i]
            p2, r2, snr2 = pls[i + 1]
            # Projected SNR of inner planet if placed at outer planet's period P2:
            # SNR ~ (R/R*)^2 * sqrt(N_tr * t_dur) ~ R^2 * P^(-1/3)
            snr1_at_p2 = snr1 * ((p1 / p2) ** (1.0 / 3.0))
            pairs.append((kepid, len(pls), p1, p2, r1, r2, snr1, snr2, snr1_at_p2))
    return pairs

def analyze(label, pairs):
    if len(pairs) < 10:
        print(f"  {label:46s}: n={len(pairs)} (too small)")
        return
    dlnP = np.array([math.log(x[3] / x[2]) for x in pairs])
    dlnR = np.array([math.log(x[5] / x[4]) for x in pairs])
    pos = int((dlnR > 0).sum()); neg = int((dlnR < 0).sum()); nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    zS = S / (0.5 / math.sqrt(nz))
    # OLS through origin (since within-pair difference) AND slope of dlnR vs dlnP
    b_orig = float(np.sum(dlnP * dlnR) / np.sum(dlnP ** 2))
    # SE of b_orig
    resid = dlnR - b_orig * dlnP
    se_b = math.sqrt(float(np.sum(resid**2)) / max(1, len(pairs) - 1) / float(np.sum(dlnP**2)))
    t_b = b_orig / se_b
    p_b = 2 * stats.t.sf(abs(t_b), df=len(pairs) - 1)
    med_ratio = float(np.median([x[5] / x[4] for x in pairs]))
    print(f"  {label:46s}: n={len(pairs):4d} | S={S:+.4f} (z={zS:+6.2f}) | b_within={b_orig:+.4f}+/-{se_b:.4f} (t={t_b:+6.2f}, p={p_b:.2e}) | med(R2/R1)={med_ratio:.3f}")

for mode_name, conf in [("CONFIRMED + CANDIDATE", False), ("CONFIRMED ONLY", True)]:
    print(f"\n=== {mode_name} ===")
    ps = load_pairs(confirmed_only=conf)
    analyze("All adjacent pairs", ps)
    analyze("Inner pairs (P1 <= 10 d)", [x for x in ps if x[2] <= 10])
    analyze("Mid pairs (10 < P1 <= 20 d)", [x for x in ps if 10 < x[2] <= 20])
    analyze("Outer pairs (P1 > 20 d, beyond Fulton valley)", [x for x in ps if x[2] > 20])
    analyze("Very outer pairs (P1 > 30 d)", [x for x in ps if x[2] > 30])
    analyze("Mutual-SNR safe (SNR1@P2 >= 15 & SNR2 >= 15)", [x for x in ps if x[8] >= 15 and x[7] >= 15])
    analyze("Mutual-SNR safe (SNR1@P2 >= 25 & SNR2 >= 25)", [x for x in ps if x[8] >= 25 and x[7] >= 25])
    analyze("BOTH: P1 > 20 d AND SNR1@P2 >= 15 & SNR2 >= 15", [x for x in ps if x[2] > 20 and x[8] >= 15 and x[7] >= 15])
    analyze("BOTH: P1 > 20 d AND SNR1@P2 >= 25 & SNR2 >= 25", [x for x in ps if x[2] > 20 and x[8] >= 25 and x[7] >= 25])
    analyze("Sub-Neptune/Super-Earth only (R1,R2 <= 4 Re)", [x for x in ps if x[4] <= 4 and x[5] <= 4])
    analyze("Sub-Neptune/SE + P1 > 20 d + SNR1@P2 >= 15", [x for x in ps if x[4] <= 4 and x[5] <= 4 and x[2] > 20 and x[8] >= 15 and x[7] >= 15])
