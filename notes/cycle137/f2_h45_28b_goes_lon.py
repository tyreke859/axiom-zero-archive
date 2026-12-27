import glob, math, re
from collections import defaultdict
from datetime import datetime
import numpy as np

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
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return {"n3": n3, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "sinc": sinc, "med_g": float(np.median(g))}

files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt"))
ar_flares = defaultdict(list)
loc_re = re.compile(r'([NS])(\d{2})([EW])(\d{2})')

n_total = 0; n_with_ar = 0; n_with_loc = 0
for fn in files:
    with open(fn) as f:
        for line in f:
            if len(line) < 70 or not line.startswith("31777"): continue
            yy = int(line[5:7]); mm = int(line[7:9]); dd = int(line[9:11])
            yr = 1900 + yy if yy >= 90 else 2000 + yy
            tstr = line[13:17].strip()
            if len(tstr) != 4 or not tstr.isdigit(): continue
            hh, mn = int(tstr[:2]), int(tstr[2:])
            if hh == 24: hh = 23; mn = 59
            try:
                dt = datetime(yr, mm, dd, hh, mn)
            except ValueError:
                continue
            t_hr = (dt - datetime(1996, 1, 1)).total_seconds() / 3600.0
            n_total += 1
            cls_str = line[59:64].strip()
            cls_let = cls_str[0] if cls_str else ""
            ar_str = line[80:86].strip()
            if not ar_str.isdigit(): continue
            ar = int(ar_str)
            n_with_ar += 1
            loc_str = line[28:35].strip()
            m = loc_re.search(loc_str)
            lon = None
            if m:
                n_with_loc += 1
                lon = -int(m.group(4)) if m.group(3) == 'E' else int(m.group(4))
            ar_flares[ar].append((t_hr, lon, cls_let))

print(f"Loaded {n_total} flares, {n_with_ar} with AR ({len(ar_flares)} ARs), {n_with_loc} with heliographic lon")

def eval_subset(label, lon_lo, lon_hi, min_cls='A', min_span_hr=0.0):
    cls_rank = {'A':0,'B':1,'C':2,'M':3,'X':4}
    req = cls_rank[min_cls]
    c123=c321=c132=c231=c213=c312=0
    npos=nneg=0
    n_ars = 0
    g_early, g_late = [], []
    for ar, evs in ar_flares.items():
        evs = sorted([e for e in evs if e[1] is not None and lon_lo <= e[1] <= lon_hi and cls_rank.get(e[2], -1) >= req])
        if len(evs) < 4: continue
        ts = np.array([e[0] for e in evs])
        if ts[-1] - ts[0] < min_span_hr: continue
        g = np.diff(ts)
        g = g[g > 0]
        if len(g) < 3: continue
        n_ars += 1
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
        d = np.diff(g)
        npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
        mid = len(g) // 2
        g_early.extend(g[:mid].tolist()); g_late.extend(g[mid:].tolist())
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    me = np.median(g_early) if g_early else 0.0
    ml = np.median(g_late) if g_late else 0.0
    print(f"{label:38s} | ARs={n_ars:4d} n3={n3:5d} | chi2={chi2:6.2f} zm={zm:+5.2f} sinc={sinc:+.4f} | med_g {me:.2f}h -> {ml:.2f}h")

print("\n=== F2: GOES WITHIN-AR LIMB-FORESHORTENING & HEMISPHERE CONTROLS ===")
eval_subset("All lon [-90,+90] >=A", -90, 90, 'A')
eval_subset("Central |lon|<=45 >=A", -45, 45, 'A')
eval_subset("Central |lon|<=35 >=A", -35, 35, 'A')
eval_subset("Central |lon|<=45 >=C1.0", -45, 45, 'C')
eval_subset("East only [-60, 0] >=A", -60, 0, 'A')
eval_subset("West only [  0,+60] >=A", 0, 60, 'A')
eval_subset("East only [-45, 0] >=A", -45, 0, 'A')
eval_subset("West only [  0,+45] >=A", 0, 45, 'A')
eval_subset("East only [-60, 0] >=C1.0", -60, 0, 'C')
eval_subset("West only [  0,+60] >=C1.0", 0, 60, 'C')
# Also test >=24h pairs inside |lon|<=45 vs <6h pairs inside |lon|<=45
for lbl, lo, hi, span_cut, mode in [
    ("Central |lon|<=45 gaps >=24h sum", -45, 45, 24.0, "ge"),
    ("Central |lon|<=45 gaps <6h sum",   -45, 45, 6.0,  "lt"),
    ("East [-60,0] gaps >=24h sum",      -60, 0,  24.0, "ge"),
    ("West [0,+60] gaps >=24h sum",       0,  60, 24.0, "ge"),
]:
    c123=c321=c132=c231=c213=c312=0; npos=nneg=0
    for ar, evs in ar_flares.items():
        evs = sorted([e for e in evs if e[1] is not None and lo <= e[1] <= hi])
        if len(evs) < 4: continue
        g = np.diff([e[0] for e in evs]); g = g[g > 0]
        if len(g) < 3: continue
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        tot = s1 + s2 + s3
        mask = (tot >= span_cut) if mode == "ge" else (tot < span_cut)
        s1, s2, s3 = s1[mask], s2[mask], s3[mask]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
        d = g[1:] - g[:-1]
        d_tot = g[1:] + g[:-1]
        dm = (d_tot >= span_cut) if mode == "ge" else (d_tot < span_cut)
        npos += int(np.sum(d[dm] > 0)); nneg += int(np.sum(d[dm] < 0))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    print(f"{lbl:38s} | n3={n3:5d} | chi2={chi2:6.2f} zm={zm:+5.2f} sinc={sinc:+.4f}")
