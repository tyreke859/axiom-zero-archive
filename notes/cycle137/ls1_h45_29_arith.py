import math, numpy as np
R_EXP = 2.0 * math.log(2.0) - 1.0
with open('/workspace/axiom-zero/notes/cycle137/ls1_arith.bin', 'rb') as f:
    d_cnt = np.fromfile(f, dtype=np.int32, count=1000001)
    n_mz = int(np.fromfile(f, dtype=np.int32, count=1)[0])
    m_zeros = np.fromfile(f, dtype=np.int32, count=n_mz)

def analyze_pos(label, pos, rng):
    g = np.diff(pos).astype(np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp = np.mean([float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))) for gp in (rng.permutation(g) for _ in range(15))])
    dm, do = rp - R_EXP, r_obs - rp
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    d = np.diff(g); npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    print(f'{label:36s} | N={len(pos):6d} | dmarg={dm:+.4f} dord={do:+.4f} | chi2={chi2:6.2f} zm={zm:+5.2f} zp={zp:+5.2f} zt={zt:+5.2f} sinc={sinc:+.4f}')

rng = np.random.default_rng(137)
print('=== LS-1: MULTIPLICATIVE NUMBER THEORY IN 2+1D ===')
idx = np.arange(10000, 1000000)
y = d_cnt[idx].astype(np.float64)
for q, lbl in [(0.98, 'd(n) raw top 2% [1e4,1e6]'), (0.995, 'd(n) raw top 0.5% [1e4,1e6]')]:
    thr = np.quantile(y, q)
    analyze_pos(lbl, idx[y >= thr], rng)
# Detrended d(n) vs ln(n)
x = np.log(idx.astype(np.float64))
sl, ic = np.polyfit(x, y, 1)
yd = y - (sl * x + ic)
for q, lbl in [(0.98, 'd(n) detrend top 2% [1e4,1e6]'), (0.995, 'd(n) detrend top 0.5% [1e4,1e6]')]:
    thr = np.quantile(yd, q)
    analyze_pos(lbl, idx[yd >= thr], rng)
# Odd-only d(n) detrended
idx_o = np.arange(10001, 1000000, 2)
yo = d_cnt[idx_o].astype(np.float64); xo = np.log(idx_o.astype(np.float64))
slo, ico = np.polyfit(xo, yo, 1); ydo = yo - (slo * xo + ico)
analyze_pos('d(n) odd detrend top 2% [1e4,1e6]', idx_o[ydo >= np.quantile(ydo, 0.98)] // 2, rng)
# Mertens M(n) == 0 zero-crossings
analyze_pos('Mertens M(n)==0 [1,1e7]', m_zeros, rng)
analyze_pos('Mertens M(n)==0 [1e4,1e7]', m_zeros[m_zeros >= 10000], rng)
# Also compare to a synthetic 1D symmetric random walk zero-crossings (N=1e7)
rw = np.cumsum(rng.choice([-1, 1], size=10000000))
rwz = np.where(rw == 0)[0] + 1
analyze_pos('1D Random Walk ==0 [1,1e7]', rwz, rng)