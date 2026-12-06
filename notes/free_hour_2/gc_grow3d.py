"""Which part of the SGC-founder information matters? Founder set {V,A,D,G}:
 (a) 'set-shuffled': the four assigned to columns in random order, random block in column;
 (b) 'col-kept': V->U, A->C, D->A, G->G column as in SGC but random block within the column;
 (c) 'exact': SGC blocks (as gc_grow3 founders=SGC). Growth column-wise, T=0. n=3000, seed 13."""
import numpy as np
from gc_grow3 import *
def grow_f(D,rng,mode):
    perm=-np.ones(20,int); free=list(range(20))
    fs=list('VADG')
    if mode=='set-shuffled': rng.shuffle(fs)
    for col,f in zip('UCAG',fs):
        a=AAS.index(f)
        if mode=='exact': b=a
        else:
            cand=[b for b in range(20) if col in blk_cols[b] and perm[b]<0]; b=cand[rng.integers(len(cand))]
        perm[b]=a; free.remove(a)
    while (perm<0).any():
        edges=[(p,q) for p in range(20) if perm[p]>=0 for q in ADJ13[p] if perm[q]<0]
        p,q=edges[rng.integers(len(edges))]
        d=D[perm[p],free]; w=(d==d.min()).astype(float)
        perm[q]=free.pop(rng.choice(len(free),p=w/w.sum()))
    return perm
rng=np.random.default_rng(13); n=3000
vKD=np.array([KD[a] for a in AAS])
nat={(s,w):ms(Cm,v) for s,v in [('PR',vPR),('KD',vKD)] for w,Cm in [('u',C0),('w',CW)]}
nulls={(s,w):np.sort(null_sample(Cm,P_,500_000,rng)) for s,P_ in [('PR',PR),('KD',KD)] for w,Cm in [('u',C0),('w',CW)]}
for sim in ['PR','KD']:
    D=dist_fn(sim)
    for mode in ['set-shuffled','col-kept','exact']:
        P=np.array([grow_f(D,rng,mode) for _ in range(n)])
        out=[]
        for s,v in [('PR',vPR),('KD',vKD)]:
            for w,Cm in [('u',C0),('w',CW)]:
                sc=ms(Cm,v[P]); pct=np.searchsorted(nulls[(s,w)],sc)/len(nulls[(s,w)])
                out.append(f"{s}{w}: medpct={np.median(pct):.1e} >=SGC={(sc<=nat[(s,w)]).mean():.3f}")
        print(f"sim={sim} founders={mode:12s} T=0: "+' | '.join(out),flush=True)
