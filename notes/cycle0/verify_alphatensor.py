"""Cycle 0: independently check AlphaTensor's published 4x4x4 rank-47 factorization (mod 2) and test it over Z.
Data: github.com/google-deepmind/alphatensor/algorithms/factorizations_f2.npz (downloaded to data/)."""
import numpy as np
f = np.load("data/factorizations_f2.npz", allow_pickle=True)
print("keys sample:", list(f.keys())[:8], "...", len(f.keys()), "total")
def mm_tensor(n, m, p):
    # T[a,b,c]: a indexes A (n x m), b indexes B (m x p), c indexes C (n x p) ; C_ik = sum_j A_ij B_jk
    T = np.zeros((n*m, m*p, n*p), dtype=np.int64)
    for i in range(n):
        for j in range(m):
            for k in range(p):
                T[i*m+j, j*p+k, i*p+k] = 1
    return T
u, v, w = f["4,4,4"]
u, v, w = (np.asarray(x, dtype=np.int64) for x in (u, v, w))
R = u.shape[1]
recon = np.einsum("ir,jr,kr->ijk", u, v, w)
T = mm_tensor(4, 4, 4)
# AlphaTensor convention may store C transposed; try both
Tt = T.reshape(16, 16, 4, 4).transpose(0, 1, 3, 2).reshape(16, 16, 16)
for name, TT in [("C", T), ("C^T", Tt)]:
    print(f"rank={R} | target {name}: exact over Z? {np.array_equal(recon, TT)} | mod 2? {np.array_equal(recon % 2, TT % 2)} | #entries wrong over Z: {(recon != TT).sum()}")
print("coefficient values used:", sorted(set(np.unique(u)) | set(np.unique(v)) | set(np.unique(w))))
