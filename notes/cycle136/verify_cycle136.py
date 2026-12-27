import glob, math
from collections import defaultdict
from datetime import datetime, timedelta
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
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return {"chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "sinc": sinc, "n3": c123+c321+c132+c231+c213+c312}

rng = np.random.default_rng(13699)

# =====================================================================
# V1: Symplectic Standard Map with EXACT R-invariant box
#   Map: p' = p + K sin(th), th' = th + p'
#   Exact involution R(th, p) = (-th, p + K sin(th)) satisfies R o M o R = M^{-1}
#   Wait: let's verify R(th, p) = (-th, p + K sin(th)) -> p_mid = p + 0.5*K*sin(th)
#   Under R: th -> -th, p_mid -> (p + K sin(th)) + 0.5 K sin(-th) = p + 0.5 K sin(th) = p_mid!
#   So the box |th_c| < 0.35 AND |p_mid_c| < 0.35 is EXACTLY R-invariant!
# =====================================================================
print("=== V1: Standard Map Exact R-Invariant Box vs Unsymmetric Box ===")
TWO_PI = 2.0 * math.pi
for K in [1.2, 1.5, 2.0, 5.0]:
    p, th = 0.5, 0.2
    h_unsym, h_sym = [], []
    for t in range(1000000):
        p = (p + K * math.sin(th)) % TWO_PI
        th = (th + p) % TWO_PI
        th_c = th if th <= math.pi else th - TWO_PI
        p_c = p if p <= math.pi else p - TWO_PI
        p_mid = (p + 0.5 * K * math.sin(th)) % TWO_PI
        pm_c = p_mid if p_mid <= math.pi else p_mid - TWO_PI
        if abs(th_c) < 0.35 and abs(p_c) < 0.35: h_unsym.append(t)
        if abs(th_c) < 0.35 and abs(pm_c) < 0.35: h_sym.append(t)
    gu = np.diff(h_unsym).astype(np.float64) + rng.uniform(-1e-5, 1e-5, size=len(h_unsym)-1)
    gs = np.diff(h_sym).astype(np.float64) + rng.uniform(-1e-5, 1e-5, size=len(h_sym)-1)
    mu = motif_stats(gu); ms = motif_stats(gs)
    print(f"  K={K:3.1f} | Unsym box (N={len(h_unsym):5d}): chi2={mu['chi2']:6.2f} s_inc={mu['sinc']:+.4f} | Exact R-sym box (N={len(h_sym):5d}): chi2={ms['chi2']:6.2f} s_inc={ms['sinc']:+.4f}")

# =====================================================================
# V2: What drives the conserved 20-AA d_ord spectrum across 3 prokaryotes?
#     Test: side-chain volume (Zamyatnin 1972), TOP-IDP disorder propensity (Campen 2008),
#           and check CxxC (gap=3) alternation for Cysteine!
# =====================================================================
print("\n=== V2: 20-AA d_ord Correlates (Volume, TOP-IDP Disorder) & Cys CxxC Check ===")
# Re-use exact E.coli, B.subtilis, M.jannaschii d_ord from LS-1 output
AA_VOL = {'G':60.1,'A':88.6,'S':89.0,'C':108.5,'D':111.1,'P':112.7,'N':114.1,'T':116.1,'E':138.4,'V':140.0,'Q':143.8,'H':153.2,'M':162.9,'I':166.7,'L':166.7,'K':168.6,'R':173.4,'F':189.9,'Y':193.6,'W':227.8}
# Campen et al. (2008) TOP-IDP disorder-promoting scale (higher = more disorder-promoting)
TOP_IDP = {'W':-0.884,'F':-0.697,'Y':-0.510,'I':-0.486,'M':-0.397,'L':-0.326,'V':-0.121,'N':0.007,'C':0.020,'T':0.059,'A':0.060,'G':0.166,'R':0.180,'D':0.192,'H':0.303,'Q':0.318,'K':0.586,'S':0.341,'E':0.736,'P':0.987}
# Values from LS-1 (exact)
DORD_EC = {'G':0.00687,'H':0.00404,'Q':0.00395,'A':0.00373,'P':0.00287,'S':0.00227,'T':0.00224,'K':0.00177,'F':0.00103,'Y':0.00088,'W':0.00075,'R':0.00073,'E':0.00069,'M':0.00026,'D':-0.00025,'N':-0.00101,'L':-0.00150,'I':-0.00253,'V':-0.00307,'C':-0.00917}
DORD_BS = {'G':0.00873,'A':0.00516,'Q':0.00505,'W':0.00494,'H':0.00430,'R':0.00212,'S':0.00208,'F':0.00170,'N':0.00140,'T':0.00124,'K':0.00121,'M':0.00094,'Y':0.00056,'E':0.00028,'D':0.00016,'P':0.00006,'I':-0.00150,'V':-0.00185,'L':-0.00208,'C':-0.00589}
DORD_MJ = {'Q':0.01349,'G':0.01053,'A':0.00800,'W':0.00523,'F':0.00310,'M':0.00219,'T':0.00196,'R':0.00134,'S':0.00079,'P':0.00057,'N':0.00052,'D':0.00019,'E':-0.00039,'L':-0.00041,'H':-0.00057,'V':-0.00166,'K':-0.00217,'Y':-0.00317,'C':-0.00660,'I':-0.00675}
AAS = sorted(AA_VOL.keys())
mean_dord = {a: (DORD_EC[a] + DORD_BS[a] + DORD_MJ[a]) / 3.0 for a in AAS}
for lab, dmap in [("Mean-3sp (all 20)", mean_dord), ("Mean-3sp (excl C)", {a: mean_dord[a] for a in AAS if a != 'C'})]:
    ks = sorted(dmap.keys())
    v = np.array([dmap[a] for a in ks])
    for pname, pmap in [("Volume", AA_VOL), ("TOP-IDP", TOP_IDP)]:
        pv = np.array([pmap[a] for a in ks])
        r = float(np.corrcoef(v, pv)[0, 1])
        df = len(ks) - 2
        t = r * math.sqrt(df / max(1e-12, 1 - r*r))
        print(f"  {lab:18s} vs {pname:8s}: r={r:+.3f} (t={t:+.2f}, df={df})")

# =====================================================================
# V3: Collatz Detrended Excess Stopping Time & Out-of-Sample Split
# =====================================================================
print("\n=== V3: Collatz Detrended Excess Stopping Time & Split [10^4,5e5] vs [5e5,10^6] ===")
N = 1000000
T = np.zeros(N + 1, dtype=np.int32)
T[1] = 0
for i in range(2, N + 1):
    if T[i] != 0: continue
    path = []; x = i
    while x > N or (x != 1 and T[x] == 0):
        path.append(x)
        x = (x >> 1) if (x & 1) == 0 else (3 * x + 1)
    base = int(T[x])
    for step, val in enumerate(reversed(path), 1):
        if val <= N: T[val] = base + step

n_sub = np.arange(10000, N + 1, dtype=np.int64)
T_sub = T[10000:].astype(np.float64)
ln_n = np.log(n_sub.astype(np.float64))
# OLS slope of T(n) vs ln(n)
slope, intercept = np.polyfit(ln_n, T_sub, 1)
T_det = T_sub - (slope * ln_n + intercept)
print(f"  OLS T(n) = {slope:.3f} * ln(n) + {intercept:.2f}")

for label, arr_n, arr_T in [
    ("Full n detrended [1e4,1e6]", n_sub, T_det),
    ("Full n detrended [1e4,5e5]", n_sub[n_sub <= 500000], T_det[n_sub <= 500000]),
    ("Full n detrended [5e5,1e6]", n_sub[n_sub > 500000], T_det[n_sub > 500000]),
    ("Odd  m detrended [1e4,1e6]", n_sub[n_sub%2==1]//2, T_det[n_sub%2==1]),
    ("Odd  m detrended [1e4,5e5]", n_sub[(n_sub%2==1)&(n_sub<=500000)]//2, T_det[(n_sub%2==1)&(n_sub<=500000)]),
    ("Odd  m detrended [5e5,1e6]", n_sub[(n_sub%2==1)&(n_sub>500000)]//2, T_det[(n_sub%2==1)&(n_sub>500000)]),
]:
    K = float(np.percentile(arr_T, 98.0)) # top 2%
    idx = arr_n[arr_T >= K]
    g = np.diff(idx)
    ms = motif_stats(g)
    print(f"  {label:28s} (N={len(idx):5d}) | chi2={ms['chi2']:6.2f} zm={ms['zm']:+.2f} zp={ms['zp']:+.2f} zt={ms['zt']:+.2f} s_inc={ms['sinc']:+.4f}")

# Inspect which gap sizes drive Odd m detrended [1e4,1e6] top 2% s_inc > 0!
K2 = float(np.percentile(T_det[n_sub%2==1], 98.0))
idx_o = (n_sub[n_sub%2==1]//2)[T_det[n_sub%2==1] >= K2]
g_o = np.diff(idx_o)
print("  Odd top-2% detrended gap-pair asymmetry by max(g_i, g_{i+1}):")
for lo, hi, lab in [(1, 4, "short (<=4)"), (5, 30, "mid (5-30)"), (31, 100000, "long (>30)")]:
    a, b = g_o[:-1], g_o[1:]
    m = (np.maximum(a, b) >= lo) & (np.maximum(a, b) <= hi)
    npos = int(np.sum(b[m] > a[m])); nneg = int(np.sum(b[m] < a[m]))
    z = (npos - nneg) / math.sqrt(npos + nneg) if (npos + nneg) > 0 else 0.0
    print(f"    {lab:14s}: b>a={npos:5d}, b<a={nneg:5d}, s_inc={(npos-nneg)/(npos+nneg):+.4f}, z={z:+.2f}")

# =====================================================================
# V4: GOES Within-AR Arrow — Cycle 23 vs Cycle 24, Gap-Scale Split, & AR-Lifecycle Envelope Check
# =====================================================================
print("\n=== V4: GOES Within-AR Arrow — Cycle Split, Gap-Scale Split, & AR-Lifecycle Envelope ===")
CLASS_SCALE = {'A': 1e-8, 'B': 1e-7, 'C': 1e-6, 'M': 1e-5, 'X': 1e-4}
t0 = datetime(1996, 1, 1)
flares = []
for fn in sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt")):
    with open(fn, errors="replace") as f:
        for line in f:
            if len(line) < 64: continue
            yymmdd = line[5:11].strip(); hhmm = line[23:27].strip()
            if len(yymmdd)!=6 or len(hhmm)!=4 or not yymmdd.isdigit() or not hhmm.isdigit():
                hhmm = line[13:17].strip()
                if len(yymmdd)!=6 or len(hhmm)!=4 or not yymmdd.isdigit() or not hhmm.isdigit(): continue
            yy=int(yymmdd[:2]); mm=int(yymmdd[2:4]); dd=int(yymmdd[4:6])
            yr = 1900+yy if yy>=75 else 2000+yy
            hh=int(hhmm[:2]); mi=int(hhmm[2:4])
            try:
                dt = datetime(yr,mm,dd)+timedelta(days=1,minutes=mi) if hh==24 else datetime(yr,mm,dd,hh,mi)
            except Exception: continue
            cls = line[59:60].strip()
            if cls not in CLASS_SCALE: continue
            try: val = int(line[60:64].strip()) / 10.0
            except Exception: continue
            ar = line[79:86].strip() if len(line)>79 else ""
            if not ar.isdigit(): continue
            flares.append(((dt-t0).total_seconds()/86400.0, CLASS_SCALE[cls]*val, ar, yr))

def within_ar_stats(subset_flares, max_g_lo=0.0, max_g_hi=1e9):
    by_ar = defaultdict(list)
    for td, fl, ar, yr in subset_flares: by_ar[ar].append(td)
    c123=c321=c132=c231=c213=c312=npos=nneg=0
    early_gaps, late_gaps = [], []
    for ar, tlist in by_ar.items():
        if len(tlist) < 4: continue
        tj = np.sort(np.array(tlist, dtype=np.float64) + rng.uniform(-0.5/1440.0, 0.5/1440.0, size=len(tlist)))
        g = np.diff(tj)
        mid = len(g) // 2
        if mid >= 1:
            early_gaps.extend(g[:mid].tolist()); late_gaps.extend(g[mid:].tolist())
        for i in range(len(g)-2):
            mx = max(g[i], g[i+1], g[i+2])
            if not (max_g_lo <= mx < max_g_hi): continue
            a, b, c = g[i], g[i+1], g[i+2]
            if a<b<c: c123+=1
            elif a>b>c: c321+=1
            elif a<c<b: c132+=1
            elif c<a<b: c231+=1
            elif b<a<c: c213+=1
            elif b<c<a: c312+=1
        for a, b in zip(g[:-1], g[1:]):
            mx = max(a, b)
            if not (max_g_lo <= mx < max_g_hi): continue
            if b > a: npos += 1
            elif b < a: nneg += 1
    def pz(a, b): return (a-b)/math.sqrt(a+b) if (a+b)>0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm+zp*zp+zt*zt
    sinc = (npos-nneg)/(npos+nneg) if (npos+nneg)>0 else 0.0
    return chi2, zm, sinc, c123+c321+c132+c231+c213+c312, float(np.median(early_gaps)), float(np.median(late_gaps))

for lab, sub in [
    ("All 1996-2016 (>=A)", flares),
    ("Cycle 23 1996-2007 (>=A)", [x for x in flares if x[3] <= 2007]),
    ("Cycle 24 2008-2016 (>=A)", [x for x in flares if x[3] >= 2008]),
    ("Cycle 23 1996-2007 (>=C1)", [x for x in flares if x[3] <= 2007 and x[1] >= 1e-6]),
    ("Cycle 24 2008-2016 (>=C1)", [x for x in flares if x[3] >= 2008 and x[1] >= 1e-6]),
]:
    chi2, zm, sinc, n3, me, ml = within_ar_stats(sub)
    print(f"  {lab:27s} (n3={n3:5d}) | chi2={chi2:6.2f} zm={zm:+.2f} s_inc={sinc:+.4f} | med_g early={me*24:.2f}h vs late={ml*24:.2f}h")

print("  Gap-scale decomposition (All 1996-2016 >=A, within-AR):")
for lo, hi, lab in [(0, 6/24, "<6h"), (6/24, 1.0, "6-24h"), (1.0, 1e9, ">=24h")]:
    chi2, zm, sinc, n3, _, _ = within_ar_stats(flares, lo, hi)
    print(f"    {lab:8s} (n3={n3:5d}) | chi2={chi2:6.2f} zm={zm:+.2f} s_inc={sinc:+.4f}")
