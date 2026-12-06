# Full Hardy-Littlewood inclusion-exclusion prediction of gap counts on (X0, X1], using
# Oliveira e Silva / Herzog A(g,k) constants (../cycle5/t1.txt), compared with observed counts.
# usage: hl_window.py X0 X1 obsfile   (obsfile: lines "g count", '#' comments)
import sys, math, json, mpmath as mp, numpy as np
mp.mp.dps = 40
A = {}
for l in open("../cycle5/t1.txt"):
    if l.startswith("#") or l.startswith("---") or not l.strip() or l.strip().startswith("g "): continue
    g, k, T, a = l.split(); A.setdefault(int(g), {})[int(k)] = mp.mpf(a)
X0, X1 = mp.mpf(sys.argv[1]), mp.mpf(sys.argv[2])
obs = {int(a): int(b) for a, b in (l.split()[:2] for l in open(sys.argv[3]) if l.strip() and not l.startswith("#"))}
pts = [X0] + [X0 * (X1/X0)**(i/8) for i in range(1, 8)] + [X1]
I = {}
def Ik(k):
    if k not in I: I[k] = mp.quad(lambda t: 1/mp.log(t)**k, pts)
    return I[k]
rows = []
for g in sorted(A):
    e = float(sum((-1)**k * a * Ik(k) for k, a in A[g].items()))
    o = obs.get(g, 0); rows.append((g, o, e))
res = [(g, o, e) for g, o, e in rows if o > 15]
zp = np.array([(o-e)/math.sqrt(o) for g, o, e in res])
print(f"window ({sys.argv[1]}, {sys.argv[2]}]: gaps with obs>15: {len(res)}")
print(f"resid/sqrt(obs): mean {zp.mean():+.3f}, sd {zp.std():.3f}, max|z| {abs(zp).max():.2f}, n(|z|>2) {int((abs(zp)>2).sum())}, n(|z|>3) {int((abs(zp)>3).sum())}")
to = sum(o for g,o,e in rows); te = sum(e for g,o,e in rows)
print(f"sum g<=212: obs {to}  HL {te:.1f}  diff {to-te:+.1f}  (diff/sqrt {((to-te)/math.sqrt(to)):+.2f})")
for g, o, e in rows:
    if g <= 30 or g in (36,42,48,60,72,90,120,150,180,210):
        print(f"{g:4d} {o:16d} {e:20.1f} {o-e:+14.1f} {(o-e)/math.sqrt(o) if o else float('nan'):+7.2f} rel {(o-e)/o if o else float('nan'):+.2e}")
json.dump(rows, open(sys.argv[3] + ".hl.json", "w"))
