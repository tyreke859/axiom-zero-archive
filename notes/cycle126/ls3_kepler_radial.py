#!/usr/bin/env python3
"""LS-3: Spatial mirror of ETAS fertility-lag coupling in Kepler multi-planet systems (koi.csv)."""
import csv, math
from collections import defaultdict
import numpy as np
from scipy import stats

def s_only(dx):
    p = int((dx > 0).sum()); n = int((dx < 0).sum()); nz = p + n
    S = (p - n) / (2.0 * nz) if nz else 0.0
    z = S / (0.5 / math.sqrt(nz)) if nz else 0.0
    return S, z, nz, p, n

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
            if p > 0 and rad > 0:
                systems[r["kepid"]].append((p, rad, snr))
    pairs = []
    for k, v in systems.items():
        if len(v) < 2:
            continue
        v.sort(key=lambda x: x[0])
        for i in range(len(v) - 1):
            p1, r1, s1 = v[i]
            p2, r2, s2 = v[i+1]
            pairs.append((p1, p2, p2/p1, r1, r2, r2 - r1, math.log(r2/r1), len(v)))
    return np.array(pairs, dtype=np.float64), sum(1 for v in systems.values() if len(v) >= 2)

for lbl, conf in [("CONF+CAND", False), ("CONFIRMED-only", True)]:
    arr, nsys = load_pairs(conf)
    p1, p2, prat, r1, r2, dr, dlr, npl = arr.T
    S, z, nz, pos, neg = s_only(dr)
    print(f"\n=== LS-3 [{lbl}]: {nsys} multi-planet systems, {len(arr)} consecutive pairs ===")
    print(f"  P-LS3a Overall S_inc(R) = {S:+.5f} (z={z:+.2f}, nz={nz}, pos={pos}, neg={neg}, mean dlogR={dlr.mean():+.4f})")

    # P-LS3b: Stratify by period ratio P2/P1
    bins = [("tight (<1.6)", prat < 1.6), ("mid (1.6-2.5)", (prat >= 1.6) & (prat <= 2.5)), ("wide (>2.5)", prat > 2.5)]
    print("  P-LS3b Uncontrolled period-ratio stratification:")
    for bl, mk in bins:
        Sb, zb, nzb, pb, nb = s_only(dr[mk])
        print(f"    {bl:15s}: S={Sb:+.5f} (z={zb:+6.2f}, nz={nzb:4d}) | med P1={np.median(p1[mk]):5.1f}d, P2={np.median(p2[mk]):5.1f}d | med R1={np.median(r1[mk]):4.2f}, R2={np.median(r2[mk]):4.2f}")

    # Two-proportion test tight vs wide
    _, _, nz_t, pt, nt = s_only(dr[prat < 1.6])
    _, _, nz_w, pw, nw = s_only(dr[prat > 2.5])
    _, p_tw = stats.fisher_exact([[pt, nt], [pw, nw]])
    St, _, _, _, _ = s_only(dr[prat < 1.6])
    Sw, _, _, _, _ = s_only(dr[prat > 2.5])
    print(f"    Delta S (wide - tight) = {Sw - St:+.5f} (Fisher exact p={p_tw:.3e})")

    # Control for P1 (fixed inner-period strata) AND control for P2 (fixed outer-period strata)!
    print("  Control 1 — Fixed inner period P1 strata:")
    for pl, pm in [("P1<5d", p1 < 5), ("5<=P1<15d", (p1 >= 5) & (p1 < 15)), ("P1>=15d", p1 >= 15)]:
        St1, zt1, nzt1, _, _ = s_only(dr[pm & (prat < 1.6)])
        Sw1, zw1, nzw1, _, _ = s_only(dr[pm & (prat > 2.5)])
        print(f"    {pl:10s}: tight S={St1:+.4f}(z={zt1:+5.2f},n={nzt1:3d}) | wide S={Sw1:+.4f}(z={zw1:+5.2f},n={nzw1:3d}) | diff={Sw1-St1:+.4f}")

    print("  Control 2 — Fixed OUTER period P2 strata (kills outer-transit SNR bias!):")
    for pl, pm in [("P2<15d", p2 < 15), ("15<=P2<40d", (p2 >= 15) & (p2 < 40)), ("P2>=40d", p2 >= 40)]:
        St2, zt2, nzt2, _, _ = s_only(dr[pm & (prat < 1.6)])
        Sw2, zw2, nzw2, _, _ = s_only(dr[pm & (prat > 2.5)])
        print(f"    {pl:10s}: tight S={St2:+.4f}(z={zt2:+5.2f},n={nzt2:3d}) | wide S={Sw2:+.4f}(z={zw2:+5.2f},n={nzw2:3d}) | diff={Sw2-St2:+.4f}")

    # P-LS3c: High-completeness subsample (both R1, R2 >= 1.5 R_earth and P2 < 50 d)
    hc = (r1 >= 1.5) & (r2 >= 1.5) & (p2 < 50.0)
    Shc, zhc, nzhc, _, _ = s_only(dr[hc])
    St_hc, zt_hc, nzt_hc, pth, nth = s_only(dr[hc & (prat < 1.6)])
    Sw_hc, zw_hc, nzw_hc, pwh, nwh = s_only(dr[hc & (prat > 2.5)])
    _, p_hc = stats.fisher_exact([[pth, nth], [pwh, nwh]])
    print(f"  P-LS3c High-completeness (R1,R2>=1.5, P2<50d): ALL S={Shc:+.4f}(z={zhc:+.2f},n={nzhc})")
    print(f"    tight={St_hc:+.4f}(z={zt_hc:+.2f},n={nzt_hc}) | wide={Sw_hc:+.4f}(z={zw_hc:+.2f},n={nzw_hc}) | diff={Sw_hc-St_hc:+.4f} (Fisher p={p_hc:.3e})")
    # Also test correlation of log(P2/P1) with log(R1) vs log(R2) separately!
    r_p1, p_r1 = stats.spearmanr(np.log(prat[hc]), np.log(r1[hc]))
    r_p2, p_r2 = stats.spearmanr(np.log(prat[hc]), np.log(r2[hc]))
    print(f"    Spearman(log(P2/P1), log R1)={r_p1:+.4f} (p={p_r1:.2e}) vs log R2={r_p2:+.4f} (p={p_r2:.2e})")
