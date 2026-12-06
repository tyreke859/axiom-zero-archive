"""Follow-up to gc_grow3/3b: is the SGC-founder effect just 'founders spread across the property range'?
Founders = one amino acid drawn from each quartile (5 aa each) of the SIMILARITY property, quartiles assigned to
columns U,C,A,G in random order, placed in a random block of that column. Growth column-wise (ADJ13), T=0 and 0.3.
Compare with gc_grow3.out rows (random founders; SGC founders). n=3000, seed 11."""
import numpy as np
from gc_grow3 import *
def grow_q(D,T,rng,prop):
    order=np.argsort([prop[a] for a in AAS]); quart=[list(order[5*i:5*i+5]) for i in range(4)]
    rng.shuffle(quart)
    perm=-np.ones(20,int); free=list(range(20))
    for col,q in zip('UCAG',quart):
        cand=[b for b in range(20) if col in blk_cols[b] and perm[b]<0]
        b=cand[rng.integers(len(cand))]; a=int(q[rng.integers(5)]); perm[b]=a; free.remove(a)
    while (perm<0).any():
        edges=[(p,q) for p in range(20) if perm[p]>=0 for q in ADJ13[p] if perm[q]<0]
        p,q=edges[rng.integers(len(edges))]
        d=D[perm[p],free]
        w=(d==d.min()).astype(float) if T==0 else np.exp(-(d-d.min())/T)
        perm[q]=free.pop(rng.choice(len(free),p=w/w.sum()))
    return perm
rng=np.random.default_rng(11); n=3000
vKD=np.array([KD[a] for a in AAS])
nat={(s,w):ms(Cm,v) for s,v in [('PR',vPR),('KD',vKD)] for w,Cm in [('u',C0),('w',CW)]}
nulls={(s,w):np.sort(null_sample(Cm,P_,500_000,rng)) for s,P_ in [('PR',PR),('KD',KD)] for w,Cm in [('u',C0),('w',CW)]}
for sim,prop in [('PR',PR),('KD',KD)]:
    D=dist_fn(sim)
    for T in [0.3,0.0]:
        P=np.array([grow_q(D,T,rng,prop) for _ in range(n)])
        out=[]
        for s,v in [('PR',vPR),('KD',vKD)]:
            for w,Cm in [('u',C0),('w',CW)]:
                sc=ms(Cm,v[P]); pct=np.searchsorted(nulls[(s,w)],sc)/len(nulls[(s,w)])
                out.append(f"{s}{w}: medpct={np.median(pct):.1e} >=SGC={(sc<=nat[(s,w)]).mean():.3f}")
        print(f"founders=quartile sim={sim} T={T}: "+' | '.join(out),flush=True)
