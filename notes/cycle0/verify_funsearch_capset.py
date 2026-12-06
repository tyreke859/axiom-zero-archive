"""Cycle 0: rerun FunSearch's published priority function (google-deepmind/funsearch cap_set.ipynb) and verify the
cap-set property with an INDEPENDENT checker (x+y+z=0 mod 3 for distinct x,y,z <=> z = -(x+y) mod 3)."""
import json, itertools, numpy as np, time
nb = json.load(open("data/funsearch_cap_set.ipynb"))
cells = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
ns = {}
exec(cells[0], ns)                     # skeleton: solve(), evaluate()
exec(cells[2].split("cap_set_n8 = solve(8)")[0], ns)   # discovered priority()
t = time.time(); cap = ns["solve"](8); print("size", len(cap), f"({time.time()-t:.1f}s)")
# independent check: no three distinct points on a line  <=> for all pairs x!=y, third point -(x+y) not in set
S = {tuple(v) for v in cap}; assert len(S) == len(cap)
bad = 0
L = list(S)
for i in range(len(L)):
    for j in range(i + 1, len(L)):
        z = tuple((-a - b) % 3 for a, b in zip(L[i], L[j]))
        if z in S: bad += 1
print("lines found:", bad, "=> valid cap set" if bad == 0 else "=> INVALID")
# structure peek: weight (number of nonzero coords) distribution
w = np.bincount((cap != 0).sum(1), minlength=9); print("Hamming-weight distribution:", w.tolist())
