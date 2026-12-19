#!/usr/bin/env python3
"""LS-1 (T08 x T13 — H45.1): Frequency-weighted genetic code error channel & +/-1 frameshift optimality."""
import sys, math, numpy as np
sys.path.insert(0, '/workspace/axiom-zero/notes/cycle2')
from gc_ms import codons, code, PR, KD, AAS, pair_matrix, ms, W_FH

# UniProtKB/Swiss-Prot standard universal amino acid composition (%)
# Source: UniProtKB/Swiss-Prot Release statistics (standard 20 AA proteome frequencies, sum = 100.00%)
SWISSPROT_FREQ = {
    'A': 8.25, 'R': 5.52, 'N': 4.06, 'D': 5.46, 'C': 1.38,
    'Q': 3.93, 'E': 6.71, 'G': 7.07, 'H': 2.27, 'I': 5.90,
    'L': 9.64, 'K': 5.79, 'M': 2.41, 'F': 3.86, 'P': 4.75,
    'S': 6.66, 'T': 5.36, 'W': 1.10, 'Y': 2.92, 'V': 6.85,
}
assert abs(sum(SWISSPROT_FREQ.values()) - 100.0) < 0.2

# Build sense-codon list & block index (0..19)
sense_codons = [c for c in codons if code[c] != '*']
aa_to_idx = {a: i for i, a in enumerate(AAS)}
codon_block = np.array([aa_to_idx[code[c]] for c in sense_codons], dtype=int)
block_deg = np.bincount(codon_block, minlength=20).astype(float)
vPR = np.array([PR[a] for a in AAS], dtype=float)
vFreq = np.array([SWISSPROT_FREQ[a] / 100.0 for a in AAS], dtype=float)
vFreq /= vFreq.sum()

# Check correlation between block degeneracy and Swiss-Prot AA frequency
r_deg_freq = np.corrcoef(block_deg, vFreq)[0, 1]
print(f"Sense codons: {len(sense_codons)}, corr(degeneracy, Swiss-Prot freq) = {r_deg_freq:.4f}")

# Build 20x20 transition matrix T_unif[i,j] (sum over sense codons c in block i, single-base neighbors c' in block j)
# and per-codon normalized matrix M_per_codon[i,j] = T_unif[i,j] / block_deg[i]
# Under codon weights w_c = f(block_i) / block_deg[i], the weighted MSE is:
#   sum_{i,j} (f_i / block_deg[i]) * T_unif[i,j] * (PR[aa(i)] - PR[aa(j)])^2  /  sum_{i,j} (f_i / block_deg[i]) * T_unif[i,j]
# WAIT: for a random block-preserving code perm (where block i gets amino acid perm[i]),
# there are TWO distinct frequency-weighting models:
#   Model A (Fixed-Block-Freq): block i keeps weight proportional to its degeneracy (uniform codon weight, standard T08)
#   Model B (AA-Identity Freq): codon in block i gets weight f[perm[i]] / block_deg[i] — i.e., the proteome frequency
#     follows the AMINO ACID identity (a protein still needs 9.66% Leu, 1.08% Trp, regardless of which block encodes it!).
#   Model C (Fixed-SGC-Block Freq): block i keeps SGC's empirical block frequency f[i] / block_deg[i] even for random codes.
# Note: Model B is the biologically exact one (a cell's proteome needs fixed AA composition, and we ask how well
#   each genetic code buffers mutations given that AA composition!). We compute BOTH Model B and Model C!

bases = 'UCAG'
def build_T(use_fh=False):
    T = np.zeros((20, 20), dtype=float)
    for c in sense_codons:
        bi = aa_to_idx[code[c]]
        for pos in range(3):
            for b in bases:
                if b == c[pos]: continue
                c2 = c[:pos] + b + c[pos+1:]
                if code[c2] == '*': continue
                bj = aa_to_idx[code[c2]]
                w = W_FH(c, c2, pos) if use_fh else 1.0
                T[bi, bj] += w
    return T

# Check W_FH signature in gc_ms
import inspect
print("W_FH type:", type(W_FH))
# Reuse pair_matrix directly from gc_ms!
C0 = pair_matrix()       # unweighted 20x20 transition count matrix
CW = pair_matrix(W_FH)   # Freeland-Hurst weighted 20x20 transition matrix

def score_code(C, prop_vec, row_weights=None):
    # prop_vec[i] = property of block i; row_weights[i] = weight per codon in block i (default 1.0 -> uniform codon weight)
    if row_weights is None:
        W = C
    else:
        # C[i,j] is sum over codons in block i, so dividing by block_deg[i] gives per-codon average, then * f_i
        W = C * (row_weights / block_deg)[:, None]
    diff2 = (prop_vec[:, None] - prop_vec[None, :])**2
    return np.sum(W * diff2) / np.sum(W)

