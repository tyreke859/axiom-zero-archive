import math, numpy as np
R_EXP = 2.0 * math.log(2.0) - 1.0

def decomp_and_motif(label, g, rng):
    g = np.asarray(g, dtype=np.float64); g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp = np.mean([float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))) for gp in (rng.permutation(g) for _ in range(15))])
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    d = np.diff(g); npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    print(f'{label:40s} | n={len(g):6d} | dmarg={rp-R_EXP:+.4f} dord={r_obs-rp:+.4f} | chi2={chi2:6.2f} zm={zm:+5.2f} sinc={sinc:+.4f}')

rng = np.random.default_rng(137)
print('=== LS-1b: MERTENS EXCURSIONS (REMOVING mu(n)=0 FLAT STALLS AT M(n)==0) ===')
with open('/workspace/axiom-zero/notes/cycle137/ls1_arith.bin', 'rb') as f:
    _ = np.fromfile(f, dtype=np.int32, count=1000001)
    n_mz = int(np.fromfile(f, dtype=np.int32, count=1)[0])
    m_zeros = np.fromfile(f, dtype=np.int32, count=n_mz)
# Collapse consecutive zeros (gap==1) to first entry of each zero-run
exc_entries = [m_zeros[0]]
for z in m_zeros[1:]:
    if z - exc_entries[-1] > 1: exc_entries.append(z)
exc_entries = np.array(exc_entries)
decomp_and_motif('Mertens raw M==0 [1,1e7]', np.diff(m_zeros), rng)
decomp_and_motif('Mertens strict excursions (gap>1)', np.diff(exc_entries), rng)
# Also check gaps > 2 (collapse micro-oscillations)
exc2 = [m_zeros[0]]
for z in m_zeros[1:]:
    if z - exc2[-1] > 2: exc2.append(z)
decomp_and_motif('Mertens excursions (gap>2)', np.diff(exc2), rng)

print('\n=== LS-2b: FAST FRB 20201124A FLUENCE/SNR THRESHOLDS & PUBLISHED WAITING TIMES ===')
rows = []
with open('/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith('#'): continue
        p = line.split()
        if len(p) >= 6:
            rows.append((float(p[1])*86400.0, float(p[2]), float(p[5]))) # bat_sec, snr, fluence
rows.sort()
for lbl, snr_cut in [('All bursts (SNR>=0)', 0.0), ('Bright bursts (SNR>=15)', 15.0), ('Very bright (SNR>=30)', 30.0)]:
    ts = [r[0] for r in rows if r[1] >= snr_cut]
    # split into sessions gap>1800s and merge sub-bursts <1s
    c123=c321=c132=c231=c213=c312=0; npos=nneg=0; gl=[]
    cur = [ts[0]]
    sess = []
    for t in ts[1:]:
        if t - cur[-1] > 1800.0: sess.append(cur); cur=[t]
        else: cur.append(t)
    sess.append(cur)
    for s in sess:
        m = [s[0]]
        for t in s[1:]:
            if t - m[-1] >= 1.0: m.append(t)
        if len(m) < 4: continue
        g = np.diff(m); gl.append(g)
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
        d = np.diff(g); npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt; n3 = c123+c321+c132+c231+c213+c312
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    print(f'{lbl:30s} | N={len(ts):4d} n3={n3:4d} | chi2={chi2:6.2f} zm={zm:+5.2f} sinc={sinc:+.4f}')
# Published WaitingTime.txt directly
wt = []
with open('/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_wait.txt') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith('#'): continue
        wt.append(float(line))
decomp_and_motif('FAST published WaitingTime.txt (raw)', wt, rng)
decomp_and_motif('FAST published WaitingTime.txt (>=1s)', [w for w in wt if w >= 1.0], rng)