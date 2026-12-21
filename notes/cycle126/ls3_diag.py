#!/usr/bin/env python3
"""LS-3 Diagnostic: Detrend log(R) vs log(P) to test if wide-vs-tight gap Delta S is pure monotone R(P) or genuine asymmetric gap coupling."""
import csv, math
from collections import defaultdict
import numpy as np
from scipy import stats

def s_only(dx):
    p = int((dx > 0).sum()); n = int((dx < 0).sum()); nz = p + n
    S = (p - n) / (2.0 * nz) if nz else 0.0
    z = S / (0.5 / math.sqrt(nz)) if nz else 0.0
    return S, z, nz, p, n

systems = defaultdict(list)
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    reader = csv.DictReader(row for row in f if not row.startswith("#"))
    for r in reader:
        if r["koi_disposition"] == "FALSE POSITIVE": continue
        try:
            p = float(r["koi_period"]); rad = float(r["koi_prad"])
        except (ValueError, TypeError): continue
        if p > 0 and rad > 0:
            systems[r["kepid"]].append((p, rad, r["koi_disposition"]))

# Collect all planets in 2+ planet systems to fit smooth R(P) trend
all_lp, all_lr = [], []
for v in systems.values():
    if len(v) >= 2:
        for p, rad, _ in v:
            all_lp.append(math.log(p)); all_lr.append(math.log(rad))
all_lp = np.array(all_lp); all_lr = np.array(all_lr)
# Fit degree-3 polynomial to log(R) vs log(P)
poly = np.poly1d(np.polyfit(all_lp, all_lr, 3))
# Also linear fit
lin = np.poly1d(np.polyfit(all_lp, all_lr, 1))
print(f"Global log(R) vs log(P) linear slope = {lin.coeffs[0]:+.4f} (R ~ P^{lin.coeffs[0]:.3f})")

for lbl, conf in [("CONF+CAND", False), ("CONFIRMED-only", True)]:
    pairs = []
    for k, v in systems.items():
        vv = [x for x in v if (not conf or x[2] == "CONFIRMED")]
        if len(vv) < 2: continue
        vv.sort(key=lambda x: x[0])
        for i in range(len(vv)-1):
            p1, r1, _ = vv[i]; p2, r2, _ = vv[i+1]
            lp1, lp2 = math.log(p1), math.log(p2)
            lr1, lr2 = math.log(r1), math.log(r2)
            res1, res2 = lr1 - poly(lp1), lr2 - poly(lp2)
            pairs.append((p1, p2, p2/p1, r1, r2, lr2-lr1, res2-res1))
    arr = np.array(pairs)
    p1, p2, prat, r1, r2, dlr, dres = arr.T
    S0, z0, nz0, _, _ = s_only(dres)
    print(f"\n=== LS-3 DETRENDED [{lbl}] (poly3 residual r_tilde = log R - f(log P)) ===")
    print(f"  Overall S_inc(r_tilde) = {S0:+.5f} (z={z0:+.2f}, nz={nz0})")
    for bl, mk in [("tight (<1.6)", prat < 1.6), ("mid (1.6-2.5)", (prat>=1.6)&(prat<=2.5)), ("wide (>2.5)", prat > 2.5)]:
        Sb, zb, nzb, _, _ = s_only(dres[mk])
        print(f"    {bl:15s}: S(r_tilde)={Sb:+.5f} (z={zb:+6.2f}, nz={nzb:4d}) | mean dres={dres[mk].mean():+.4f}")
    _, _, _, pt, nt = s_only(dres[prat < 1.6])
    _, _, _, pw, nw = s_only(dres[prat > 2.5])
    St = (pt - nt)/(2*(pt+nt)); Sw = (pw - nw)/(2*(pw+nw))
    _, p_tw = stats.fisher_exact([[pt, nt], [pw, nw]])
    print(f"    Delta S_detrended (wide - tight) = {Sw - St:+.5f} (Fisher p={p_tw:.3e})")
    # High-completeness detrended
    hc = (r1 >= 1.5) & (r2 >= 1.5) & (p2 < 50.0)
    _, _, _, pth, nth = s_only(dres[hc & (prat < 1.6)])
    _, _, _, pwh, nwh = s_only(dres[hc & (prat > 2.5)])
    Sth = (pth - nth)/(2*(pth+nth)); Swh = (pwh - nwh)/(2*(pwh+nwh))
    _, p_hc = stats.fisher_exact([[pth, nth], [pwh, nwh]])
    print(f"    High-completeness detrended: tight={Sth:+.4f}(n={pth+nth}) | wide={Swh:+.4f}(n={pwh+nwh}) | diff={Swh-Sth:+.4f} (p={p_hc:.3e})")
