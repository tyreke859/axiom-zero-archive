# Use Oliveira e Silva / Herzog Hardy-Littlewood constants A(g,k) (t1.txt, sweet.ua.pt/tos/gaps/t1.txt.gz)
# to compute the full inclusion-exclusion estimate of N(x;g) on (X0,X1] and compare to my sieve counts.
# Also cross-check A(g,k) against my own constants (hl_compare.py C()) for g<=30.
import json, math, sys, mpmath as mp, numpy as np
mp.mp.dps = 50
A = {}
for l in open("t1.txt"):
    if l.startswith("#") or l.startswith("---") or not l.strip() or l.strip().startswith("g "): continue
    g, k, T, a = l.split(); A.setdefault(int(g), {})[int(k)] = mp.mpf(a)
print("gaps covered:", min(A), "..", max(A), " max k:", max(max(v) for v in A.values()))
X0, X1 = mp.mpf(10)**int(sys.argv[1]), mp.mpf(10)**int(sys.argv[2])
D = json.load(open("gaps_1e+09.json"))
obs = np.array(D["checkpoints"][str(10**int(sys.argv[2]))][0]) - np.array(D["checkpoints"][str(10**int(sys.argv[1]))][0])
Icache = {}
def I(j):
    if j not in Icache: Icache[j] = mp.quad(lambda t: 1/mp.log(t)**j, [X0, mp.sqrt(X0*X1), X1])
    return Icache[j]
C2 = 0.6601618158
def Cd(d):
    c = 2*C2; m = d; q = 3
    while m > 1 and q <= d:
        if m % q == 0:
            c *= (q-1)/(q-2)
            while m % q == 0: m //= q
        q += 2
    return c
print("  g      obs       HLfull     resid   resid/LIL   obs/ORW2-8")
out = []
for g in sorted(A):
    est = mp.mpf(0)
    for k, a in A[g].items():  # k primes in tuple -> integrand 1/log^k t, sign (-1)^k
        est += (-1)**k * a * I(k)
    o = int(obs[g]); e = float(est)
    lil = math.sqrt(2*o*math.log(math.log(o))) if o > 15 else float('nan')
    B = Cd(g//2) * float(mp.quad(lambda t: mp.exp(-g/mp.log(t))/mp.log(t)**2, [X0, X1]))
    out.append((g, o, e, B))
    if g <= 40 or g % 30 == 0 or g in (50, 70, 90, 110, 130, 150, 170, 190, 200, 212):
        print(f"{g:3d} {o:9d} {e:12.1f} {o-e:+9.1f}  {(o-e)/lil if lil==lil else float('nan'):+7.2f}   {o/B:.3f}")
json.dump(out, open(f"tos_full_{sys.argv[1]}_{sys.argv[2]}.json", "w"))
res = [(g, o, e) for g, o, e, B in out if o > 15]
z = [(o-e)/math.sqrt(2*o*math.log(math.log(o))) for g, o, e in res]
print(f"gaps with obs>15: {len(res)}; max |resid|/LIL = {max(map(abs,z)):.2f}; n(|.|>1) = {sum(abs(x)>1 for x in z)}")
zp = [(o-e)/math.sqrt(o) for g, o, e in res]
print(f"resid/sqrt(obs): mean {np.mean(zp):+.2f}, sd {np.std(zp):.2f}, n={len(zp)}")
tot_o = sum(o for g,o,e,B in out); tot_e = sum(e for g,o,e,B in out)
print("sum over g<=", max(A), ": obs", tot_o, " HLfull", round(tot_e,1))
