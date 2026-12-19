#!/usr/bin/env python3
"""Post-hoc diagnostic checks for LS-1 (conditional frameshift), LS-2 (higher-harmonic exact eigenvalue), LS-3 (within-200km quake A_gap)."""
import sys, math, glob, csv, numpy as np
from datetime import datetime
sys.path.insert(0, '/workspace/axiom-zero/notes/cycle2')
from gc_ms import codons, code, PR, AAS, pair_matrix, W_FH

print("=== DIAG 1 (LS-1): Is SGC +/-1 frameshift optimality independent of single-base optimality? ===")
bases = 'UCAG'
sense_codons = [c for c in codons if code[c] != '*']
aa_to_idx = {a: i for i, a in enumerate(AAS)}
vPR = np.array([PR[a] for a in AAS], dtype=float)
C0 = pair_matrix()
CW = pair_matrix(W_FH)
F_both = np.zeros((20, 20), dtype=float)
for c in sense_codons:
    bi = aa_to_idx[code[c]]
    for b in bases:
        for c2 in (c[1:] + b, b + c[:2]):
            if code[c2] != '*':
                F_both[bi, aa_to_idx[code[c2]]] += 1.0

D2 = (vPR[:, None] - vPR[None, :])**2
sgc_c0 = np.sum(C0 * D2) / np.sum(C0)
sgc_fs = np.sum(F_both * D2) / np.sum(F_both)
rng = np.random.default_rng(122)
N = 200000
perms = np.array([rng.permutation(20) for _ in range(N)])
sc_c0 = np.empty(N); sc_fs = np.empty(N)
for s in range(0, N, 5000):
    P = perms[s:s+5000]
    D2p = D2[P[:, :, None], P[:, None, :]]
    sc_c0[s:s+5000] = np.sum(C0[None] * D2p, axis=(1,2)) / np.sum(C0)
    sc_fs[s:s+5000] = np.sum(F_both[None] * D2p, axis=(1,2)) / np.sum(F_both)
r_c0_fs = np.corrcoef(sc_c0, sc_fs)[0, 1]
# Condition on top 1% best single-base codes (sc_c0 <= percentile 1%)
top1 = sc_c0 <= np.percentile(sc_c0, 1.0)
p_cond = (sc_fs[top1] <= sgc_fs).mean()
# Also check exact linear regression residual of sc_fs on sc_c0
slope, ic = np.polyfit(sc_c0, sc_fs, 1)
resid_sgc = sgc_fs - (slope * sgc_c0 + ic)
resid_null = sc_fs - (slope * sc_c0 + ic)
print(f"  corr(single-base MSE, +/-1 frameshift MSE) across 200k codes = {r_c0_fs:+.4f}")
print(f"  Among top 1% single-base codes (n={top1.sum()}): mean FS={sc_fs[top1].mean():.3f}, SGC FS={sgc_fs:.3f}, p_cond={p_cond:.4f}")
print(f"  Linear residual of FS on single-base: SGC={resid_sgc:+.3f} (z={resid_sgc/resid_null.std():+.2f}, p={(resid_null<=resid_sgc).mean():.4f})")

print("\n=== DIAG 2 (LS-2): Exact transfer-operator eigenvalue across 1st, 2nd, 3rd harmonics ===")
def exact_eig(p, a, q_up, k):
    L = math.log(a) / math.log(p)
    mu = (1 - q_up) * (-1.0) + q_up * (L - 1.0)
    var_dx = (1 - q_up) * (-1.0 - mu)**2 + q_up * (L - 1.0 - mu)**2
    vb = var_dx / (abs(mu)**3 * L**2)
    dk_s = k * L - round(k * L)
    c_th = 2 * math.pi**2 * dk_s**2 * vb
    lam = complex(-c_th, -2 * math.pi * dk_s * (q_up / abs(mu)))
    for _ in range(30):
        e1 = np.exp(-lam)
        e2 = np.exp((L - 1.0) * lam + 2j * math.pi * dk_s)
        F = (1 - q_up) * e1 + q_up * e2 - 1.0
        dF = -(1 - q_up) * e1 + q_up * (L - 1.0) * e2
        lam -= F / dF
    return c_th, -lam.real, (-lam.real)/c_th

for name, p, a, q, ks in [
    ("5-adic (6n+r)/5", 5, 6, 4/5, [53, 106, 159, 256]),
    ("2-adic (3n+-1)/2", 2, 3, 1/2, [53, 106, 159, 306]),
    ("3-adic (4n+-1)/3", 3, 4, 2/3, [42, 84, 126, 527]),
]:
    c1_ex = exact_eig(p, a, q, ks[0])[1]
    print(f"  {name}:")
    for k in ks:
        ct, ce, rat = exact_eig(p, a, q, k)
        print(f"    k={k:3d}: c_th={ct:.5f}, c_exact={ce:.5f}, c_ex/c_th={rat:.4f}, c_ex/c_ex(k1)={ce/c1_ex:.3f}")

print("\n=== DIAG 3 (LS-3): Global earthquakes A_gap on SAME-REGION (<=200 km) consecutive pairs ===")
eq_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv"))
eqs = []
for ef in eq_files:
    with open(ef) as f:
        for row in csv.DictReader(f):
            try:
                m = float(row['mag'])
                if m < 5.0: continue
                t = datetime.fromisoformat(row['time'].replace('Z', '+00:00')).timestamp() / 86400.0
                eqs.append((t, float(row['latitude']), float(row['longitude']), m))
            except: pass
eqs.sort(key=lambda x: x[0])
# Bin into 2x2 deg spatial cells and compute A_gap within each cell (cells with >=30 events)
cells = {}
for t, la, lo, m in eqs:
    key = (int(math.floor(la / 2.0)), int(math.floor(lo / 2.0)))
    cells.setdefault(key, []).append(t)
n_gt, n_tot = 0, 0
for key, ts in cells.items():
    if len(ts) < 30: continue
    gaps = np.diff(ts)
    g1, g2 = gaps[:-1], gaps[1:]
    neq = g1 != g2
    n_gt += (g2[neq] > g1[neq]).sum()
    n_tot += neq.sum()
ag_loc = n_gt / n_tot - 0.5
se_loc = 0.5 / math.sqrt(n_tot)
print(f"  Within 2x2 deg spatial cells (M>=5.0, N_pairs={n_tot}): A_gap = {ag_loc:+.5f} +/- {se_loc:.5f} (z={ag_loc/se_loc:+.2f})")
