#!/usr/bin/env python3
"""LS-3 Follow-up: Separate over-detrending (T43 within-vs-between slope) from true inner-planet Hill clearing."""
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

for lbl, conf in [("CONF+CAND", False), ("CONFIRMED-only", True)]:
    lp_all, lr_all = [], []
    lp_dm, lr_dm = [], []
    pairs = []
    for k, v in systems.items():
        vv = [x for x in v if (not conf or x[2] == "CONFIRMED")]
        if len(vv) < 2: continue
        vv.sort(key=lambda x: x[0])
        lps = np.array([math.log(x[0]) for x in vv])
        lrs = np.array([math.log(x[1]) for x in vv])
        lp_all.extend(lps); lr_all.extend(lrs)
        lp_dm.extend(lps - lps.mean()); lr_dm.extend(lrs - lrs.mean())
        for i in range(len(vv)-1):
            pairs.append((vv[i][0], vv[i+1][0], vv[i+1][0]/vv[i][0], vv[i][1], vv[i+1][1], lps[i], lps[i+1], lrs[i], lrs[i+1]))
    lp_all = np.array(lp_all); lr_all = np.array(lr_all)
    lp_dm = np.array(lp_dm); lr_dm = np.array(lr_dm)
    b_pool = float(np.polyfit(lp_all, lr_all, 1)[0])
    b_within = float(np.dot(lp_dm, lr_dm) / np.dot(lp_dm, lp_dm))
    arr = np.array(pairs)
    p1, p2, prat, r1, r2, lp1, lp2, lr1, lr2 = arr.T
    # Detrend with within-system slope
    res1 = lr1 - b_within * lp1
    res2 = lr2 - b_within * lp2
    dres = res2 - res1
    print(f"\n=== [{lbl}] b_pooled={b_pool:+.4f} vs b_within={b_within:+.4f} ===")
    for bl, mk in [("tight (<1.6)", prat < 1.6), ("mid (1.6-2.5)", (prat>=1.6)&(prat<=2.5)), ("wide (>2.5)", prat > 2.5)]:
        Sb, zb, nzb, _, _ = s_only(dres[mk])
        print(f"  {bl:15s}: S(r_within)={Sb:+.5f} (z={zb:+6.2f}, n={nzb:4d}) | mean dres={dres[mk].mean():+.4f} | ratio dlogR/dlogP={(lr2[mk]-lr1[mk]).mean()/(lp2[mk]-lp1[mk]).mean():+.4f}")
    _, _, _, pt, nt = s_only(dres[prat < 1.6])
    _, _, _, pw, nw = s_only(dres[prat > 2.5])
    St = (pt - nt)/(2*(pt+nt)); Sw = (pw - nw)/(2*(pw+nw))
    _, p_tw = stats.fisher_exact([[pt, nt], [pw, nw]])
    print(f"  Delta S_within (wide - tight) = {Sw - St:+.5f} (Fisher p={p_tw:.3e})")
    # Check Spearman of log(P2/P1) with res1 vs res2
    sp1, pv1 = stats.spearmanr(np.log(prat), res1)
    sp2, pv2 = stats.spearmanr(np.log(prat), res2)
    print(f"  Spearman(log(P2/P1), res1)={sp1:+.4f} (p={pv1:.2e}) vs res2={sp2:+.4f} (p={pv2:.2e})")
