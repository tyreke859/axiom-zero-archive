import math, numpy as np
MAXN = 10000001
raw = np.fromfile('/workspace/axiom-zero/notes/cycle137/collatz_1e7.bin', dtype=np.int32)
t_plus  = raw[0*MAXN:1*MAXN]
t_minus = raw[1*MAXN:2*MAXN]

def motif_stats(g):
    g = np.asarray(g, dtype=np.float64); g = g[g > 0]
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    d = np.diff(g); npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return dict(N=len(g)+1, chi2=chi2, zm=zm, zp=zp, zt=zt, sinc=sinc)

print('=== F1-V: FLAT-DENSITY (BLOCK-QUANTILE) DETRENDING ON [1e6, 1e7] ===')
# Take exact top 2% inside each of 90 equal blocks of width 10^5 -> guaranteed flat density!
for label, arr, odd_only in [('3n+1 full block-top2%', t_plus, False), ('3n-1 full block-top2%', t_minus, False),
                             ('3n+1 odd  block-top2%', t_plus, True),  ('3n-1 odd  block-top2%', t_minus, True)]:
    excs = []
    for b in range(10, 100):
        lo, hi = b * 100000, (b + 1) * 100000
        idx = np.arange(lo + (1 if odd_only else 0), hi, 2 if odd_only else 1)
        y = arr[idx]
        thr = np.quantile(y, 0.98)
        excs.append(idx[y >= thr])
    exc = np.concatenate(excs)
    g = np.diff(exc) // (2 if odd_only else 1)
    ms = motif_stats(g)
    cnts, _ = np.histogram(exc, bins=np.linspace(1e6, 1e7, 6))
    print(f'{label:26s} | N={ms["N"]:7d} | chi2={ms["chi2"]:7.2f} zm={ms["zm"]:+6.2f} zp={ms["zp"]:+5.2f} zt={ms["zt"]:+6.2f} sinc={ms["sinc"]:+.4f} | q5={cnts.tolist()}')

print('\n=== F1-V2: 3n+1 vs 3n-1 EXACT COALESCENCE-PAIR & CLUSTER MECHANISM ===')
# Check for odd m in [1e6, 1e7]: how does T(m+2k) correlate with T(m) asymmetrically?
# Actually check 3-point cluster skewness: for each burst of exceedances (gaps <= 10), measure mean position of exceedances relative to burst midpoint!
for label, arr in [('3n+1 odd [1e6,1e7]', t_plus), ('3n-1 odd [1e6,1e7]', t_minus)]:
    idx = np.arange(1000001, 10000000, 2)
    y = arr[idx].astype(np.float64); x = np.log(idx.astype(np.float64))
    sl, ic = np.polyfit(x, y, 1); yd = y - (sl * x + ic)
    exc = idx[yd >= np.quantile(yd, 0.98)] // 2
    g = np.diff(exc)
    # Split into clusters separated by gaps > 20
    cuts = np.where(g > 20)[0] + 1
    clusters = np.split(exc, cuts)
    skews = []
    left_dense = 0; right_dense = 0
    for cl in clusters:
        if len(cl) < 4: continue
        span = cl[-1] - cl[0]
        if span == 0: continue
        # Normalized center of mass in [0,1]: <0.5 means left-dense (sharp onset, decaying right tail!)
        com = (np.mean(cl) - cl[0]) / span
        skews.append(com - 0.5)
        if com < 0.5: left_dense += 1
        elif com > 0.5: right_dense += 1
    skews = np.array(skews)
    z_lr = (left_dense - right_dense) / math.sqrt(left_dense + right_dense)
    print(f'{label}: n_clusters(>=4)={len(skews)} | mean(CoM-0.5)={np.mean(skews):+.4f} | left_dense={left_dense} vs right_dense={right_dense} (z={z_lr:+.2f})')
    # Also check L-RES thinning on odd [1e6, 1e7]
    rng = np.random.default_rng(137)
    for p in [0.5, 0.25, 0.1]:
        sub = exc[rng.random(len(exc)) < p]
        ms = motif_stats(np.diff(sub))
        print(f'  L-RES p={p:4.2f}: N={ms["N"]:6d} chi2={ms["chi2"]:6.2f} zm={ms["zm"]:+6.2f} sinc={ms["sinc"]:+.4f}')