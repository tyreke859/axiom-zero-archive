import math, numpy as np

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

# Parse GFZ 3-hourly ap (1932-2026)
t_hr = []; ap_v = []
with open("/workspace/axiom-zero/notes/cycle138/gfz_kp_ap_1932.txt") as f:
    for line in f:
        if not line.strip() or line.startswith("#"): continue
        p = line.split()
        if len(p) < 23: continue
        day = int(p[3])
        for k in range(8):
            val = int(p[15 + k])
            if val >= 0:
                t_hr.append(day * 24.0 + k * 3.0)
                ap_v.append(val)
t_hr = np.array(t_hr); ap_v = np.array(ap_v)
print(f"GFZ 3-hourly ap loaded: N={len(ap_v)} intervals ({t_hr[0]/8766:.1f} to {t_hr[-1]/8766:.1f} yrs from 1932)")

def decluster_peaks(t, v, min_gap_hr):
    # Keep highest peak in each cluster separated by >= min_gap_hr
    out_t, out_v = [], []
    ct, cv = [t[0]], [v[0]]
    for ti, vi in zip(t[1:], v[1:]):
        if ti - ct[-1] <= min_gap_hr:
            ct.append(ti); cv.append(vi)
        else:
            idx = int(np.argmax(cv))
            out_t.append(ct[idx]); out_v.append(cv[idx])
            ct, cv = [ti], [vi]
    idx = int(np.argmax(cv))
    out_t.append(ct[idx]); out_v.append(cv[idx])
    return np.array(out_t), np.array(out_v)

print("\n--- P1: Raw 3-hourly ap exceedances (ap >= thr) ---")
for thr in [48, 80, 111, 154]:
    m = ap_v >= thr
    ts = t_hr[m]; vs = ap_v[m]
    r = motif_1d(np.diff(ts))
    # Marked consecutive ap_{i+1} < ap_i on adjacent 3h steps (dt == 3h) and all
    g = np.diff(ts); dv = np.diff(vs)
    adj = g == 3.0
    n_dec = int(np.sum(dv[adj] < 0)); n_inc = int(np.sum(dv[adj] > 0))
    z_e_adj = (n_dec - n_inc) / math.sqrt(n_dec + n_inc) if (n_dec + n_inc) else 0.0
    # Marked M1 around top-20% of exceedances
    q80 = np.quantile(vs, 0.80)
    na = nb = 0
    for i in range(1, len(ts)-1):
        if vs[i] >= q80:
            if g[i] < g[i-1]: na += 1
            elif g[i] > g[i-1]: nb += 1
    z_dt = (na - nb) / math.sqrt(na + nb) if (na + nb) else 0.0
    print(f"  ap>={thr:3d} (N={len(ts):5d}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:7.2f} zm={r['zm']:+6.2f} zp={r['zp']:+5.2f} zt={r['zt']:+5.2f} sinc={r['sinc']:+.4f} | M1(dt_a<dt_b): z={z_dt:+5.2f} | M2(ap_next<ap, 3h): z={z_e_adj:+6.2f}")

print("\n--- P1b: Rapid-onset spikes (d_ap >= thr) ---")
dap = np.diff(ap_v); t_dap = t_hr[1:]
for thr in [40, 60, 80]:
    ts = t_dap[dap >= thr]
    r = motif_1d(np.diff(ts))
    print(f"  d_ap>={thr:2d} (N={len(ts):5d}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:7.2f} zm={r['zm']:+6.2f} sinc={r['sinc']:+.4f}")

print("\n--- P2: Declustered distinct storm peaks (sep >= 24h, 72h) ---")
for thr in [48, 80, 111]:
    m = ap_v >= thr
    ts, vs = t_hr[m], ap_v[m]
    for sep in [24.0, 72.0]:
        dt_p, dv_p = decluster_peaks(ts, vs, sep)
        r = motif_1d(np.diff(dt_p))
        # Marked M1 on declustered peaks
        q80 = np.quantile(dv_p, 0.80); g = np.diff(dt_p)
        na = nb = 0
        for i in range(1, len(dt_p)-1):
            if dv_p[i] >= q80:
                if g[i] < g[i-1]: na += 1
                elif g[i] > g[i-1]: nb += 1
        z_dt = (na - nb) / math.sqrt(na + nb) if (na + nb) else 0.0
        print(f"  ap>={thr:3d} declust>={int(sep):2d}h (N={len(dt_p):4d}) | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} sinc={r['sinc']:+.4f} | M1: z={z_dt:+5.2f}")
