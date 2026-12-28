import glob, math, datetime, numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0

def motif_1d(g, seed=139):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 5: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    rng = np.random.default_rng(seed)
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    pa = 0.0
    for _ in range(15):
        gp = rng.permutation(g)
        pa += float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
    r_gp = pa / 15.0
    tie_frac = float(np.mean(g == np.min(g)))
    return dict(n=len(g), n3=n3, dmarg=r_gp-R_EXP, dord=r_obs-r_gp, chi2=chi2, zm=zm, zp=zp, zt=zt, sinc=sinc, tie_frac=tie_frac)

def marked_m1_m2(ts, vs, adj_dt=1.0, q=0.80):
    g = np.diff(ts); dv = np.diff(vs)
    adj = (g == adj_dt)
    n_dec = int(np.sum(dv[adj] < 0)); n_inc = int(np.sum(dv[adj] > 0))
    m2 = (n_dec - n_inc) / math.sqrt(n_dec + n_inc) if (n_dec + n_inc) > 0 else 0.0
    qthr = np.quantile(vs, q)
    na = nb = 0
    for i in range(1, len(ts) - 1):
        if vs[i] >= qthr:
            if g[i] < g[i-1]: na += 1
            elif g[i] > g[i-1]: nb += 1
    m1 = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    return m1, m2, na+nb, n_dec+n_inc

def decluster_peaks(t, v, min_gap):
    out_t, out_v, clusters = [], [], []
    ct, cv = [t[0]], [v[0]]
    for ti, vi in zip(t[1:], v[1:]):
        if ti - ct[-1] <= min_gap:
            ct.append(ti); cv.append(vi)
        else:
            idx = int(np.argmax(cv))
            out_t.append(ct[idx]); out_v.append(cv[idx])
            clusters.append((ct[0], ct[-1], ct[idx], cv[idx]))
            ct, cv = [ti], [vi]
    idx = int(np.argmax(cv))
    out_t.append(ct[idx]); out_v.append(cv[idx])
    clusters.append((ct[0], ct[-1], ct[idx], cv[idx]))
    return np.array(out_t), np.array(out_v), clusters

# Load OMNI2 hourly 1963-2025
files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle139/omni/omni2_*.dat"))
t_hr, dst, ap, bz, vsw, p_dyn, yrs = [], [], [], [], [], [], []
t0 = datetime.datetime(1963, 1, 1, 0, 0)
for fn in files:
    with open(fn) as f:
        for line in f:
            p = line.split()
            if len(p) < 50: continue
            yr, doy, hr = int(p[0]), int(p[1]), int(p[2])
            dval = int(p[40])
            aval = int(p[49])
            if dval == 99999: continue
            dt = datetime.datetime(yr, 1, 1) + datetime.timedelta(days=doy-1, hours=hr)
            t_hr.append((dt - t0).total_seconds() / 3600.0)
            yrs.append(yr)
            dst.append(dval)
            ap.append(aval if aval < 999 else np.nan)
            bval = float(p[16]); bz.append(bval if abs(bval) < 900 else np.nan)
            vval = float(p[24]); vsw.append(vval if vval < 9000 else np.nan)
            pval = float(p[28]); p_dyn.append(pval if pval < 90 else np.nan)

t_hr = np.array(t_hr); yrs = np.array(yrs); dst = np.array(dst, dtype=np.float64)
ap = np.array(ap); bz = np.array(bz); vsw = np.array(vsw); p_dyn = np.array(p_dyn)
ndst = -dst # positive storm magnitude
print(f"OMNI2 loaded: N={len(dst)} hours ({int(yrs[0])}-{int(yrs[-1])}), valid ap={np.sum(~np.isnan(ap))}, Bz={np.sum(~np.isnan(bz))}, Vsw={np.sum(~np.isnan(vsw))}")

# 0. Continuous sawtooth on -Dst (storm intensity)
d_ndst = np.diff(ndst)
n_up = int(np.sum(d_ndst > 0)); n_dn = int(np.sum(d_ndst < 0))
z_dn = (n_dn - n_up) / math.sqrt(n_dn + n_up)
print(f"\n--- Continuous -Dst sawtooth (hourly d(-Dst)/dt) ---")
print(f"  ALL hours: up={n_up}, down={n_dn} -> z_down={z_dn:+.2f}")
for thr in [5, 10, 20, 40]:
    bu = int(np.sum(d_ndst >= thr)); bd = int(np.sum(d_ndst <= -thr))
    zu = (bu - bd) / math.sqrt(bu + bd) if (bu + bd) > 0 else 0.0
    print(f"  |dDst|>={thr:2d} nT/h: rise(main)={bu:5d}, drop(rec)={bd:5d} -> z_rise={zu:+.2f}")

