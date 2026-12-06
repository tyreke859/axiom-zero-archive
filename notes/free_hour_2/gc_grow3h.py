"""H8.7 refined: random founders (one random aa in a random block of each column), column-wise greedy growth (T=0),
PR-similarity and KD-similarity. Record which column received the most hydrophobic founder (lowest PR) and the most
polar founder (highest PR); tabulate success rate (FH-weighted PR MS <= SGC) by that pair. n=20000 per sim, seed 41."""
import numpy as np, collections
from gc_grow3 import *
def grow_rec(D,rng):
    perm=-np.ones(20,int); free=list(range(20)); fcol={}
    for col in 'UCAG':
        cand=[b for b in range(20) if col in blk_cols[b] and perm[b]<0]
        b=cand[rng.integers(len(cand))]; a=free.pop(rng.integers(len(free))); perm[b]=a; fcol[col]=a
    while (perm<0).any():
        edges=[(p,q) for p in range(20) if perm[p]>=0 for q in ADJ13[p] if perm[q]<0]
        p,q=edges[rng.integers(len(edges))]
        d=D[perm[p],free]; w=(d==d.min()).astype(float)
        perm[q]=free.pop(rng.choice(len(free),p=w/w.sum()))
    return perm,fcol
rng=np.random.default_rng(41); n=20000
nat=ms(CW,vPR)
for sim in ['PR','KD']:
    D=dist_fn(sim); res=[grow_rec(D,rng) for _ in range(n)]
    P=np.array([r[0] for r in res]); ok=ms(CW,vPR[P])<=nat
    tab=collections.defaultdict(lambda:[0,0])
    for (perm,fc),k in zip(res,ok):
        lo=min(fc,key=lambda c:PR[AAS[fc[c]]]); hi=max(fc,key=lambda c:PR[AAS[fc[c]]])
        tab[(lo,hi)][0]+=k; tab[(lo,hi)][1]+=1
    print(f"sim={sim}: overall success {ok.mean():.4f} (n={n})")
    print(' (col of most hydrophobic founder, col of most polar founder): success rate (count)')
    for key,(s,t) in sorted(tab.items(),key=lambda kv:-kv[1][0]/kv[1][1]):
        print(f"  {key}: {s/t:.4f} ({s}/{t})")
