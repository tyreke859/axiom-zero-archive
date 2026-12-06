# Compare observed consecutive-prime gap counts on (X0, X1] with:
#  (A) Cramer-with-parity model, (B) ORW99 eq (2-8): C(d) * int exp(-2d/log t)/log^2 t,
#  (C) ORW99 eq (2-6) full inclusion-exclusion over Hardy-Littlewood k-tuple constants (eq 2-2, 2-7).
# gap = 2d. Data from sieve_gaps.py (gaps_1e+09.json). Usage: hl_compare.py X0exp X1exp DMAX
import json, sys, itertools, math
import numpy as np, mpmath as mp
X0 = 10**int(sys.argv[1]) if len(sys.argv) > 1 else 10**6
X1 = 10**int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
DMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 15
D = json.load(open("gaps_1e+09.json"))
h1 = np.array(D["checkpoints"][str(X1)][0]); h0 = np.array(D["checkpoints"][str(X0)][0])
obs = h1 - h0
# primes for constants
Q = 10**7
s = np.ones(Q + 1, bool); s[:2] = False
for i in range(2, int(Q**.5) + 1):
    if s[i]: s[i*i::i] = False
P = np.nonzero(s)[0]; P = P[P > 2].astype(float)
# tail product T[n][d] = prod_{q>d, q<=Q} (1-n/q)/(1-1/q)^n  (requires q>n; for q<=d computed explicitly)
logt = {}
def tail(n, d):
    key = (n, d)
    if key not in logt:
        q = P[P > d]
        logt[key] = float(np.sum(np.log1p(-n / q) - n * np.log1p(-1 / q)))
    return logt[key]
small_primes = [int(q) for q in P[P <= 2 * DMAX + 2]]
def C(shifts, d):
    # shifts: tuple of m's (gap 2m) including 0 and d. k = len(shifts)-1
    n = len(shifts); k = n - 1
    lg = k * math.log(2) + tail(n, d)
    for q in small_primes:
        if q > d: break
        w = len({m % q for m in shifts})
        if w == q: return 0.0
        lg += math.log1p(-w / q) - n * math.log1p(-1 / q)
    return math.exp(lg)
mp.mp.dps = 30
def I(j):  # int_{X0}^{X1} dt / log^j t
    return float(mp.quad(lambda t: 1 / mp.log(t)**j, [X0, 10**7, X1] if X0 < 10**7 < X1 else [X0, X1]))
Ij = {j: I(j) for j in range(2, DMAX + 3)}
C2 = C((0, 1), 1) / 2  # twin constant check
print(f"twin prime constant C2 = {C2:.10f} (literature 0.6601618158)")
print(f"interval ({X0:.0e}, {X1:.0e}];  sqrt(X1) = {X1**.5:.0f}")
print(" 2d      obs     cramerP   ORW2-8     HLfull   (HLfull-obs)  obs/HLfull")
rows = []
for d in range(1, DMAX + 1):
    # (A) Cramer with parity: odd-only random model, density 2/log t
    A = float(mp.quad(lambda t: 2 / mp.log(t)**2 * (1 - 2 / mp.log(t))**(d - 1), [X0, X1]))
    Cd = C((0, d), d)
    B = Cd * float(mp.quad(lambda t: mp.exp(-2 * d / mp.log(t)) / mp.log(t)**2, [X0, X1]))
    full = 0.0
    for r in range(0, d):  # r interior points
        Ak = 0.0
        for sub in itertools.combinations(range(1, d), r):
            Ak += C((0,) + sub + (d,), d)
        k = r + 1
        full += (-1)**(k + 1) * Ak * Ij[k + 1]
    o = int(obs[2 * d])
    rows.append((2 * d, o, A, B, full))
    print(f"{2*d:3d} {o:9d} {A:10.0f} {B:10.0f} {full:10.0f} {full-o:+10.0f}   {o/full:.5f}")
json.dump(rows, open(f"hl_compare_{X0:.0e}_{X1:.0e}.json", "w"))
