import csv, glob, math, re, datetime
import numpy as np

# =========================================================================
# 1. GOES XRS -11.16 sigma Marked M1 Confound Test: Obscuration vs Recharge
# =========================================================================
print("=== 1. GOES XRS Marked M1 Confound Test (Obscuration vs Recharge) ===")
g_t, g_e, g_ar, g_lon = [], [], [], []
cls_mult = {'A': 1e-8, 'B': 1e-7, 'C': 1e-6, 'M': 1e-5, 'X': 1e-4}
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt")):
    with open(fp) as f:
        for line in f:
            if len(line) < 65 or not line.startswith("31777"): continue
            try:
                yy = int(line[5:7]); mm = int(line[7:9]); dd = int(line[9:11])
                yr = 1900 + yy if yy >= 70 else 2000 + yy
                hh = int(line[18:20]); mi = int(line[20:22])
                if hh == 24: hh = 23; mi = 59
                dt = datetime.datetime(yr, mm, dd, hh, mi, tzinfo=datetime.timezone.utc)
                cls_ch = line[59:60].upper()
                val = float(line[60:63]) / 10.0
                if cls_ch not in cls_mult: continue
                ar = line[80:85].strip() if len(line) >= 85 else ""
                loc = line[32:38].strip()
                lon = None
                m = re.match(r"^[NS]\d{2}([EW])(\d{2})$", loc)
                if m:
                    lon = int(m.group(2)) * (1 if m.group(1) == 'W' else -1)
                g_t.append(dt.timestamp()); g_e.append(cls_mult[cls_ch] * val)
                g_ar.append(ar); g_lon.append(lon)
            except Exception:
                pass
g_t = np.array(g_t); g_e = np.array(g_e)
order = np.argsort(g_t); g_t = g_t[order]; g_e = g_e[order]
g_ar = [g_ar[i] for i in order]; g_lon = [g_lon[i] for i in order]

def goes_m1(t, e, min_dt_hr=0.0, top_q=0.90):
    thr = np.quantile(e, top_q)
    g = np.diff(t)
    na = nb = 0; lrs = []
    for i in range(1, len(t)-1):
        db, da = g[i-1], g[i]
        if db <= min_dt_hr*3600.0 or da <= min_dt_hr*3600.0: continue
        if e[i] >= thr:
            if da < db: na += 1
            elif da > db: nb += 1
            lrs.append(math.log10(da / db))
    nt = na + nb
    z = (na - nb) / math.sqrt(nt) if nt else 0.0
    return nt, z, (float(np.median(lrs)) if lrs else 0.0)

for lbl, emin in [("All flares", 0.0), (">= C1.0", 1e-6), (">= C5.0", 5e-6), (">= M1.0", 1e-5)]:
    m = g_e >= emin
    t_s, e_s = g_t[m], g_e[m]
    row = []
    for mh in [0.0, 1.0, 2.0, 6.0]:
        nt, z, mlr = goes_m1(t_s, e_s, min_dt_hr=mh, top_q=0.80)
        row.append(f"dt>{int(mh)}h: z={z:+6.2f}(n={nt})")
    print(f"  Full-disk {lbl:10s} (N={len(t_s):5d}) | " + " | ".join(row))

# Within-AR central |lon|<=45
ar_dict = {}
for t, e, ar, lon in zip(g_t, g_e, g_ar, g_lon):
    if ar and ar.isdigit() and lon is not None and abs(lon) <= 45:
        ar_dict.setdefault(ar, []).append((t, e))
for lbl, emin in [("Within-AR |lon|<=45 All", 0.0), ("Within-AR |lon|<=45 >=C1.0", 1e-6)]:
    all_e = [e for seq in ar_dict.values() for _, e in seq if e >= emin]
    if not all_e: continue
    thr = np.quantile(all_e, 0.80)
    for mh in [0.0, 2.0, 6.0]:
        na = nb = 0
        for seq in ar_dict.values():
            s = [(t, e) for t, e in seq if e >= emin]
            if len(s) < 3: continue
            ts = np.array([x[0] for x in s]); es = np.array([x[1] for x in s])
            g = np.diff(ts)
            for i in range(1, len(ts)-1):
                if g[i-1] <= mh*3600 or g[i] <= mh*3600: continue
                if es[i] >= thr:
                    if g[i] < g[i-1]: na += 1
                    elif g[i] > g[i-1]: nb += 1
        nt = na + nb
        z = (na - nb) / math.sqrt(nt) if nt else 0.0
        print(f"  {lbl:28s} dt>{int(mh)}h | n={nt:4d} z={z:+6.2f}")

