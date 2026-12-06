"""Cycle 0: extract AlphaEvolve's 4x4x4 rank-48 complex decomposition from the official results notebook and verify exactly
(coefficients are multiples of 0.5 and 0.5j, so float check with rounding is exact after scaling)."""
import json, re, numpy as np
nb = json.load(open("data/alphaevolve_math.ipynb"))
src = None
for c in nb["cells"]:
    s = "".join(c["source"])
    if "decomposition_444 = " in s: src = s; break
ns = {"np": np, "array": np.array}
code = src[src.index("decomposition_444 = "):]
# take up to the line that defines it fully: exec cell lines until a statement parses
lines = code.split("\n")
for k in range(1, len(lines) + 1):
    try:
        exec("\n".join(lines[:k]), ns)
        if "decomposition_444" in ns: break
    except SyntaxError: continue
u, v, w = (np.asarray(x) for x in ns["decomposition_444"])
print("shapes", u.shape, v.shape, w.shape)
R = u.shape[1]
T = np.zeros((16, 16, 16))
for i in range(4):
    for j in range(4):
        for k in range(4):
            T[i*4+j, j*4+k, k*4+i] = 1  # AlphaEvolve/AlphaTensor cyclic convention; try alternatives below
recon = np.einsum("ir,jr,kr->ijk", u, v, w)
def chk(TT): return np.max(np.abs(recon - TT))
alts = {}
for name, perm in {"C_ki": lambda i,j,k:(i*4+j, j*4+k, k*4+i), "C_ik": lambda i,j,k:(i*4+j, j*4+k, i*4+k)}.items():
    TT = np.zeros((16,16,16))
    for i in range(4):
        for j in range(4):
            for k in range(4): TT[perm(i,j,k)] = 1
    alts[name] = chk(TT)
print("rank", R, "max abs error vs target conventions:", alts)
vals = set(np.round(np.concatenate([u.ravel(), v.ravel(), w.ravel()]) * 2, 9))
print("distinct coefficients (x2):", sorted(vals, key=lambda z: (z.real, z.imag)))
