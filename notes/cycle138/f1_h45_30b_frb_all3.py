import csv, glob, math, re, datetime
import numpy as np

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
    rng = np.random.default_rng(138)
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

def split_sessions_marked(ts, E, sess_gap_sec=1800.0):
    order = np.argsort(ts)
    ts = ts[order]; E = E[order]
    sessions = []
    cur_t = [ts[0]]; cur_e = [E[0]]
    for t, e in zip(ts[1:], E[1:]):
        if t - cur_t[-1] > sess_gap_sec:
            sessions.append((np.array(cur_t), np.array(cur_e)))
            cur_t = [t]; cur_e = [e]
        else:
            cur_t.append(t); cur_e.append(e)
    sessions.append((np.array(cur_t), np.array(cur_e)))
    return sessions

def merge_subbursts(t, e, ms):
    if ms <= 0: return t, e
    mt = [t[0]]; me = [e[0]]
    for ti, ei in zip(t[1:], e[1:]):
        if ti - mt[-1] >= ms:
            mt.append(ti); me.append(ei)
        else:
            # keep sum of energy / max energy (sum fluence for merged sub-burst)
            me[-1] = me[-1] + ei
    return np.array(mt), np.array(me)

def marked_asymmetry(sessions, E_all, top_q=0.80, short_cuts=(10.0, 30.0), min_sep=0.0):
    thresh = np.quantile(E_all, top_q)
    # M1: around top events (with valid dt_before and dt_after inside same session)
    n_after_shorter = 0; n_before_shorter = 0; log_ratios = []
    # Also control: bottom 80% events
    nb_as = 0; nb_bs = 0
    for t, e in sessions:
        t, e = merge_subbursts(t, e, min_sep)
        if len(t) < 3: continue
        g = np.diff(t)
        for i in range(1, len(t) - 1):
            db, da = g[i-1], g[i]
            if db <= 0 or da <= 0: continue
            if e[i] >= thresh:
                if da < db: n_after_shorter += 1
                elif da > db: n_before_shorter += 1
                log_ratios.append(math.log10(da / db))
            else:
                if da < db: nb_as += 1
                elif da > db: nb_bs += 1
    nt = n_after_shorter + n_before_shorter
    z_dt = (n_after_shorter - n_before_shorter) / math.sqrt(nt) if nt > 0 else 0.0
    med_lr = float(np.median(log_ratios)) if log_ratios else 0.0
    nb = nb_as + nb_bs
    z_dt_bg = (nb_as - nb_bs) / math.sqrt(nb) if nb > 0 else 0.0

    # M2: energy ordering on consecutive pairs (E_{i+1} < E_i vs E_{i+1} > E_i)
    m2 = {}
    for cut in list(short_cuts) + [None]:
        n_dec = 0; n_inc = 0
        for t, e in sessions:
            t, e = merge_subbursts(t, e, min_sep)
            if len(t) < 2: continue
            g = np.diff(t)
            for i in range(len(g)):
                if cut is not None and g[i] >= cut: continue
                if e[i+1] < e[i]: n_dec += 1
                elif e[i+1] > e[i]: n_inc += 1
        n2 = n_dec + n_inc
        z_e = (n_dec - n_inc) / math.sqrt(n2) if n2 > 0 else 0.0
        m2[cut] = (n2, z_e)
    return dict(nt=nt, z_dt=z_dt, med_lr=med_lr, z_dt_bg=z_dt_bg, m2=m2)