# 1. P1: Raw hourly exceedances -Dst >= thr
print("\n--- P1: Raw hourly Dst <= -thr exceedances ---")
for thr in [30, 50, 75, 100, 150]:
    m = ndst >= thr
    ts, vs = t_hr[m], ndst[m]
    r = motif_1d(np.diff(ts))
    m1, m2, n1, n2 = marked_m1_m2(ts, vs, adj_dt=1.0)
    print(f"  Dst<=-{thr:3d} (N={len(ts):5d}, tie1h={r['tie_frac']:.3f}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:7.2f} zm={r['zm']:+6.2f} zp={r['zp']:+5.2f} zt={r['zt']:+5.2f} | M1={m1:+5.2f} (n={n1}) M2_1h={m2:+6.2f} (n={n2})")

# 1b. Sub-peaks (local maxima of -Dst above threshold) & rapid onset spikes d(-Dst)/dt >= thr
print("\n--- P1b: Local sub-peaks of -Dst >= thr (strict local max in 3h window) & rapid drops dDst <= -thr ---")
is_lmax = np.zeros(len(ndst), dtype=bool)
is_lmax[1:-1] = (ndst[1:-1] >= ndst[:-2]) & (ndst[1:-1] > ndst[2:])
for thr in [30, 50, 75, 100]:
    m = is_lmax & (ndst >= thr)
    ts, vs = t_hr[m], ndst[m]
    r = motif_1d(np.diff(ts))
    m1, m2, n1, n2 = marked_m1_m2(ts, vs, adj_dt=2.0)
    # For non-adjacent sub-peaks, also check M2 across ALL consecutive pairs
    dv = np.diff(vs)
    m2_all = (np.sum(dv < 0) - np.sum(dv > 0)) / math.sqrt(np.sum(dv != 0))
    print(f"  SubPeak Dst<=-{thr:3d} (N={len(ts):4d}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} | M1={m1:+5.2f} M2_all={m2_all:+5.2f}")

t_d = t_hr[1:]
for thr in [15, 25, 40]:
    m = d_ndst >= thr
    ts, vs = t_d[m], d_ndst[m]
    r = motif_1d(np.diff(ts))
    m1, m2, n1, n2 = marked_m1_m2(ts, vs, adj_dt=1.0)
    print(f"  Onset dDst<=-{thr:2d} (N={len(ts):4d}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} | M1={m1:+5.2f} M2_1h={m2:+5.2f}")

# 2. P2: Declustered distinct storm peaks (sep >= 24h, 72h)
print("\n--- P2: Declustered distinct storm peaks ---")
for thr in [50, 75, 100]:
    m = ndst >= thr
    ts, vs = t_hr[m], ndst[m]
    for sep in [24.0, 72.0]:
        pt, pv, _ = decluster_peaks(ts, vs, sep)
        r = motif_1d(np.diff(pt))
        m1, _, n1, _ = marked_m1_m2(pt, pv, adj_dt=1.0)
        print(f"  Dst<=-{thr:3d} declust>={int(sep):2d}h (N={len(pt):4d}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} | M1={m1:+5.2f} (n={n1})")

# 3. P3: Era split (1963-1993 vs 1994-2025) on Dst <= -50 & -75 (raw + subpeaks)
print("\n--- P3a: Era split (1963-1993 vs 1994-2025) ---")
for label, mask_yr in [("1963-1993", yrs <= 1993), ("1994-2025", yrs >= 1994)]:
    for thr in [50, 75]:
        m = mask_yr & (ndst >= thr)
        ts, vs = t_hr[m], ndst[m]
        r = motif_1d(np.diff(ts))
        m1, m2, n1, n2 = marked_m1_m2(ts, vs, adj_dt=1.0)
        print(f"  {label} raw Dst<=-{thr:2d} (N={len(ts):5d}) | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} | M1={m1:+5.2f} M2_1h={m2:+6.2f}")
    # Also check OMNI2 3-hourly-sampled ap>=48 in same eras for direct apples-to-apples
    m_ap = mask_yr & (t_hr % 3 == 0) & (~np.isnan(ap)) & (ap >= 48)
    ts, vs = t_hr[m_ap], ap[m_ap]
    r = motif_1d(np.diff(ts))
    m1, m2, _, _ = marked_m1_m2(ts, vs, adj_dt=3.0)
    print(f"  {label} OMNI ap>=48 (N={len(ts):5d}) | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} | M1={m1:+5.2f} M2_3h={m2:+6.2f}")

