"""Ikehara 2023 (Genes 14:375, PMC9957433) says the GNC founder mapping was 'accidentally selected out among the eight ways
and frozen': Val-Asp on one complementary codon pair (GUC/GAC = columns U/A, or GCC/GGC = columns C/G), Ala-Gly on the other.
Test all 8 founder->column assignments under column-wise greedy growth (T=0), founder placed in a random block of its column
(as gc_grow3d 'col-kept'). n=1500 per row, seed 21. Fraction of grown codes as good as or better than the SGC."""
import numpy as np, itertools
from gc_grow3 import *
def grow_assign(D,rng,assign):
    perm=-np.ones(20,int); free=list(range(20))
    for col in 'UCAG':
        a=AAS.index(assign[col]); cand=[b for b in range(20) if col in blk_cols[b] and perm[b]<0]
        b=cand[rng.integers(len(cand))]; perm[b]=a; free.remove(a)
    while (perm<0).any():
        edges=[(p,q) for p in range(20) if perm[p]>=0 for q in ADJ13[p] if perm[q]<0]
        p,q=edges[rng.integers(len(edges))]
        d=D[perm[p],free]; w=(d==d.min()).astype(float)
        perm[q]=free.pop(rng.choice(len(free),p=w/w.sum()))
    return perm
assigns=[]
for vdcols,agcols in [('UA','CG'),('CG','UA')]:
    for vd in itertools.permutations('VD'):
        for ag in itertools.permutations('AG'):
            assigns.append({vdcols[0]:vd[0],vdcols[1]:vd[1],agcols[0]:ag[0],agcols[1]:ag[1]})
assert len(assigns)==8 and {'U':'V','A':'D','C':'A','G':'G'} in assigns
rng=np.random.default_rng(21); n=1500
vKD=np.array([KD[a] for a in AAS])
nat={(s,w):ms(Cm,v) for s,v in [('PR',vPR),('KD',vKD)] for w,Cm in [('u',C0),('w',CW)]}
for sim in ['PR','KD']:
    D=dist_fn(sim)
    for asg in assigns:
        P=np.array([grow_assign(D,rng,asg) for _ in range(n)])
        out=[f"{s}{w}>=SGC={(ms(Cm,v[P])<=nat[(s,w)]).mean():.3f}" for s,v in [('PR',vPR),('KD',vKD)] for w,Cm in [('u',C0),('w',CW)]]
        tag=''.join(asg[c] for c in 'UCAG')+(' <- SGC' if asg=={'U':'V','A':'D','C':'A','G':'G'} else '')
        print(f"sim={sim} founders(U,C,A,G)={tag:12s}: "+' | '.join(out),flush=True)