# =========================================================================
# 2. GFZ ap (LS-2) Split-Half Out-of-Sample Replication (1932-1978 vs 1979-2026)
# =========================================================================
print("\n=== 2. GFZ ap>=48 & >=80 Split-Half Replication (1932-1978 vs 1979-2026) ===")
t_hr, ap_v, yr_v = [], [], []
with open("/workspace/axiom-zero/notes/cycle138/gfz_kp_ap_1932.txt") as f:
    for line in f:
        if not line.strip() or line.startswith("#"): continue
        p = line.split()
        if len(p) < 23: continue
        yr = int(p[0]); day = int(p[3])
        for k in range(8):
            val = int(p[15 + k])
            if val >= 0:
                t_hr.append(day * 24.0 + k * 3.0); ap_v.append(val); yr_v.append(yr)
t_hr = np.array(t_hr); ap_v = np.array(ap_v); yr_v = np.array(yr_v)

def motif_z(g):
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    return zm*zm+zp*zp+zt*zt, zm, c123+c321+c132+c231+c213+c312

for thr in [48, 80]:
    for lbl, cond in [("1932-1978", yr_v <= 1978), ("1979-2026", yr_v >= 1979)]:
        m = cond & (ap_v >= thr)
        ts, vs = t_hr[m], ap_v[m]
        g = np.diff(ts)
        chi2, zm, n3 = motif_z(g)
        dv = np.diff(vs); adj = (g == 3.0)
        nd = int(np.sum(dv[adj] < 0)); ni = int(np.sum(dv[adj] > 0))
        ze = (nd - ni) / math.sqrt(nd + ni) if (nd + ni) else 0.0
        q80 = np.quantile(vs, 0.80); na = nb = 0
        for i in range(1, len(ts)-1):
            if vs[i] >= q80:
                if g[i] < g[i-1]: na += 1
                elif g[i] > g[i-1]: nb += 1
        zdt = (na - nb) / math.sqrt(na + nb) if (na + nb) else 0.0
        print(f"  ap>={thr:2d} {lbl} (N={len(ts):4d}, n3={n3:4d}) | chi2={chi2:6.2f} zm={zm:+5.2f} | M1: z={zdt:+5.2f} | M2(3h): z={ze:+5.2f}")

# =========================================================================
# 3. FAST FRB Pooled Meta-Test across all 3 Repeaters (N = 4,591 bursts)
# =========================================================================
print("\n=== 3. Pooled 3-Repeater FAST FRB Meta-Test (N=4,591 bursts) ===")
def load_all3():
    cats = []
    # Li+2021
    t, e = [], []
    with open("/workspace/axiom-zero/notes/cycle138/li2021_src/ms-nat-current211014.tex") as f:
        for line in f:
            m = re.match(r"^\s*(\d+)\s*&\s*(587\d\d\.\d+)\s*&.*?&.*?&.*?&.*?&\s*([0-9.]+)", line)
            if m: t.append(float(m.group(2))*86400.0); e.append(float(m.group(3)))
    cats.append(("FRB20121102A", np.array(t), np.array(e)))
    # Zhang+2023
    t, e = [], []
    with open("/workspace/axiom-zero/notes/cycle138/frb20220912a_vizier.tsv") as f:
        for line in f:
            p = line.split("\t")
            if len(p) >= 12:
                try:
                    int(p[0].strip()); t.append(float(p[1].strip())*86400.0); e.append(float(p[11].strip()))
                except ValueError: pass
    cats.append(("FRB20220912A", np.array(t), np.array(e)))
    # Xu+2022
    t, e = [], []
    with open("/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt") as f:
        for line in f:
            if not line.strip() or line.startswith("#"): continue
            p = line.split()
            if len(p) >= 6: t.append(float(p[1])*86400.0); e.append(float(p[5]))
    cats.append(("FRB20201124A", np.array(t), np.array(e)))
    return cats

