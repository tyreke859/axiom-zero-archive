import sys, numpy as np
from collections import Counter, defaultdict
exec(open('cache.py').read().split("mode=sys.argv[1]")[0])
def cvs(seq, lo, hi):
    pos=defaultdict(list)
    for i,x in enumerate(seq): pos[x].append(i)
    out=[]
    for x,p in pos.items():
        if lo<=len(p)<=hi:
            g=np.diff(p); out.append(g.std()/g.mean())
    return np.array(out)
def q3(a): return np.round(np.percentile(a,[10,50,90]),2).tolist()+[len(a)]
for tname,fn,auth in targets:
    w=load(fn); N=len(w); c=Counter(w); words=list(c); p=np.array([c[x] for x in words],float); p/=p.sum()
    print('==',tname)
    sh=list(w); np.random.default_rng(5).shuffle(sh)
    rng=np.random.default_rng(7); base=rng.choice(len(words),size=N,p=p).tolist()
    seqs={'REAL':w,'SHUF':sh}
    for q,W in [(0.2,500),(0.3,500)]:
        rng=np.random.default_rng(int(q*10)); seqs[f'cache q={q} W={W}']=cache(base,q,W,rng)
    for band in [(10,30),(30,100),(100,1000),(1000,10**7)]:
        print(' band',band, '  '.join(f"{k}: p10/50/90={q3(cvs(s,*band))}" for k,s in seqs.items()))
