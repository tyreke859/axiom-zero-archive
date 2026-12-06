"""Variant B of gc_grow.py: column-wise ('2-1-3'-like) growth.
Same block space and scoring as gc_grow.py. Difference: 4 founders, one random amino acid in a random block of each
second-position column (U,C,A,G); afterwards a child block may only be grown from a parent block it touches by a
FIRST- or THIRD-position change (so the child inherits the parent's second base). This mimics the idea (Massey 2006/2008
'213 model', abstract only) that second-position identity was fixed first and later expansion happened within columns.
The founders carry no information from the SGC. Ser (UCN+AGY) belongs to both the C and G columns.
Run: ../../.venv/bin/python gc_grow2.py [ncodes]"""
import sys, numpy as np
from gc_grow import *
# adjacency through position-1 or position-3 changes only
C13=pair_matrix(positions=(0,2))
ADJ13=[[j for j in range(20) if j!=i and (C13[i,j]>0 or C13[j,i]>0)] for i in range(20)]
blk_cols=[sorted({c[1] for c in codons if code[c]==a}) for a in AAS]   # second bases of each SGC block
def grow_cols(zs,T,rng):
    perm=-np.ones(20,int); free=list(range(20))
    for col in 'UCAG':
        cand=[b for b in range(20) if col in blk_cols[b] and perm[b]<0]
        b=cand[rng.integers(len(cand))]; perm[b]=free.pop(rng.integers(len(free)))
    while (perm<0).any():
        edges=[(p,q) for p in range(20) if perm[p]>=0 for q in ADJ13[p] if perm[q]<0]
        p,q=edges[rng.integers(len(edges))]
        d=np.abs(zs[free]-zs[perm[p]])
        if T==np.inf: w=np.ones(len(free))
        elif T==0: w=(d==d.min()).astype(float)
        else: w=np.exp(-(d-d.min())/T)
        perm[q]=free.pop(rng.choice(len(free),p=w/w.sum()))
    return perm
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3000
    rng=np.random.default_rng(7)
    assert all(len(a)>0 for a in ADJ13)
    nat_u=ms(C0,vPR); nat_w=ms(CW,vPR)
    nullu=np.sort(null_sample(C0,PR,1_000_000,rng)); nullw=np.sort(null_sample(CW,PR,1_000_000,rng))
    for sim in ['PR','KD','HW','MW']:
        zs=z(PROPS[sim])
        for T in [np.inf,0.3,0.0]:
            if T==np.inf and sim!='PR': continue
            P=np.array([grow_cols(zs,T,rng) for _ in range(n)])
            su=ms(C0,vPR[P]); sw=ms(CW,vPR[P])
            pu=np.searchsorted(nullu,su)/len(nullu); pw=np.searchsorted(nullw,sw)/len(nullw)
            print(f"[cols] sim={sim} T={T:<4}: unw mean={su.mean():.3f} med pct={np.median(pu):.2e} frac<=SGC={(su<=nat_u).mean():.4f} | "
                  f"FHw mean={sw.mean():.3f} med pct={np.median(pw):.2e} frac<=SGC={(sw<=nat_w).mean():.4f} top1e-3={(pw<=1e-3).mean():.3f} best={sw.min():.3f}",flush=True)
