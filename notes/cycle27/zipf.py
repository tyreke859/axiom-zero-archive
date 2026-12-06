# Cycle 27 (T13): real-text word rank-frequency vs random typing (Miller 1957 / Li 1992 monkey)
import re, sys, numpy as np
from collections import Counter
rng = np.random.default_rng(27)
def load(fn):
    t = open(fn, encoding='utf-8', errors='ignore').read()
    a = t.find('*** START'); b = t.find('*** END')
    t = t[t.find('\n', a)+1:b].lower()
    return re.findall(r"[a-z]+", t)
def stats(words, label):
    c = Counter(words); f = np.array(sorted(c.values(), reverse=True), float)
    N = f.sum(); V = len(f); r = np.arange(1, V+1)
    hapax = (f == 1).sum()/V
    # OLS slope of log f vs log r over ranks 10..1000 and 100..V/10
    def slope(lo, hi):
        hi = min(hi, V); s = slice(lo-1, hi)
        return np.polyfit(np.log(r[s]), np.log(f[s]), 1)[0]
    # discrete power-law MLE on frequency distribution (frequency-of-frequencies), xmin=1..: Clauset approx
    def mle_freq(xmin):
        x = f[f >= xmin]; return 1 + len(x)/np.sum(np.log(x/(xmin-0.5)))
    top = f[:5]/N
    # max run of tied frequencies among ranks 10..1000 (step structure)
    seg = f[9:1000]; ties = Counter(seg).most_common(1)[0][1]
    print(f"{label:28s} N={int(N):7d} V={V:6d} hapax={hapax:.3f} slope10-1000={slope(10,1000):.3f} slope100-V/10={slope(100,V//10):.3f} "
          f"beta_mle(x>=5)={mle_freq(5):.3f} top5={np.round(top,4)} maxtie(10-1000)={ties}")
    return c, f
def monkey(N, letter_p, p_space, rng):
    # generate N words: length ~ geometric (>=1), letters iid from letter_p
    L = rng.geometric(p_space, size=N)
    letters = np.array(list('abcdefghijklmnopqrstuvwxyz'))
    idx = rng.choice(26, size=L.sum(), p=letter_p)
    s = letters[idx]; out = []; pos = 0
    joined = ''.join(s)
    for l in L:
        out.append(joined[pos:pos+l]); pos += l
    return out
for fn in sys.argv[1:]:
    w = load(fn)
    c, f = stats(w, fn)
    chars = Counter(''.join(w)); tot = sum(chars.values())
    lp = np.array([chars.get(ch, 0) for ch in 'abcdefghijklmnopqrstuvwxyz'], float); lp /= lp.sum()
    meanL = tot/len(w); ps = 1/meanL
    stats(monkey(len(w), lp, ps, rng), f"  monkey(letterfreq,p={ps:.3f})")
    stats(monkey(len(w), np.ones(26)/26, ps, rng), f"  monkey(uniform,p={ps:.3f})")
    alpha_miller = 1 - np.log(1-ps)/np.log(26)
    print(f"  Miller exponent (uniform letters) 1-ln(1-p)/ln26 = {alpha_miller:.3f}; meanL={meanL:.3f}")
    # word length distribution comparison
    Lr = Counter(len(x) for x in w)
    print("  real length dist 1..10:", [round(Lr.get(k,0)/len(w),3) for k in range(1,11)])
    print("  geometric        1..10:", [round(ps*(1-ps)**(k-1),3) for k in range(1,11)])