def eval_catalog(name, ts_sec, E, sess_gap_sec=1800.0, min_seps=(0.0, 0.1, 1.0), scale_cuts=(1.0, 10.0, 30.0), short_cuts=(10.0, 30.0), do_unmarked=True):
    sessions = split_sessions_marked(ts_sec, E, sess_gap_sec)
    print(f"\n================ {name} (N={len(ts_sec)}, sessions={len(sessions)}) ================")
    if do_unmarked:
        for ms in min_seps:
            gl = []
            for t, e in sessions:
                tm, _ = merge_subbursts(t, e, ms)
                if len(tm) >= 4: gl.append(np.diff(tm))
            r = motif_pooled(gl)
            print(f"  min_sep={ms:4.1f}s | sess={r['n_sess']:3d} n3={r['n3']:5d} | dmarg={r['dmarg']:+.4f} dord={r['dord']:+.4f} | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} zp={r['zp']:+5.2f} zt={r['zt']:+5.2f} sinc={r['sinc']:+.4f}")
        # Energy cuts (top 50% and top 25%) at min_sep=1.0s (or 0 for non-FRB)
        ms_ref = 1.0 if 1.0 in min_seps else 0.0
        for q in (0.50, 0.75):
            thr = np.quantile(E, q)
            gl = []
            for t, e in sessions:
                tm, em = merge_subbursts(t, e, ms_ref)
                sel = tm[em >= thr]
                if len(sel) >= 4: gl.append(np.diff(sel))
            r = motif_pooled(gl)
            print(f"  E>=Q{int(q*100):2d} (ms={ms_ref}) | sess={r['n_sess']:3d} n3={r['n3']:5d} | chi2={r['chi2']:6.2f} zm={r['zm']:+5.2f} sinc={r['sinc']:+.4f}")
        # L-RES thinning at ms_ref
        rng = np.random.default_rng(138)
        for p in (0.5, 0.25):
            chis, zms = [], []
            for _ in range(50):
                gl = []
                for t, e in sessions:
                    tm, _ = merge_subbursts(t, e, ms_ref)
                    sel = tm[rng.random(len(tm)) < p]
                    if len(sel) >= 4: gl.append(np.diff(sel))
                r = motif_pooled(gl)
                if r['n3'] >= 20:
                    chis.append(r['chi2']); zms.append(r['zm'])
            if chis:
                print(f"  L-RES p={p:4.2f} (50 reps) | mean_chi2={np.mean(chis):5.2f} mean_zm={np.mean(zms):+5.2f}")
        # Scale splits (on raw ms=0.0 so we see <1s sub-burst/short-wait peak too!)
        for cut in scale_cuts:
            for mode in ('lt', 'ge'):
                c123=c321=c132=c231=c213=c312=0; npos=nneg=0
                for t, _ in sessions:
                    if len(t) < 4: continue
                    g = np.diff(t); g = g[g > 0]
                    if len(g) < 3: continue
                    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
                    m = (np.maximum(np.maximum(s1,s2),s3) < cut) if mode=='lt' else (np.minimum(np.minimum(s1,s2),s3) >= cut)
                    s1, s2, s3 = s1[m], s2[m], s3[m]
                    c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
                    c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
                    c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
                pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
                zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
                chi2 = zm*zm + zp*zp + zt*zt; n3 = c123+c321+c132+c231+c213+c312
                if n3 >= 10:
                    print(f"  scale {mode} {cut:5.1f}s (raw) | n3={n3:5d} | chi2={chi2:6.2f} zm={zm:+5.2f} zp={zp:+5.2f} zt={zt:+5.2f}")
    # Marked asymmetry (P3)
    for q in (0.80, 0.90):
        for ms in (0.0, 1.0) if 1.0 in min_seps else (0.0,):
            ma = marked_asymmetry(sessions, E, top_q=q, short_cuts=short_cuts, min_sep=ms)
            m2_str = " | ".join([f"dt<{k}:{v[1]:+5.2f}(n={v[0]})" if k is not None else f"all:{v[1]:+5.2f}(n={v[0]})" for k, v in ma['m2'].items()])
            print(f"  MARKED top-{int((1-q)*100):2d}% (ms={ms}) | M1(dt_a<dt_b): z={ma['z_dt']:+5.2f} (n={ma['nt']}, med_log10={ma['med_lr']:+.3f}; bg_z={ma['z_dt_bg']:+5.2f}) | M2(E_next<E): {m2_str}")

# 1. Parse FAST FRB 20121102A (Li et al. 2021 Nature, arXiv:2107.08205)
li_mjd, li_flu = [], []
with open("/workspace/axiom-zero/notes/cycle138/li2021_src/ms-nat-current211014.tex") as f:
    for line in f:
        m = re.match(r"^\s*(\d+)\s*&\s*(587\d\d\.\d+)\s*&.*?&.*?&.*?&.*?&\s*([0-9.]+)", line)
        if m:
            li_mjd.append(float(m.group(2)))
            li_flu.append(float(m.group(3)))
li_mjd = np.array(li_mjd); li_flu = np.array(li_flu)
print(f"Parsed FAST FRB 20121102A (Li+2021): N={len(li_mjd)} bursts (expected 1652)")
eval_catalog("FAST FRB 20121102A (Li+2021)", li_mjd * 86400.0, li_flu, sess_gap_sec=1800.0)

