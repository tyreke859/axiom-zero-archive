#!/usr/bin/env python3
"""Cycle 117 Test 2b (LS-2b): Endotherms vs Ectotherms in bas_metabolic_rates.csv (pooled vs within-genus)."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11722)
K = "/workspace/axiom-zero/notes/session_kleiber"

# Check units across classes first!
lines = [l for l in open(f"{K}/bas_metabolic_rates.csv") if not l.startswith("#")]
rows = list(csv.DictReader(lines))
units_by_cls = collections.defaultdict(collections.Counter)
for r in rows:
    units_by_cls[r["Class"].strip()][(r["Unit (MR) [e]"].strip(), r["Usage [f]"].strip())] += 1
print("=== UNITS & USAGE BY CLASS ===")
for c, cnt in sorted(units_by_cls.items(), key=lambda kv: -sum(kv[1].values())):
    print(f"  {c:16s}: {dict(cnt)}")

# Unit conversions to Watts (let's verify against bas_mammals_used.csv!)
# Check what conversions session_kleiber used!
def to_watts(val, unit):
    u = unit.strip()
    if u == "W": return val
    if u == "mW": return val * 1e-3
    if u == "uW": return val * 1e-6
    if u == "J/h": return val / 3600.0
    if u == "kJ/d": return val * 1000.0 / 86400.0
    if u == "ml O2/h": return val * 20.1 / 3600.0  # standard 20.1 J/ml O2
    if u == "ml O2/min": return val * 20.1 / 60.0
    if u == "mg O2/h": return val * 14.1 / 3600.0  # ~14.1 J/mg O2
    if u == "umol O2/h": return val * 0.45 / 3600.0
    return None

def within_fe(lm, lw, grp, cov=None, minrange=0.3):
    grp = np.array(grp)
    keep = np.zeros(len(lm), bool)
    for g in set(grp):
        k = grp == g
        if k.sum() >= 2 and np.ptp(lm[k]) >= minrange:
            keep |= k
    if keep.sum() < 5:
        return np.nan, np.nan, 0, 0
    u, ii = np.unique(grp[keep], return_inverse=True)
    n = np.bincount(ii)
    x = lm[keep] - (np.bincount(ii, lm[keep]) / n)[ii]
    y = lw[keep] - (np.bincount(ii, lw[keep]) / n)[ii]
    if cov is None:
        return (x * y).sum() / (x * x).sum(), np.nan, int(keep.sum()), len(u)
    z = cov[keep] - (np.bincount(ii, cov[keep]) / n)[ii]
    X = np.column_stack([x, z])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    return b[0], b[1], int(keep.sum()), len(u)

def pooled_ols(lm, lw, cov=None):
    if cov is None:
        X = np.column_stack([np.ones(len(lm)), lm])
        return np.linalg.lstsq(X, lw, rcond=None)[0][1], np.nan
    X = np.column_stack([np.ones(len(lm)), lm, cov])
    b = np.linalg.lstsq(X, lw, rcond=None)[0]
    return b[1], b[2]

def boot_cls(lm, lw, tb, grp, minrange=0.3, n_boot=1000):
    grp = np.array(grp)
    uniq = sorted(set(grp))
    by_g = {g: np.where(grp == g)[0] for g in uniq}
    bp0, _ = pooled_ols(lm, lw)
    bw0, _, nw, kw = within_fe(lm, lw, grp, None, minrange)
    if np.isnan(bw0) or kw < 3:
        return None
    bp1, gp1 = pooled_ols(lm, lw, tb)
    bw1, gw1, _, _ = within_fe(lm, lw, grp, tb, minrange)
    s_p, _ = pooled_ols(lm, tb)
    s_w, _, _, _ = within_fe(lm, tb, grp, None, minrange)
    d0s, d1s = [], []
    for _ in range(n_boot):
        pick = rng.choice(uniq, len(uniq))
        idx = np.concatenate([by_g[g] for g in pick])
        lab = np.concatenate([[i] * len(by_g[g]) for i, g in enumerate(pick)])
        a0, _ = pooled_ols(lm[idx], lw[idx])
        b0, _, _, _ = within_fe(lm[idx], lw[idx], lab, None, minrange)
        a1, _ = pooled_ols(lm[idx], lw[idx], tb[idx])
        b1, _, _, _ = within_fe(lm[idx], lw[idx], lab, tb[idx], minrange)
        if not np.isnan(b0) and not np.isnan(b1):
            d0s.append(b0 - a0); d1s.append(b1 - a1)
    return dict(
        n=len(lm), nw=nw, kw=kw,
        bp0=bp0, bw0=bw0, d0=bw0-bp0, ci0=np.percentile(d0s, [2.5, 97.5]),
        bp1=bp1, bw1=bw1, d1=bw1-bp1, ci1=np.percentile(d1s, [2.5, 97.5]),
        gp1=gp1, gw1=gw1, s_p=s_p, s_w=s_w, ds=s_w-s_p
    )

print("\n=== LS-2b RESULTS BY CLASS (Usage==1, valid M, W, Tb) ===")
by_cls = collections.defaultdict(list)
for r in rows:
    if r["Usage [f]"].strip() != "1":
        continue
    try:
        m = float(r["Mb [b]"]); tb = float(r["Tb [c]"]); mr = float(r["MR [d]"])
        w = to_watts(mr, r["Unit (MR) [e]"])
        sp = r["Species"].strip()
        if m > 0 and w is not None and w > 0 and np.isfinite(tb) and sp:
            by_cls[r["Class"].strip()].append((m, w, tb, sp.split()[0]))
    except Exception:
        pass

for cls, items in sorted(by_cls.items(), key=lambda kv: -len(kv[1])):
    if len(items) < 20:
        continue
    lm = np.log10([x[0] for x in items])
    lw = np.log10([x[1] for x in items])
    tb = np.array([x[2] for x in items])
    gn = [x[3] for x in items]
    for mr in (0.3, 0.0):
        res = boot_cls(lm, lw, tb, gn, mr, 1000)
        if res is None:
            print(f"  {cls:14s} (mr>={mr}): insufficient multi-species genera (n={len(items)})")
            continue
        red = (1 - abs(res["d1"]) / abs(res["d0"])) * 100 if abs(res["d0"]) > 1e-6 else 0.0
        print(f"  {cls:14s} (mr>={mr}, n={res['n']}, nw={res['nw']}, k_gen={res['kw']}):")
        print(f"    raw MR: bp={res['bp0']:.4f}, bw={res['bw0']:.4f}, d={res['d0']:+.4f} [{res['ci0'][0]:+.4f}, {res['ci0'][1]:+.4f}]")
        print(f"    +Tb   : bp={res['bp1']:.4f}, bw={res['bw1']:.4f}, d={res['d1']:+.4f} [{res['ci1'][0]:+.4f}, {res['ci1'][1]:+.4f}] (red={red:+.1f}%, gp={res['gp1']:+.4f}, gw={res['gw1']:+.4f})")
        print(f"    s_Tb  : pooled={res['s_p']:+.3f}, within={res['s_w']:+.3f}, ds={res['ds']:+.3f} degC/dec | gamma_p*ds={res['gp1']*res['ds']:+.4f}")