# 4. P3b: CME-like vs CIR-like storms (using Dst <= -50 storms separated by >= 48h, looking at +/-24h solar wind around peak)
print("\n--- P3b: CME-like vs CIR-like storm classification (Dst <= -50, sep>=48h) ---")
m50 = ndst >= 50
pt, pv, clusters = decluster_peaks(t_hr[m50], ndst[m50], 48.0)
# Map time to index
t_to_i = {int(round(t)): i for i, t in enumerate(t_hr)}
cme_t, cme_v, cir_t, cir_v = [], [], [], []
cme_m2_dec = cme_m2_inc = cir_m2_dec = cir_m2_inc = 0
cme_rise_hr, cme_rec_hr, cir_rise_hr, cir_rec_hr = [], [], [], []
for (t_start, t_end, t_pk, v_pk) in clusters:
    ipk = t_to_i.get(int(round(t_pk)), -1)
    if ipk < 24 or ipk + 24 >= len(ndst): continue
    wbz = bz[ipk-24:ipk+12]; wv = vsw[ipk-24:ipk+24]
    if np.all(np.isnan(wbz)) or np.all(np.isnan(wv)): continue
    bz_min = float(np.nanmin(wbz)); v_max = float(np.nanmax(wv))
    i0 = t_to_i.get(int(round(t_start)), ipk); i1 = t_to_i.get(int(round(t_end)), ipk)
    seg_t = t_hr[i0:i1+1]; seg_v = ndst[i0:i1+1]
    ex = seg_v >= 50
    st, sv = seg_t[ex], seg_v[ex]
    dv = np.diff(sv); dt_s = np.diff(st)
    adj = dt_s == 1.0
    if bz_min <= -15.0:
        cme_t.extend(st); cme_v.extend(sv)
        cme_m2_dec += int(np.sum(dv[adj] < 0)); cme_m2_inc += int(np.sum(dv[adj] > 0))
        cme_rise_hr.append(t_pk - t_start); cme_rec_hr.append(t_end - t_pk)
    elif v_max >= 550.0 and bz_min > -12.0:
        cir_t.extend(st); cir_v.extend(sv)
        cir_m2_dec += int(np.sum(dv[adj] < 0)); cir_m2_inc += int(np.sum(dv[adj] > 0))
        cir_rise_hr.append(t_pk - t_start); cir_rec_hr.append(t_end - t_pk)

for name, dec, inc, rh, rech in [
    ("CME-like (Bz<=-15nT)", cme_m2_dec, cme_m2_inc, cme_rise_hr, cme_rec_hr),
    ("CIR-like (Vsw>=550, Bz>-12)", cir_m2_dec, cir_m2_inc, cir_rise_hr, cir_rec_hr),
]:
    z2 = (dec - inc) / math.sqrt(dec + inc) if (dec + inc) > 0 else 0.0
    print(f"  {name:28s}: N_storms={len(rh):3d} | med_rise={np.median(rh):.1f}h med_rec={np.median(rech):.1f}h (ratio={np.mean(rech)/max(np.mean(rh),0.1):.2f}x) | M2_1h z={z2:+.2f} (dec={dec}, inc={inc})")

# 5. Synthetic mechanism test: Smooth Sawtooth vs Sawtooth+Noise (explaining ap vs Dst vs VIX!)
print("\n--- Mechanism test: Synthetic Sawtooth + Additive Noise (varying noise sigma) ---")
rng = np.random.default_rng(139)
N_syn = 200000
# Poisson arrivals of fast-rise (1 step) / exponential-decay (tau=8 steps) impulses
env = np.zeros(N_syn)
arr = rng.random(N_syn) < 0.008
amps = rng.exponential(2.0, size=N_syn) * arr
decay = math.exp(-1.0 / 8.0)
for i in range(1, N_syn):
    env[i] = env[i-1] * decay + amps[i]
for sig in [0.0, 0.15, 0.40, 0.80, 1.50]:
    x = env + rng.normal(0.0, sig, size=N_syn)
    dx = np.diff(x)
    z_dn_c = (np.sum(dx < 0) - np.sum(dx > 0)) / math.sqrt(len(dx))
    thr = np.quantile(x, 0.96)
    idx = np.where(x >= thr)[0].astype(np.float64)
    r = motif_1d(np.diff(idx))
    m1, m2, _, _ = marked_m1_m2(idx, x[idx.astype(int)], adj_dt=1.0)
    print(f"  noise_sigma={sig:.2f} | cont z_down={z_dn_c:+6.2f} | tie1={r['tie_frac']:.3f} | chi2={r['chi2']:7.2f} zm={r['zm']:+6.2f} | M1={m1:+5.2f} M2={m2:+6.2f}")