# 2. Parse FAST FRB 20220912A (Zhang et al. 2023 ApJ, VizieR J/ApJ/955/142/table1)
z_mjd, z_flu = [], []
with open("/workspace/axiom-zero/notes/cycle138/frb20220912a_vizier.tsv") as f:
    for line in f:
        if not line.strip() or line.startswith("#") or line.startswith("ID") or line.startswith(" ") or line.startswith("-"):
            # check if first token is integer
            parts = line.split("\t")
            if len(parts) >= 12:
                try:
                    int(parts[0].strip())
                    z_mjd.append(float(parts[1].strip()))
                    z_flu.append(float(parts[11].strip()))
                except ValueError:
                    pass
        else:
            parts = line.split("\t")
            if len(parts) >= 12:
                try:
                    int(parts[0].strip())
                    z_mjd.append(float(parts[1].strip()))
                    z_flu.append(float(parts[11].strip()))
                except ValueError:
                    pass
z_mjd = np.array(z_mjd); z_flu = np.array(z_flu)
print(f"\nParsed FAST FRB 20220912A (Zhang+2023): N={len(z_mjd)} bursts (expected 1076)")
eval_catalog("FAST FRB 20220912A (Zhang+2023)", z_mjd * 86400.0, z_flu, sess_gap_sec=1800.0)

# 3. Parse FAST FRB 20201124A (Xu et al. 2022 Nature, cycle137)
x_mjd, x_flu = [], []
with open("/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt") as f:
    for line in f:
        if not line.strip() or line.startswith("#"): continue
        p = line.split()
        if len(p) >= 6:
            x_mjd.append(float(p[1])) # BAT MJD
            x_flu.append(float(p[5])) # fluence (Jy s)
x_mjd = np.array(x_mjd); x_flu = np.array(x_flu)
print(f"\nParsed FAST FRB 20201124A (Xu+2022): N={len(x_mjd)} bursts (expected 1863)")
eval_catalog("FAST FRB 20201124A (Xu+2022)", x_mjd * 86400.0, x_flu, sess_gap_sec=1800.0)

# 4. Positive control: ComCat Global M>=4.5 Earthquakes (notes/cycle100/glob_20*.csv)
eq_t, eq_m = [], []
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_20*.csv")):
    with open(fp) as f:
        r = csv.DictReader(f)
        for row in r:
            try:
                dt = datetime.datetime.fromisoformat(row["time"].replace("Z", "+00:00"))
                m = float(row["mag"])
                if m >= 4.5:
                    eq_t.append(dt.timestamp()); eq_m.append(m)
            except Exception:
                pass
eq_t = np.array(eq_t); eq_m = np.array(eq_m)
print(f"\nParsed ComCat Global M>=4.5 Earthquakes: N={len(eq_t)}")
eval_catalog("ComCat Global M>=4.5 Earthquakes (positive control)", eq_t, eq_m, sess_gap_sec=1e12, min_seps=(0.0,), scale_cuts=(3600.0, 86400.0), short_cuts=(3600.0, 86400.0), do_unmarked=True)

# 5. Comparison control: NOAA GOES XRS Solar Flares (1996-2016, cycle136)
g_t, g_e = [], []
cls_mult = {'A': 1e-8, 'B': 1e-7, 'C': 1e-6, 'M': 1e-5, 'X': 1e-4}
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt")):
    with open(fp) as f:
        for line in f:
            if len(line) < 65 or not line.startswith("31777"): continue
            try:
                yy = int(line[5:7]); mm = int(line[7:9]); dd = int(line[9:11])
                yr = 1900 + yy if yy >= 70 else 2000 + yy
                hh = int(line[18:20]); mi = int(line[20:22]) # peak time or start time
                if hh == 24: hh = 23; mi = 59
                dt = datetime.datetime(yr, mm, dd, hh, mi, tzinfo=datetime.timezone.utc)
                cls_ch = line[59:60].upper()
                val = float(line[60:63]) / 10.0
                if cls_ch in cls_mult:
                    g_t.append(dt.timestamp()); g_e.append(cls_mult[cls_ch] * val)
            except Exception:
                pass
g_t = np.array(g_t); g_e = np.array(g_e)
print(f"\nParsed GOES XRS Solar Flares (1996-2016): N={len(g_t)}")
if len(g_t) > 100:
    eval_catalog("GOES XRS Solar Flares (full-disk comparison)", g_t, g_e, sess_gap_sec=1e12, min_seps=(0.0,), scale_cuts=(21600.0, 86400.0), short_cuts=(21600.0, 86400.0), do_unmarked=False)
