import csv, math, numpy as np
R_EXP = 2.0 * math.log(2.0) - 1.0

def motif_pooled(gap_lists):
    c123=c321=c132=c231=c213=c312=0; npos=nneg=0; n_sess=0
    all_g = []
    for g in gap_lists:
        g = np.asarray(g, dtype=np.float64); g = g[g > 0]
        if len(g) < 3: continue
        n_sess += 1; all_g.append(g)
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
        d = np.diff(g); npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt; n3 = c123+c321+c132+c231+c213+c312
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    # Pooled within-session 2D decomp
    rng = np.random.default_rng(137)
    obs_s = 0.0; perm_s = 0.0; npairs = 0
    for g in all_g:
        obs_s += float(np.sum(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
        npairs += len(g) - 1
        pa = 0.0
        for _ in range(15):
            gp = rng.permutation(g)
            pa += float(np.sum(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
        perm_s += pa / 15.0
    r_obs = obs_s / npairs if npairs else 0; r_gp = perm_s / npairs if npairs else 0
    return dict(n_sess=n_sess, n3=n3, dmarg=r_gp-R_EXP, dord=r_obs-r_gp, chi2=chi2, zm=zm, zp=zp, zt=zt, sinc=sinc)

def split_sessions(ts_sec, sess_gap_sec=1800.0):
    ts_sec = np.sort(np.asarray(ts_sec, dtype=np.float64))
    sessions = []; cur = [ts_sec[0]]
    for t in ts_sec[1:]:
        if t - cur[-1] > sess_gap_sec:
            sessions.append(np.array(cur)); cur = [t]
        else:
            cur.append(t)
    sessions.append(np.array(cur))
    return sessions

def eval_frb(name, ts_sec, min_sep_list=(0.0, 0.1, 1.0)):
    sessions = split_sessions(ts_sec, 1800.0)
    print(f'\n=== {name}: total N={len(ts_sec)}, sessions(gap>30m)={len(sessions)} ===')
    for ms in min_sep_list:
        gl = []
        for s in sessions:
            if ms > 0:
                # merge sub-bursts closer than ms seconds
                merged = [s[0]]
                for t in s[1:]:
                    if t - merged[-1] >= ms: merged.append(t)
                s = np.array(merged)
            if len(s) >= 4: gl.append(np.diff(s))
        r = motif_pooled(gl)
        print(f'  min_sep={ms:4.1f}s | sess={r["n_sess"]:2d} n3={r["n3"]:4d} | dmarg={r["dmarg"]:+.4f} dord={r["dord"]:+.4f} | chi2={r["chi2"]:6.2f} zm={r["zm"]:+5.2f} zp={r["zp"]:+5.2f} zt={r["zt"]:+5.2f} sinc={r["sinc"]:+.4f}')
    # L-RES blind thinning on min_sep=1.0s (distinct bursts, no multi-component sub-bursts)
    rng = np.random.default_rng(137)
    for p in [0.5, 0.25, 0.1]:
        chis, zms, sincs = [], [], []
        for _ in range(50):
            gl = []
            for s in sessions:
                merged = [s[0]]
                for t in s[1:]:
                    if t - merged[-1] >= 1.0: merged.append(t)
                s = np.array(merged)
                s = s[rng.random(len(s)) < p]
                if len(s) >= 4: gl.append(np.diff(s))
            r = motif_pooled(gl)
            if r['n3'] >= 20:
                chis.append(r['chi2']); zms.append(r['zm']); sincs.append(r['sinc'])
        if chis:
            print(f'  L-RES p={p:4.2f} (50 reps, sep>=1s) | mean_chi2={np.mean(chis):5.2f} mean_zm={np.mean(zms):+5.2f} mean_sinc={np.mean(sincs):+.4f}')
    # Gap-scale split on sep>=1.0s: short (<30s) vs mid/long (>=30s)
    for lbl, cut, mode in [('short (<30s)', 30.0, 'lt'), ('long (>=30s)', 30.0, 'ge')]:
        c123=c321=c132=c231=c213=c312=0; npos=nneg=0
        for s in sessions:
            merged = [s[0]]
            for t in s[1:]:
                if t - merged[-1] >= 1.0: merged.append(t)
            if len(merged) < 4: continue
            g = np.diff(merged)
            s1, s2, s3 = g[:-2], g[1:-1], g[2:]
            m = (np.maximum(np.maximum(s1,s2),s3) < cut) if mode=='lt' else (np.minimum(np.minimum(s1,s2),s3) >= cut)
            s1, s2, s3 = s1[m], s2[m], s3[m]
            c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
            c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
            c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
            d = g[1:] - g[:-1]; dm = (np.maximum(g[1:], g[:-1]) < cut) if mode=='lt' else (np.minimum(g[1:], g[:-1]) >= cut)
            npos += int(np.sum(d[dm] > 0)); nneg += int(np.sum(d[dm] < 0))
        pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
        zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
        chi2 = zm*zm + zp*zp + zt*zt; n3 = c123+c321+c132+c231+c213+c312
        sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
        print(f'  scale {lbl:14s} | n3={n3:4d} | chi2={chi2:6.2f} zm={zm:+5.2f} sinc={sinc:+.4f}')

# 1. Load FRB 121102 Arecibo (Aggarwal et al. 2021)
ts_121102_all = []
ts_121102_comp1 = []
with open('/workspace/axiom-zero/notes/cycle137/frb121102_arecibo.csv') as f:
    rdr = csv.DictReader(f)
    for row in rdr:
        t_mjd = float(row['$\\mu_t$ (ms)'])
        ts_121102_all.append(t_mjd * 86400.0)
        if row['comp_num'].strip() == '1':
            ts_121102_comp1.append(t_mjd * 86400.0)
eval_frb('FRB 121102 (Arecibo, all sub-bursts)', ts_121102_all, (0.0, 0.1, 1.0))

# 2. Load FRB 20201124A FAST (Xu et al. 2022, Figshare 19688845)
ts_201124 = []
with open('/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith('#'): continue
        parts = line.split()
        if len(parts) >= 2:
            ts_201124.append(float(parts[1]) * 86400.0)
eval_frb('FRB 20201124A (FAST, Xu+2022)', ts_201124, (0.0, 0.1, 1.0))