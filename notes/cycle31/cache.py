# Cycle 31: H13.7 — intrinsic rates + local cache. Token i: with prob q copy a uniformly chosen token from the previous W tokens; else draw i.i.d. from base rates.
# Base = target's own empirical frequencies (SELF) or leave-author-out lexicon (LEX). Grid over (q, W); 2 seeds.
import sys, numpy as np
sys.path.insert(0,'../cycle30')
from collections import Counter
exec(open('../cycle30/lexicon.py').read().split("L='lex/'")[0])  # reuse load/stats/heaps/birthq/burst
L='../cycle30/lex/'
authors={'dickens':['pg1400','pg98'],'austen':['pg158','pg161']}
lexfiles=['pg1400','pg98','pg158','pg161','pg76','pg74','pg1260','pg145','pg110','pg345','pg35','pg219','pg120','pg2852','pg174','pg599']
targets=[('Moby-Dick','../cycle27/pg2701.txt',None),('Pride&Prejudice','../cycle27/pg1342.txt','austen'),('Frankenstein','../cycle27/pg84.txt',None),('Copperfield','../cycle29/pg766.txt','dickens')]
def cache(base, q, W, rng):
    n=len(base); u=rng.random(n); v=rng.random(n); t=list(base)
    if q==0: return t
    for i in range(1,n):
        if u[i]<q:
            t[i]=t[i-1-int(v[i]*min(W,i))]
    return t
def row(name, seq):
    s=stats(seq); bq=birthq(seq); bu=burst(seq)
    print(f"  {name:22s} V={s['V']:6d} hap={s['hap']:.3f} s1={s['s1']:.3f} s2={s['s2']:.3f} P(hap|bq)={np.round(bq,3).tolist()} gapCVmed={bu[0]:.2f} frac>1.5={bu[1]:.3f}", flush=True)
mode=sys.argv[1]; grid=[(0,0)]+[(q,W) for q in (0.05,0.1,0.2,0.3,0.5) for W in (50,500,5000)]
lexw={k:load(L+k+'.txt') for k in lexfiles} if mode=='LEX' else None
for tname,fn,auth in targets:
    w=load(fn); N=len(w); print(f"== {tname} N={N} base={mode}", flush=True); row('REAL', w)
    if mode=='SELF':
        c=Counter(w)
    else:
        keep=[k for k in lexfiles if not (auth and k in authors[auth])]; c=Counter(); [c.update(lexw[k]) for k in keep]
    words=list(c.keys()); p=np.array(list(c.values()),float); p/=p.sum()
    for q,W in grid:
        for sd in (31,32):
            rng=np.random.default_rng(sd*1000+int(q*100)+W)
            base=rng.choice(len(words), size=N, p=p).tolist()
            row(f"q={q} W={W} s{sd}", cache(base,q,W,rng))
