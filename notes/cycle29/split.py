# Cycle 29 (T13 / H13.3, H13.4). Stopword split + two-component model.
# H13.3: remove closed-class (stopword) tokens; does the content-word curve get shallower (~ -0.8, like S2)?
# H13.4: keep stopword tokens exactly as in the text (identity + position); fill content slots with
#        Simon reuse over content tokens only, new content words at the text's own content-novelty slots.
#        Compare full-sequence stats with real.
import re, sys, numpy as np
from collections import Counter
def load(fn):
    t = open(fn, encoding='utf-8', errors='ignore').read()
    a = t.find('*** START'); b = t.find('*** END')
    return re.findall(r"[a-z]+", t[t.find('\n', a)+1:b].lower())
def stats(seq, label):
    c = Counter(seq); f = np.array(sorted(c.values(), reverse=True), float)
    N = f.sum(); V = len(f); r = np.arange(1, V+1)
    def slope(lo, hi):
        hi = min(hi, V); s = slice(lo-1, hi)
        return np.polyfit(np.log(r[s]), np.log(f[s]), 1)[0]
    out = dict(N=int(N), V=V, hapax=(f==1).sum()/V, s1=slope(10,1000), s2=slope(100,V//10), top=f[0]/N, f1000=f[999]/N*1e4)
    print(f"{label:40s} N={out['N']:7d} V={V:6d} hapax={out['hapax']:.3f} s10-1000={out['s1']:.3f} s100-V/10={out['s2']:.3f} top={out['top']:.4f} f1000/1e4={out['f1000']:.2f}")
    return out
def simon_fill(n, newflags, rng):
    toks = np.empty(n, np.int64); nxt = 0; u = rng.random(n)
    for i in range(n):
        if i == 0 or newflags[i]: toks[i] = nxt; nxt += 1
        else: toks[i] = toks[int(u[i]*i)]
    return toks
lists = {'nltk198': set(open('stopwords/english').read().split()), 'sklearn318': set(open('skl_english').read().split())}
seed = int(sys.argv[1]); files = sys.argv[2:]
for fn in files:
    w = load(fn); print("==", fn); stats(w, "real full")
    for name, SW in lists.items():
        rng = np.random.default_rng(seed)
        isf = np.array([x in SW for x in w])
        cont = [x for x, s in zip(w, isf) if not s]
        print(f"  [{name}] stopword token share={isf.mean():.3f}, stop types present={len(set(x for x in w if x in SW))}")
        stats(cont, f"  real content-only ({name})")
        seen=set(); new=np.zeros(len(cont),bool)
        for i,x in enumerate(cont):
            if x not in seen: new[i]=True; seen.add(x)
        sc = simon_fill(len(cont), new, rng)
        stats(sc.tolist(), f"  S2b on content slots ({name})")
        # two-component: splice
        full = []; j = 0
        for x, s in zip(w, isf):
            if s: full.append(x)
            else: full.append('#%d' % sc[j]); j += 1
        stats(full, f"  TWO-COMP full ({name})")