# SGC scores
sgc_u = score_code(C0, vPR, None)
sgc_f = score_code(C0, vPR, vFreq)
sgc_fh_u = score_code(CW, vPR, None)
sgc_fh_f = score_code(CW, vPR, vFreq)

rng = np.random.default_rng(122)
N_NULL = 100000
perms = np.array([rng.permutation(20) for _ in range(N_NULL)])

# Vectorized evaluation over 100,000 random block-preserving codes
def eval_null(C, mode):
    # C is 20x20. For each perm, prop_b = vPR[perm], freq_b = vFreq[perm]
    # Precompute D2[a,b] = (vPR[a] - vPR[b])^2
    D2 = (vPR[:, None] - vPR[None, :])**2
    out = np.empty(N_NULL, dtype=float)
    # Batch by 5000 for memory
    for s in range(0, N_NULL, 5000):
        P = perms[s:s+5000]  # (B, 20)
        # D2_p[b, i, j] = D2[P[b,i], P[b,j]]
        D2_p = D2[P[:, :, None], P[:, None, :]]
        if mode == 'unif':
            W = C[None, :, :]
            out[s:s+5000] = np.sum(W * D2_p, axis=(1,2)) / np.sum(C)
        elif mode == 'aa_freq':
            # Model B: frequency follows AA identity: row_w[b, i] = vFreq[P[b, i]] / block_deg[i]
            rw = vFreq[P] / block_deg[None, :]  # (B, 20)
            W = C[None, :, :] * rw[:, :, None]
            out[s:s+5000] = np.sum(W * D2_p, axis=(1,2)) / np.sum(W, axis=(1,2))
        elif mode == 'block_freq':
            # Model C: frequency stays on SGC block i
            rw = vFreq / block_deg
            W = C * rw[:, None]
            out[s:s+5000] = np.sum(W[None, :, :] * D2_p, axis=(1,2)) / np.sum(W)
    return out

for label, C, su, sf in [("Unweighted transitions (Haig-Hurst)", C0, sgc_u, sgc_f),
                         ("FH98-weighted transitions", CW, sgc_fh_u, sgc_fh_f)]:
    nu = eval_null(C, 'unif')
    nf_B = eval_null(C, 'aa_freq')
    nf_C = eval_null(C, 'block_freq')
    zu = (su - nu.mean()) / nu.std()
    zf_B = (sf - nf_B.mean()) / nf_B.std()
    zf_C = (sf - nf_C.mean()) / nf_C.std()
    pu = (nu <= su).mean()
    pf_B = (nf_B <= sf).mean()
    pf_C = (nf_C <= sf).mean()
    print(f"\n=== {label} ===")
    print(f"  Uniform codon weight:  SGC={su:.4f}, null={nu.mean():.4f}+/-{nu.std():.4f}, z={zu:.3f}, p={pu:.6f} ({int((nu<=su).sum())}/{N_NULL})")
    print(f"  Model B (AA-id freq):  SGC={sf:.4f}, null={nf_B.mean():.4f}+/-{nf_B.std():.4f}, z={zf_B:.3f}, p={pf_B:.6f} ({int((nf_B<=sf).sum())}/{N_NULL}) | dz={zf_B - zu:+.3f}")
    print(f"  Model C (Block freq):  SGC={sf:.4f}, null={nf_C.mean():.4f}+/-{nf_C.std():.4f}, z={zf_C:.3f}, p={pf_C:.6f} ({int((nf_C<=sf).sum())}/{N_NULL}) | dz={zf_C - zu:+.3f}")

