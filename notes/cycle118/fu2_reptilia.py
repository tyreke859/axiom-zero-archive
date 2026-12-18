#!/usr/bin/env python3
"""Cycle 118 FU-2: H43.3 Reptilia +0.117 within-genus BMR jump — genus/clade/unit/Ref dissection."""
import csv, collections
import numpy as np

rng = np.random.default_rng(11803)
K = "/workspace/axiom-zero/notes/session_kleiber"
lines = [l for l in open(f"{K}/bas_metabolic_rates.csv") if not l.startswith("#")]
rows = list(csv.DictReader(lines))

def to_watts(val, unit):
    u = unit.strip()
    if u == "W": return val
    if u == "mW": return val * 1e-3
    if u == "uW": return val * 1e-6
    if u == "J/h": return val / 3600.0
    if u == "kJ/d": return val * 1000.0 / 86400.0
    if u == "ml O2/h": return val * 20.1 / 3600.0
    if u == "ml O2/min": return val * 20.1 / 60.0
    if u == "mg O2/h": return val * 14.1 / 3600.0
    if u == "umol O2/h": return val * 0.45 / 3600.0
    return None

TESTUDINES = {"Chelydra", "Terrapene", "Trachemys"}
CROCODILIA = {"Alligator"}
RHYNCHOCEPHALIA = {"Sphenodon"}
# Snakes (Serpentes) among the exact 99 genera in this dataset
SERPENTES = {
    "Acanthophis", "Acrochordus", "Antaresia", "Aspidites", "Boa", "Candoia", "Chironius",
    "Coluber", "Corallus", "Crotalus", "Diadophis", "Dipsas", "Epicrates", "Eunectes",
    "Gonglyophis", "Helicops", "Hydrodynastes", "Lampropeltis", "Liasis", "Lichanura",
    "Liophis", "Masticophis", "Mastigodryas", "Morelia", "Natrix", "Nerodia", "Oxyrhopus",
    "Pantheropsis", "Pelamis", "Philodryas", "Pituophis", "Pitupophis", "Pseudonaja",
    "Python", "Salvadora", "Sibynomorphus", "Spalerosophis", "Storeria", "Thamnodynastes",
    "Thamnophis", "Tropidodryas", "Vipera", "Waglerophis", "Xenodon",
}

rep = []
for r in rows:
    if r["Class"].strip() != "Reptilia" or r["Usage [f]"].strip() != "1":
        continue
    try:
        m = float(r["Mb [b]"])
        w = to_watts(float(r["MR [d]"]), r["Unit (MR) [e]"])
        tb = float(r["Tb [c]"])
    except Exception:
        continue
    if w is None or m <= 0 or w <= 0:
        continue
    sp = r["Species"].strip()
    gen = sp.split()[0] if sp else ""
    if gen in TESTUDINES: clade = "Testudines"
    elif gen in CROCODILIA: clade = "Crocodilia"
    elif gen in RHYNCHOCEPHALIA: clade = "Rhynchocephalia"
    elif gen in SERPENTES: clade = "Serpentes"
    else: clade = "Lizards_Amphisbaenia"
    rep.append({
        "ref": r["Ref [a]"].strip(),
        "species": sp,
        "genus": gen,
        "clade": clade,
        "order": "Squamata" if clade in ("Serpentes", "Lizards_Amphisbaenia") else clade,
        "lm": np.log10(m),
        "lw": np.log10(w),
        "tb": tb,
    })

print(f"Total Reptilia valid rows: {len(rep)}")
print("Clade counts:", collections.Counter(x["clade"] for x in rep))

def pooled_ols(lm, lw, cov=None):
    X = np.column_stack([np.ones(len(lm)), lm]) if cov is None else np.column_stack([np.ones(len(lm)), lm, cov])
    b = np.linalg.lstsq(X, lw, rcond=None)[0]
    return float(b[0]), float(b[1])

def within_fe(lm, lw, grp, cov=None, minrange=0.3):
    grp = np.array(grp)
    keep = np.zeros(len(lm), bool)
    for g in set(grp):
        k = grp == g
        if k.sum() >= 2 and np.ptp(lm[k]) >= minrange:
            keep |= k
    if keep.sum() < 4:
        return np.nan, 0, 0
    u, ii = np.unique(grp[keep], return_inverse=True)
    n = np.bincount(ii)
    x = lm[keep] - (np.bincount(ii, lm[keep]) / n)[ii]
    y = lw[keep] - (np.bincount(ii, lw[keep]) / n)[ii]
    if cov is None:
        return float((x * y).sum() / (x * x).sum()), int(keep.sum()), len(u)
    z = cov[keep] - (np.bincount(ii, cov[keep]) / n)[ii]
    b = np.linalg.lstsq(np.column_stack([x, z]), y, rcond=None)[0]
    return float(b[0]), int(keep.sum()), len(u)

