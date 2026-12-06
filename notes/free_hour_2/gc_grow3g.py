"""H8.7 check: all 24 placements of founders {V,A,D,G} on columns U,C,A,G (column-wise greedy growth T=0, founder in a
random block of its column). n=1000 per row, seed 31. Prints fraction >= SGC on PR-w and KD-u for PR- and KD-similarity."""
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
rng=np.random.default_rng(31); n=1000
vKD=np.array([KD[a] for a in AAS])
natPRw=ms(CW,vPR); natKDu=ms(C0,vKD)
rows=[]
for perm4 in itertools.permutations('VADG'):
    asg=dict(zip('UCAG',perm4)); r=[''.join(perm4)]
    for sim in ['PR','KD']:
        D=dist_fn(sim); P=np.array([grow_assign(D,rng,asg) for _ in range(n)])
        r+= [(ms(CW,vPR[P])<=natPRw).mean(), (ms(C0,vKD[P])<=natKDu).mean()]
    rows.append(r)
rows.sort(key=lambda r:-r[1])
print('founders(U,C,A,G) | PRsim:PRw PRsim:KDu | KDsim:PRw KDsim:KDu')
for r in rows: print(f"{r[0]} | {r[1]:.3f} {r[2]:.3f} | {r[3]:.3f} {r[4]:.3f}"+('  <- SGC' if r[0]=='VADG' else ''))