cats = load_all3()
for ms in [0.0, 0.1, 1.0]:
    c123=c321=c132=c231=c213=c312=0
    na20=nb20=na10=nb10=0; nd10=ni10=0
    for nm, ts, es in cats:
        ord_i = np.argsort(ts); ts, es = ts[ord_i], es[ord_i]
        # split sessions
        sess = []; ct, ce = [ts[0]], [es[0]]
        for ti, ei in zip(ts[1:], es[1:]):
            if ti - ct[-1] > 1800.0:
                sess.append((np.array(ct), np.array(ce))); ct, ce = [ti], [ei]
            else: ct.append(ti); ce.append(ei)
        sess.append((np.array(ct), np.array(ce)))
        q80 = np.quantile(es, 0.80); q90 = np.quantile(es, 0.90)
        for t, e in sess:
            if ms > 0:
                mt, me = [t[0]], [e[0]]
                for ti, ei in zip(t[1:], e[1:]):
                    if ti - mt[-1] >= ms: mt.append(ti); me.append(ei)
                    else: me[-1] += ei
                t, e = np.array(mt), np.array(me)
            if len(t) >= 4:
                g = np.diff(t); g = g[g > 0]
                if len(g) >= 3:
                    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
                    c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
                    c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
                    c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
            if len(t) >= 3:
                g = np.diff(t)
                for i in range(1, len(t)-1):
                    if e[i] >= q80:
                        if g[i] < g[i-1]: na20 += 1
                        elif g[i] > g[i-1]: nb20 += 1
                    if e[i] >= q90:
                        if g[i] < g[i-1]: na10 += 1
                        elif g[i] > g[i-1]: nb10 += 1
            if len(t) >= 2:
                g = np.diff(t)
                for i in range(len(g)):
                    if g[i] < 10.0:
                        if e[i+1] < e[i]: nd10 += 1
                        elif e[i+1] > e[i]: ni10 += 1
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt; n3 = c123+c321+c132+c231+c213+c312
    print(f"  POOLED 3-FRB (ms={ms:3.1f}s) | n3={n3:4d} chi2={chi2:5.2f} zm={zm:+5.2f} zp={zp:+5.2f} zt={zt:+5.2f} | M1(top20%): z={pz(na20,nb20):+5.2f} (n={na20+nb20}) | M1(top10%): z={pz(na10,nb10):+5.2f} (n={na10+nb10}) | M2(dt<10s): z={pz(nd10,ni10):+5.2f} (n={nd10+ni10})")

# =========================================================================
# 4. LS-1 (20-AA dord): Single-parameter gap-regime persistence predictor R^2
# =========================================================================
print("\n=== 4. LS-1 20-AA dord: Short-Gap Regime Persistence P(g_{i+1}<=5 | g_i<=5) - P(g<=5) ===")
CODON_TABLE = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G'
}
AAS = sorted(list(set(CODON_TABLE.values()) - {'*'}))
AA_IDX = {a: i for i, a in enumerate(AAS)}

for nm, pth in [
    ("E. coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B. subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("M. jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
]:
    seqs = []; cur = []
    with open(pth) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            if line.startswith(">"):
                if cur: seqs.append("".join(cur))
                cur = []
            else: cur.append(line.upper())
        if cur: seqs.append("".join(cur))
    prots = []
    for dna in seqs:
        aa = []
        for i in range(0, len(dna)-2, 3):
            c = CODON_TABLE.get(dna[i:i+3], '')
            if c == '*': break
            if c: aa.append(c)
        if len(aa) >= 60: prots.append(np.array([AA_IDX[x] for x in aa], dtype=np.int8))
    rng = np.random.default_rng(138)
    dord = np.zeros(20); persist5 = np.zeros(20)
    for ai in range(20):
        obs_s = perm_s = 0.0; n_p = 0
        n_ss = n_s = n_tot = 0; p_ss_exp = 0.0
        for arr in prots:
            pos = np.flatnonzero(arr == ai)
            if len(pos) < 4: continue
            g = np.diff(pos).astype(np.float64)
            obs_s += float(np.sum(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
            n_p += len(g) - 1
            pa = 0.0
            for _ in range(5):
                gp = rng.permutation(g)
                pa += float(np.sum(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
            perm_s += pa / 5.0
            s = (g <= 5.0)
            n_ss += int(np.sum(s[:-1] & s[1:]))
            n_s += int(np.sum(s))
            n_tot += len(s) - 1
            # exact hypergeometric expectation of adjacent (S,S) pairs within protein: k*(k-1)/m
            k = int(np.sum(s)); m = len(s)
            p_ss_exp += (k * (k - 1)) / m if m > 1 else 0.0
        dord[ai] = (obs_s - perm_s) / n_p
        persist5[ai] = (n_ss - p_ss_exp) / n_tot
    r = float(np.corrcoef(dord, persist5)[0, 1])
    print(f"  {nm:14s}: corr(dord, excess_adjacent_SS<=5) r = {r:+.4f} (R^2 = {r*r:.3f})")
