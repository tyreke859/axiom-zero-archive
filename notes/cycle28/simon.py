# Cycle 28 (T13 / H13.1): Simon (1955) rich-get-richer model vs real English texts.
# Model S1: constant innovation rate a = V/N of the text (Simon 1955).
# Model S2: time-varying innovation rate a(n) = dV_real/dn taken from the text's own Heaps curve
#           (so V(n) matches the real text at every n by construction; Zanette-Montemurro-like).
# Model S3: S2 but reuse is by uniform choice of a previous TOKEN (=Simon) -- same as S2; kept as S2.
# Stats as in cycle27/zipf.py.
import re, sys, numpy as np
from collections import Counter
sys.path.insert(0, '../cycle27')
def load(fn):
    t = open(fn, encoding='utf-8', errors='ignore').read()
    a = t.find('*** START'); b = t.find('*** END')
    t = t[t.find('\n', a)+1:b].lower()
    return re.findall(r"[a-z]+", t)
def stats(seq, label):
    c = Counter(seq); f = np.array(sorted(c.values(), reverse=True), float)
    N = f.sum(); V = len(f); r = np.arange(1, V+1)
    hapax = (f == 1).sum()/V; dis = (f == 2).sum()/V
    def slope(lo, hi):
        hi = min(hi, V); s = slice(lo-1, hi)
        return np.polyfit(np.log(r[s]), np.log(f[s]), 1)[0]
    top = f[:3]/N
    print(f"{label:34s} V={V:6d} hapax={hapax:.3f} dis={dis:.3f} s10-1000={slope(10,1000):.3f} s100-V/10={slope(100,V//10):.3f} top3={np.round(top,4)} f1000/N*1e4={f[999]/N*1e4:.2f}")
    return f
def heaps(seq, pts):
    seen=set(); out=[]; j=0
    for i,w in enumerate(seq,1):
        seen.add(w)
        if j<len(pts) and i==pts[j]: out.append(len(seen)); j+=1
    return np.array(out)
def simon(N, newflags, rng):
    # newflags[i] True -> new word at step i; else copy a uniformly random previous token
    toks = np.empty(N, np.int64); nxt = 0
    u = rng.random(N)
    for i in range(N):
        if i == 0 or newflags[i]:
            toks[i] = nxt; nxt += 1
        else:
            toks[i] = toks[int(u[i]*i)]
    return toks
for fn in sys.argv[1:]:
    rng = np.random.default_rng(28)
    w = load(fn); N = len(w)
    stats(w, fn)
    # real novelty indicators
    seen=set(); isnew=np.zeros(N,bool)
    for i,x in enumerate(w):
        if x not in seen: isnew[i]=True; seen.add(x)
    V = isnew.sum(); a = V/N
    pts = [N//64, N//16, N//4, N]
    hr = heaps(w, pts)
    # S1 constant rate
    s1 = simon(N, rng.random(N) < a, rng)
    stats(s1, f"  S1 Simon const a={a:.4f}")
    # S2: real time-varying novelty, smoothed: a(n) from running mean of isnew in windows of 2000
    k = 2000; cs = np.concatenate([[0], np.cumsum(isnew)])
    idx = np.arange(N); lo = np.maximum(0, idx-k//2); hi = np.minimum(N, idx+k//2)
    an = (cs[hi]-cs[lo])/(hi-lo)
    s2 = simon(N, rng.random(N) < an, rng)
    stats(s2, "  S2 Simon a(n) from text")
    # S2b: exact real novelty positions (the text's own new-word positions)
    s2b = simon(N, isnew, rng)
    stats(s2b, "  S2b Simon, real new-word slots")
    print("  Heaps V at N/64,N/16,N/4,N  real:", hr.tolist(), " S1:", heaps(s1.tolist(), pts).tolist(), " S2:", heaps(s2.tolist(), pts).tolist())
    b_real = np.polyfit(np.log(pts), np.log(hr), 1)[0]
    print(f"  Heaps exponent real={b_real:.3f}; Simon theory: hapax/V=1/(2-a)={1/(2-a):.3f}, rank slope -(1-a)={-(1-a):.3f}")
