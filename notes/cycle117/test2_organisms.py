#!/usr/bin/env python3
"""Cycle 117 Test 2 (LS-2): Organism-Side T43 x T06 — Metabolic Rate & Body Temperature (Tb) Across Taxonomic Levels."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11702)
K = "/workspace/axiom-zero/notes/session_kleiber"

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
        sl = (x * y).sum() / (x * x).sum()
        return sl, np.nan, int(keep.sum()), len(u)
    z = cov[keep] - (np.bincount(ii, cov[keep]) / n)[ii]
    X = np.column_stack([x, z])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    return b[0], b[1], int(keep.sum()), len(u)

def pooled_ols(lm, lw, cov=None):
    if cov is None:
        X = np.column_stack([np.ones(len(lm)), lm])
        b = np.linalg.lstsq(X, lw, rcond=None)[0]
        return b[1], np.nan
    X = np.column_stack([np.ones(len(lm)), lm, cov])
    b = np.linalg.lstsq(X, lw, rcond=None)[0]
    return b[1], b[2]

def boot_drift(lm, lw, grp, cov=None, minrange=0.3, n_boot=1000):
    grp = np.array(grp)
    uniq = sorted(set(grp))
    by_g = {g: np.where(grp == g)[0] for g in uniq}
    # Point estimate
    b_p, g_p = pooled_ols(lm, lw, cov)
    b_w, g_w, n_w, k_w = within_fe(lm, lw, grp, cov, minrange)
    d_pt = b_w - b_p
    ds = []
    for _ in range(n_boot):
        pick = rng.choice(uniq, len(uniq))
        idx = np.concatenate([by_g[g] for g in pick])
        lab = np.concatenate([[i] * len(by_g[g]) for i, g in enumerate(pick)])
        bp, _ = pooled_ols(lm[idx], lw[idx], cov[idx] if cov is not None else None)
        bw, _, _, _ = within_fe(lm[idx], lw[idx], lab, cov[idx] if cov is not None else None, minrange)
        if not np.isnan(bw):
            ds.append(bw - bp)
    lo, hi = np.percentile(ds, [2.5, 97.5])
    return dict(bp=b_p, bw=b_w, d=d_pt, lo=lo, hi=hi, gp=g_p, gw=g_w, nw=n_w, kw=k_w)

# --- Part A: LS-2a Mammals (bas_mammals_used.csv + gbif_orders.csv) ---
B = [r for r in csv.DictReader(open(f"{K}/bas_mammals_used.csv")) if r["use"] == "1"]
G = {r["Species"]: r for r in csv.DictReader(open(f"{K}/gbif_orders.csv"))}

sp, M, W, Tb, O, Fm, Gn = [], [], [], [], [], [], []
for r in B:
    s = r["species"].strip()
    g = G.get(s)
    if g is None or not g["order"] or not g["family"]:
        continue
    try:
        m = float(r["M"]); w = float(r["W"]); tb = float(r["Tb"])
        if m > 0 and w > 0 and np.isfinite(tb):
            sp.append(s); M.append(m); W.append(w); Tb.append(tb)
            O.append(g["order"]); Fm.append(g["family"]); Gn.append(s.split()[0])
    except Exception:
        pass

lm = np.log10(M); lw = np.log10(W); tb = np.array(Tb); invT = 1000.0 / (tb + 273.15)
print(f"=== LS-2a: MAMMALS WITH Tb (n={len(sp)} of {len(B)}, orders={len(set(O))}, families={len(set(Fm))}, genera={len(set(Gn))}) ===")
s_tb_p, _ = pooled_ols(lm, tb)
print(f"  Pooled: beta_BMR={pooled_ols(lm, lw)[0]:.4f}, beta_BMR(+Tb)={pooled_ols(lm, lw, tb)[0]:.4f} (gamma_Tb={pooled_ols(lm, lw, tb)[1]:+.4f}), s_Tb={s_tb_p:+.4f} degC/dec")

for nm, grp in [("order", O), ("family", Fm), ("genus", Gn)]:
    for mr in (0.3, 0.0):
        r0 = boot_drift(lm, lw, grp, None, mr, 1000)
        r1 = boot_drift(lm, lw, grp, tb, mr, 1000)
        r2 = boot_drift(lm, lw, grp, invT, mr, 1000)
        s_tb_w, _, _, _ = within_fe(lm, tb, grp, None, mr)
        ds_tb = s_tb_w - s_tb_p
        pred_omitted = r1["gw"] * ds_tb
        print(f"  within-{nm:6s} (mr>={mr}, n={r0['nw']}, k={r0['kw']}):")
        print(f"    raw BMR  : bp={r0['bp']:.4f}, bw={r0['bw']:.4f}, d={r0['d']:+.4f} [{r0['lo']:+.4f}, {r0['hi']:+.4f}]")
        print(f"    +Tb      : bp={r1['bp']:.4f}, bw={r1['bw']:.4f}, d={r1['d']:+.4f} [{r1['lo']:+.4f}, {r1['hi']:+.4f}] (gamma_w={r1['gw']:+.4f})")
        print(f"    +1000/T_K: bp={r2['bp']:.4f}, bw={r2['bw']:.4f}, d={r2['d']:+.4f} [{r2['lo']:+.4f}, {r2['hi']:+.4f}]")
        print(f"    s_Tb     : pooled={s_tb_p:+.4f}, within={s_tb_w:+.4f}, ds_Tb={ds_tb:+.4f} -> gamma*ds_Tb={pred_omitted:+.4f}")

# --- Part B: LS-2b All Classes in bas_metabolic_rates.csv (Endotherms vs Ectotherms, pooled vs within-genus) ---
print("\n=== LS-2b: ALL CLASSES IN bas_metabolic_rates.csv (POOLED vs WITHIN-GENUS) ===")
# Parse header skipping '#' comment lines
lines = [l for l in open(f"{K}/bas_metabolic_rates.csv") if not l.startswith("#")]
reader = csv.DictReader(lines)
print("Columns in bas_metabolic_rates.csv:", reader.fieldnames)
by_cls = collections.defaultdict(list)
for r in reader:
    cls = (r.get("Class") or r.get("class") or r.get("Taxon") or "").strip()
    sp_name = (r.get("Species") or r.get("species") or "").strip()
    # Try finding mass, temp, MR columns flexibly
    by_cls[cls].append(r)

print("Classes found:", {k: len(v) for k, v in sorted(by_cls.items(), key=lambda kv: -len(kv[1]))})
# Print sample row of first non-empty class to confirm exact column names
for cls, rows in by_cls.items():
    if rows:
        print(f"Sample row ({cls}):", rows[0])
        break