# P1b: Decisive AA-frequency permutation test (holding SGC fixed, permute the 20 AA frequencies across the 20 AAs, N=10,000)
# Wait: for each permuted frequency vector f_pi, compute SGC's score s(f_pi) AND its z-score z(f_pi) against block-preserving codes?
# First compute exact SGC score s(f_pi) for 10,000 permutations of vFreq!
# Note: for fixed SGC, s(f_pi) = sum_i f_pi[i] * E_i / sum_i f_pi[i] * N_i, where E_i = sum_j (C[i,j]/deg_i)*(PR_i-PR_j)^2, N_i = sum_j C[i,j]/deg_i.
# WAIT: also compute z(f_pi) under Model B (using 2,000 fixed random codes per f_pi, or exact mean/std) so we test P1b literally!
print("\n=== P1b: AA-Frequency Permutation Test (holding SGC fixed, N_perm = 10,000) ===")
for label, C in [("Unweighted (Haig-Hurst)", C0), ("FH98-weighted", CW)]:
    D2 = (vPR[:, None] - vPR[None, :])**2
    E_i = np.sum((C / block_deg[:, None]) * D2, axis=1)  # per-codon squared error sum for block i
    N_i = np.sum(C / block_deg[:, None], axis=1)         # per-codon sense-neighbor count for block i
    # Per-codon MSE for each amino acid i:
    mse_i = E_i / N_i
    r_mse_freq = np.corrcoef(mse_i, vFreq)[0, 1]
    s_obs = np.sum(vFreq * E_i) / np.sum(vFreq * N_i)
    f_perms = np.array([rng.permutation(vFreq) for _ in range(10000)])
    s_null = (f_perms @ E_i) / (f_perms @ N_i)
    p_raw = (s_null <= s_obs).mean()
    z_raw = (s_obs - s_null.mean()) / s_null.std()
    # Also compute z_freq(f_pi) relative to 2,000 random block codes (Model B) for 1,000 frequency permutations
    P2k = perms[:2000]
    D2_p = D2[P2k[:, :, None], P2k[:, None, :]]  # (2000, 20, 20)
    C_deg = C / block_deg[:, None]               # (20, 20)
    # For code p in P2k, block i has AA P2k[p, i]. Its contribution to numerator is sum_j C_deg[i,j]*D2_p[p,i,j]
    code_E = np.sum(C_deg[None, :, :] * D2_p, axis=2)  # (2000, 20) indexed by block i
    code_N = np.sum(C_deg, axis=1)                     # (20,)
    # For a frequency vector f (indexed by AA), block i gets f[P2k[p, i]]!
    z_obs_2k = (s_obs - (np.sum(vFreq[P2k] * code_E, axis=1) / np.sum(vFreq[P2k] * code_N[None, :], axis=1)).mean()) / (np.sum(vFreq[P2k] * code_E, axis=1) / np.sum(vFreq[P2k] * code_N[None, :], axis=1)).std()
    z_perms = np.empty(1000, dtype=float)
    for idx in range(1000):
        fp = f_perms[idx]
        sp = (fp @ E_i) / (fp @ N_i)
        sc = np.sum(fp[P2k] * code_E, axis=1) / np.sum(fp[P2k] * code_N[None, :], axis=1)
        z_perms[idx] = (sp - sc.mean()) / sc.std()
    p_z = (z_perms <= z_obs_2k).mean()
    print(f"  {label}:")
    print(f"    corr(AA per-codon MSE, Swiss-Prot freq) = {r_mse_freq:+.4f}")
    print(f"    Raw SGC MSE: obs={s_obs:.4f}, freq-perm mean={s_null.mean():.4f}+/-{s_null.std():.4f}, z={z_raw:+.3f}, p={p_raw:.5f}")
    print(f"    Model-B z_freq: obs={z_obs_2k:.3f}, freq-perm mean={z_perms.mean():.3f}+/-{z_perms.std():.3f}, p_perm={p_z:.4f}")

# P1c: +/-1 Frameshift polar-requirement MSE!
# When codon c = b1 b2 b3 shifts +1, new codon is b2 b3 b4 (uniform over b4 in UCAG).
# When codon c = b1 b2 b3 shifts -1, new codon is b0 b1 b2 (uniform over b0 in UCAG).
# Build 20x20 frameshift transition matrix F_fs[bi, bj] over all sense->sense +/-1 shifts!
F_plus = np.zeros((20, 20), dtype=float)
F_minus = np.zeros((20, 20), dtype=float)
for c in sense_codons:
    bi = aa_to_idx[code[c]]
    for b in bases:
        cp = c[1:] + b
        if code[cp] != '*':
            F_plus[bi, aa_to_idx[code[cp]]] += 1.0
        cm = b + c[:2]
        if code[cm] != '*':
            F_minus[bi, aa_to_idx[code[cm]]] += 1.0
F_both = F_plus + F_minus

print("\n=== P1c: +/-1 Frameshift Polar-Requirement MSE (100,000 random block codes) ===")
for label, Fm in [("+1 frameshift", F_plus), ("-1 frameshift", F_minus), ("+/-1 combined", F_both)]:
    su = score_code(Fm, vPR, None)
    sf = score_code(Fm, vPR, vFreq)
    nu = eval_null(Fm, 'unif')
    nf = eval_null(Fm, 'aa_freq')
    zu = (su - nu.mean()) / nu.std()
    zf = (sf - nf.mean()) / nf.std()
    print(f"  {label:15s}: unif SGC={su:.4f} (null={nu.mean():.4f}, z={zu:+.3f}, p={(nu<=su).mean():.5f}) | freq SGC={sf:.4f} (z={zf:+.3f}, p={(nf<=sf).mean():.5f})")