def boot_run(sub, grp_key="genus", use_tb=False, minrange=0.3, B=2000):
    lm = np.array([x["lm"] for x in sub])
    lw = np.array([x["lw"] for x in sub])
    tb = np.array([x["tb"] for x in sub]) if use_tb else None
    gr = np.array([x[grp_key] for x in sub])
    _, bp = pooled_ols(lm, lw, tb)
    bw, nk, ng = within_fe(lm, lw, gr, tb, minrange)
    uniq = sorted(set(gr))
    by_g = {g: np.where(gr == g)[0] for g in uniq}
    ds = []
    for _ in range(B):
        pick = rng.choice(uniq, len(uniq))
        idx = np.concatenate([by_g[g] for g in pick])
        lab = np.concatenate([[i] * len(by_g[g]) for i, g in enumerate(pick)])
        _, a = pooled_ols(lm[idx], lw[idx], tb[idx] if use_tb else None)
        b, _, _ = within_fe(lm[idx], lw[idx], lab, tb[idx] if use_tb else None, minrange)
        if not np.isnan(b):
            ds.append(b - a)
    if len(ds) < 10:
        return bp, bw, bw - bp, np.nan, np.nan, nk, ng
    ds = np.array(ds)
    return bp, bw, bw - bp, float(np.percentile(ds, 2.5)), float(np.percentile(ds, 97.5)), nk, ng

print("\n=== REPTILIA SUMMARY ===")
for name, sub, key, utb in [
    ("All Reptilia (no Tb), within-genus", rep, "genus", False),
    ("All Reptilia (+Tb), within-genus", rep, "genus", True),
    ("All Reptilia (no Tb), within-clade", rep, "clade", False),
    ("All Reptilia (no Tb), within-Ref", rep, "ref", False),
    ("Squamata only (no Tb), within-genus", [x for x in rep if x["order"] == "Squamata"], "genus", False),
    ("Squamata only (+Tb), within-genus", [x for x in rep if x["order"] == "Squamata"], "genus", True),
    ("Lizards only (no Tb), within-genus", [x for x in rep if x["clade"] == "Lizards_Amphisbaenia"], "genus", False),
    ("Snakes only (no Tb), within-genus", [x for x in rep if x["clade"] == "Serpentes"], "genus", False),
]:
    bp, bw, d, lo, hi, nk, ng = boot_run(sub, key, utb)
    print(f"  {name:40s} (n={len(sub):3d}, nk={nk:3d}, ng={ng:2d}): pooled={bp:.4f}, within={bw:.4f}, d={d:+.4f} [{lo:+.4f}, {hi:+.4f}]")

print("\n=== BY CLADE (POOLED) ===")
for c in ("Lizards_Amphisbaenia", "Serpentes", "Testudines", "Crocodilia", "Rhynchocephalia"):
    sub = [x for x in rep if x["clade"] == c]
    lm = np.array([x["lm"] for x in sub]); lw = np.array([x["lw"] for x in sub])
    if len(sub) >= 3:
        a, b = pooled_ols(lm, lw)
        print(f"  {c:22s} n={len(sub):3d}: mean_logM={lm.mean():+.2f}, mean_logW={lw.mean():+.2f}, intercept={a:+.3f}, slope={b:.4f}")
    else:
        print(f"  {c:22s} n={len(sub):3d}: logM={lm}, logW={lw}")

lm = np.array([x["lm"] for x in rep]); lw = np.array([x["lw"] for x in rep]); gr = np.array([x["genus"] for x in rep])
qual = sorted(g for g in set(gr) if (gr == g).sum() >= 2 and np.ptp(lm[gr == g]) >= 0.3)
print(f"\n=== QUALIFYING GENERA (n={len(qual)}) & LEAVE-ONE-OUT ===")
for g in qual:
    k = gr == g
    cl = rep[np.where(k)[0][0]]["clade"]
    _, b_g = pooled_ols(lm[k], lw[k])
    ssx = float(np.sum((lm[k] - lm[k].mean())**2))
    m = ~k
    _, bp_lo = pooled_ols(lm[m], lw[m])
    bw_lo, _, _ = within_fe(lm[m], lw[m], gr[m])
    print(f"  {g:18s} ({cl[:6]:6s}) n={k.sum():2d}, rng={np.ptp(lm[k]):.2f}, SSx={ssx:.3f}, b_g={b_g:+.3f} | LOO d={bw_lo-bp_lo:+.4f} (bw={bw_lo:.4f})")
