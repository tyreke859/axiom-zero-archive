# H10.1: are per-gap standardized HL residuals correlated between (near-)disjoint ranges?
import json, math, numpy as np, itertools
def load(fn, key=None):
    rows = json.load(open(fn))
    return {g: (o-e)/math.sqrt(o) for g, o, e, *rest in rows if o > 15}
sets = {"(1e8,1e9]": load("../cycle5/tos_full_8_9.json"), "(1e7,1e8]": load("../cycle5/tos_full_7_8.json"),
        "(1e12,1.1e12]": load("w12.txt.hl.json"), "(1e15,+1e11]": load("w15.txt.hl.json"), "(1e9,4e18] TOS": load("tos_9_4e18.txt.hl.json")}
rng = np.random.default_rng(1)
for a, b in itertools.combinations(sets, 2):
    G = sorted(set(sets[a]) & set(sets[b])); x = np.array([sets[a][g] for g in G]); y = np.array([sets[b][g] for g in G])
    r = np.corrcoef(x, y)[0, 1]
    null = np.array([np.corrcoef(x, rng.permutation(y))[0, 1] for _ in range(20000)])
    print(f"{a:16s} vs {b:16s} n={len(G):3d} r={r:+.3f}  perm p(|r|>=)={np.mean(abs(null)>=abs(r)):.3f}")
