import glob, math
from collections import defaultdict
from datetime import datetime, timedelta
import numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0

def motif_stats(g):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 30: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3)))
    c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2)))
    c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3)))
    c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return {"n3": n3, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "a3": a3, "sinc": sinc, "med_g": float(np.median(g))}

def gap_decomp(g, rng, n_perm=20):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp = np.mean([float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))) for gp in (rng.permutation(g) for _ in range(n_perm))])
    rho1 = float(np.corrcoef(g[:-1], g[1:])[0, 1])
    return {"dmarg": rp - R_EXP, "dord": r_obs - rp, "rho1": rho1}

CLASS_SCALE = {'A': 1e-8, 'B': 1e-7, 'C': 1e-6, 'M': 1e-5, 'X': 1e-4}
t0 = datetime(1996, 1, 1)
flares = []
bad = 0
for fn in sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt")):
    with open(fn, errors="replace") as f:
        for line in f:
            if len(line) < 64: continue
            yymmdd = line[5:11].strip()
            hhmm = line[23:27].strip()
            if len(yymmdd) != 6 or len(hhmm) != 4 or not yymmdd.isdigit() or not hhmm.isdigit():
                hhmm = line[13:17].strip()
                if len(yymmdd) != 6 or len(hhmm) != 4 or not yymmdd.isdigit() or not hhmm.isdigit():
                    bad += 1; continue
            yy = int(yymmdd[:2]); mm = int(yymmdd[2:4]); dd = int(yymmdd[4:6])
            yr = 1900 + yy if yy >= 75 else 2000 + yy
            hh = int(hhmm[:2]); mi = int(hhmm[2:4])
            try:
                if hh == 24:
                    dt = datetime(yr, mm, dd) + timedelta(days=1, minutes=mi)
                else:
                    dt = datetime(yr, mm, dd, hh, mi)
            except Exception:
                bad += 1; continue
            cls = line[59:60].strip()
            if cls not in CLASS_SCALE: continue
            val_s = line[60:64].strip()
            try:
                val = int(val_s) / 10.0
            except Exception:
                continue
            flux = CLASS_SCALE[cls] * val
            ar = line[79:86].strip() if len(line) > 79 else ""
            if not ar.isdigit(): ar = ""
            td = (dt - t0).total_seconds() / 86400.0
            flares.append((td, flux, ar))

flares.sort(key=lambda x: x[0])
print(f"GOES XRS Flares loaded (1996-2016): N={len(flares)} (skipped {bad})")

rng = np.random.default_rng(13605)

print("\n=== LS-3a: GOES XRS Flares in 2D (Delta_r_marg, Delta_r_ord) & Raw Time-Reversal ===")
thresholds = [("ALL (>=A)", 0.0), (">=C1.0", 1e-6), (">=C5.0", 5e-6), (">=M1.0", 1e-5), (">=M5.0", 5e-5), (">=X1.0", 1e-4)]
for lab, fmin in thresholds:
    ts = np.array([e[0] for e in flares if e[1] >= fmin], dtype=np.float64)
    ts_j = np.sort(ts + rng.uniform(-0.5/1440.0, 0.5/1440.0, size=len(ts)))
    g = np.diff(ts_j)
    gd = gap_decomp(g, rng)
    ms = motif_stats(g)
    print(f"  {lab:10s} (N={len(ts):5d}) | d_marg={gd['dmarg']:+.4f} d_ord={gd['dord']:+.4f} rho1={gd['rho1']:+.4f} | chi2={ms['chi2']:7.2f} zm={ms['zm']:+.2f} zp={ms['zp']:+.2f} zt={ms['zt']:+.2f} A3={ms['a3']:.4f} s_inc={ms['sinc']:+.4f}")

print("\n=== LS-3b: L-RES Blind Thinning Across GOES Flux Thresholds ===")
p_grid = [1.0, 0.5, 0.25, 0.1, 0.05, 0.02, 0.01]
for lab, fmin in [(">=C1.0", 1e-6), (">=C5.0", 5e-6), (">=M1.0", 1e-5)]:
    ts = np.array([e[0] for e in flares if e[1] >= fmin], dtype=np.float64)
    N = len(ts)
    print(f"--- {lab} (N={N}) ---")
    for p in p_grid:
        if p * N < 100: continue
        reps = 1 if p == 1.0 else 40
        chis, a3s, sincs, meds = [], [], [], []
        for _ in range(reps):
            sub = ts if p == 1.0 else ts[rng.random(N) < p]
            if len(sub) < 40: continue
            sub_j = np.sort(sub + rng.uniform(-0.5/1440.0, 0.5/1440.0, size=len(sub)))
            ms = motif_stats(np.diff(sub_j))
            if ms: chis.append(ms["chi2"]); a3s.append(ms["a3"]); sincs.append(ms["sinc"]); meds.append(ms["med_g"])
        print(f"  p={p:5.2f} | pN={p*N:7.1f} | med_g={np.mean(meds):6.3f}d | mean_chi2={np.mean(chis):6.2f} | A3={np.mean(a3s):.4f} | s_inc={np.mean(sincs):+.4f}")

print("\n=== LS-3c: L-SUPER Test — Within-Active-Region (Same NOAA AR) vs Full-Disk Flares ===")
for lab, fmin in [("ALL (>=A)", 0.0), (">=C1.0", 1e-6), (">=M1.0", 1e-5)]:
    by_ar = defaultdict(list)
    for td, flux, ar in flares:
        if flux >= fmin and ar != "":
            by_ar[ar].append(td)
    c123=c321=c132=c231=c213=c312=0
    npos=nneg=0
    n_ars = 0
    for ar, tlist in by_ar.items():
        if len(tlist) < 4: continue
        n_ars += 1
        tj = np.sort(np.array(tlist, dtype=np.float64) + rng.uniform(-0.5/1440.0, 0.5/1440.0, size=len(tlist)))
        g = np.diff(tj)
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
        d = np.diff(g)
        npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123+c321+c132+c231+c213+c312
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    print(f"  Within-AR {lab:10s} (ARs={n_ars:4d}, n3={n3:5d}) | chi2={chi2:7.2f} zm={zm:+.2f} zp={zp:+.2f} zt={zt:+.2f} | s_inc={sinc:+.4f}")
