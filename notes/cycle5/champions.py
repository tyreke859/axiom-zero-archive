# Check ORW99 statement: jumping champion is 6 for x in [563, 1e8] except x=941 (tie with 4). Exact, every prime x.
import numpy as np
N = 10**8
s = np.ones(N + 1, bool); s[:2] = False
for i in range(2, int(N**.5) + 1):
    if s[i]: s[i*i::i] = False
p = np.nonzero(s)[0]; g = np.diff(p)  # gap ending at p[1:]
G = list(range(1, 62))
C = np.zeros((len(G), len(g)), np.int32)
for j, d in enumerate(G): C[j] = np.cumsum(g == d)
x = p[1:]
mx = C.max(axis=0)
i6 = G.index(6)
champ6_only = (C[i6] == mx) & ((C == mx).sum(axis=0) == 1)
bad = np.nonzero(~champ6_only & (x >= 563))[0]
print("primes x>=563 where 6 is not the unique champion:", [(int(x[b]), [G[j] for j in np.nonzero(C[:, b] == mx[b])[0]]) for b in bad[:20]], "count", len(bad))
first = np.nonzero(champ6_only)[0]
print("first x where 6 is unique champion:", int(x[first[0]]))
# also: max gap observed <=1e8 is", 
print("max gap in range:", int(g.max()), "(need G to cover competitors; counts for g>61 are small)")
