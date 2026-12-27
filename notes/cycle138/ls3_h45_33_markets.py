import csv, math, numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0

def motif_1d(g):
    g = np.asarray(g, dtype=np.float64); g = g[g > 0]
    if len(g) < 3: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt; n3 = c123+c321+c132+c231+c213+c312
    d = np.diff(g); npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    rng = np.random.default_rng(138)
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    pa = 0.0
    for _ in range(15):
        gp = rng.permutation(g)
        pa += float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
    r_gp = pa / 15.0
    return dict(n3=n3, dmarg=r_gp-R_EXP, dord=r_obs-r_gp, chi2=chi2, zm=zm, zp=zp, zt=zt, sinc=sinc)

def eval_series(label, idx, val, top_q=0.80, short_cut=5.0):
    g = np.diff(idx).astype(np.float64)
    r = motif_1d(g)
    # Marked M1 around top-20% amplitude
    thr = np.quantile(val, top_q)
    na = nb = 0; lrs = []
    for i in range(1, len(idx)-1):
        if val[i] >= thr:
            if g[i] < g[i-1]: na += 1
            elif g[i] > g[i-1]: nb += 1
            lrs.append(math.log10(g[i] / g[i-1]))
    z_dt = (na - nb) / math.sqrt(na + nb) if (na + nb) else 0.0
    # Marked M2: val[i+1] < val[i] on short gaps <= short_cut
    dv = np.diff(val)
    m = g <= short_cut
    nd = int(np.sum(dv[m] < 0)); ni = int(np.sum(dv[m] > 0))
    z_e = (nd - ni) / math.sqrt(nd + ni) if (nd + ni) else 0.0
    print(f"  {label:30s} (N={len(idx):4d}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} zp={r['zp']:+5.2f} zt={r['zt']:+5.2f} sinc={r['sinc']:+.4f} | M1: z={z_dt:+5.2f} | M2(dt<={int(short_cut)}d): z={z_e:+5.2f}")

# 1. NASDAQCOM (1971-2026)
px = []
with open("/workspace/axiom-zero/notes/cycle138/fred_nasdaqcom.csv") as f:
    for row in csv.DictReader(f):
        if row['NASDAQCOM'] and row['NASDAQCOM'] != '.':
            px.append(float(row['NASDAQCOM']))
px = np.array(px)
ret = np.diff(np.log(px)) # trading-day log returns
abs_r = np.abs(ret)
t_d = np.arange(len(ret), dtype=np.float64)
print(f"NASDAQCOM loaded: N={len(ret)} trading days (1971-2026)")
for q in [0.95, 0.98, 0.99]:
    m = abs_r >= np.quantile(abs_r, q)
    eval_series(f"|r| top {int(round((1-q)*100))}%", t_d[m], abs_r[m])
for q in [0.05, 0.02, 0.01]:
    m = ret <= np.quantile(ret, q)
    eval_series(f"Crash r bottom {int(round(q*100))}%", t_d[m], -ret[m])
for q in [0.95, 0.98]:
    m = ret >= np.quantile(ret, q)
    eval_series(f"Rally r top {int(round((1-q)*100))}%", t_d[m], ret[m])

# 2. VIXCLS (1990-2026)
vix = []
with open("/workspace/axiom-zero/notes/cycle138/fred_vixcls.csv") as f:
    for row in csv.DictReader(f):
        if row['VIXCLS'] and row['VIXCLS'] != '.':
            vix.append(float(row['VIXCLS']))
vix = np.array(vix)
tv = np.arange(len(vix), dtype=np.float64)
dvix = np.diff(vix)
print(f"\nVIXCLS loaded: N={len(vix)} trading days (1990-2026)")
for thr in [25.0, 30.0, 35.0, 40.0]:
    m = vix >= thr
    eval_series(f"VIX >= {thr:.0f}", tv[m], vix[m])
for thr in [3.0, 5.0]:
    m = dvix >= thr
    eval_series(f"dVIX >= +{thr:.0f}", tv[1:][m], dvix[m])
# Continuous VIX daily change asymmetry (fast spike vs slow decay)
n_up = int(np.sum(dvix > 0)); n_dn = int(np.sum(dvix < 0))
z_vix_sign = (n_dn - n_up) / math.sqrt(n_dn + n_up)
n_big_up = int(np.sum(dvix >= 3.0)); n_big_dn = int(np.sum(dvix <= -3.0))
z_vix_big = (n_big_up - n_big_dn) / math.sqrt(n_big_up + n_big_dn)
print(f"  Continuous VIX daily asymmetry: days down vs up: {n_dn} vs {n_up} (z_down={z_vix_sign:+.2f}); big spikes |dVIX|>=3: +{n_big_up} vs -{n_big_dn} (z_up={z_vix_big:+.2f})")
