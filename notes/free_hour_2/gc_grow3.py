"""Variant C: isolate the two ingredients that Massey 2015 (Life 5:1301, PMC4500140, OA) states for his '213' simulation:
 (1) founders fixed to the SGC: 'initial assignment of V, A, D and G to the 2nd codon position nucleotide T, C, A and G,
     respectively, which reflects the SGC'; (2) similarity measured with the same matrix later used to score EM.
Here: column-wise growth (gc_grow2.grow_cols logic), founders either RANDOM or SGC (V,A,D,G placed in their own SGC blocks),
similarity property in {PR, KD, HW, MW, aaRS subclass}, scored with Haig-Hurst MS on PR and on KD (unweighted + FH98-weighted).
aaRS subclass distance: 0 same subclass, 1 same class, 2 other class. Subclasses (encyclopedia.pub/entry/7860 Table 1;
K taken as class IIb, G as IIa, A as IIc): Ia C I L M V | Ib R Q E | Ic W Y | IIa G H P S T | IIb N D K | IIc A F.
Run: ../../.venv/bin/python gc_grow3.py [ncodes]"""
import sys, numpy as np
from gc_grow import *
from gc_grow2 import ADJ13, blk_cols
SUB={**{a:'Ia' for a in 'CILMV'},**{a:'Ib' for a in 'RQE'},**{a:'Ic' for a in 'WY'},
     **{a:'IIa' for a in 'GHPST'},**{a:'IIb' for a in 'NDK'},**{a:'IIc' for a in 'AF'}}
assert sorted(SUB)==AAS
def dist_fn(sim):
    if sim=='aaRS':
        s=[SUB[a] for a in AAS]
        D=np.array([[0 if s[i]==s[j] else (1 if s[i][:-1]==s[j][:-1] else 2) for j in range(20)] for i in range(20)],float)
    else:
        zs=z(PROPS[sim]); D=np.abs(zs[:,None]-zs[None,:])
    return D
FOUND={'U':'V','C':'A','A':'D','G':'G'}
def grow(D,T,rng,founders):
    perm=-np.ones(20,int); free=list(range(20))
    for col in 'UCAG':
        if founders=='SGC':
            a=AAS.index(FOUND[col]); b=a     # block index == aa index in the SGC (AAS ordering)
            perm[b]=a; free.remove(a)
        else:
            cand=[b for b in range(20) if col in blk_cols[b] and perm[b]<0]
            b=cand[rng.integers(len(cand))]; perm[b]=free.pop(rng.integers(len(free)))
    while (perm<0).any():
        edges=[(p,q) for p in range(20) if perm[p]>=0 for q in ADJ13[p] if perm[q]<0]
        p,q=edges[rng.integers(len(edges))]
        d=D[perm[p],free]
        w=(d==d.min()).astype(float) if T==0 else np.exp(-(d-d.min())/T)
        perm[q]=free.pop(rng.choice(len(free),p=w/w.sum()))
    return perm
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3000
    rng=np.random.default_rng(99)
    vKD=np.array([KD[a] for a in AAS])
    nat={(s,w):ms(Cm,v) for s,v in [('PR',vPR),('KD',vKD)] for w,Cm in [('u',C0),('w',CW)]}
    nulls={(s,w):np.sort(null_sample(Cm,P_,500_000,rng)) for s,P_ in [('PR',PR),('KD',KD)] for w,Cm in [('u',C0),('w',CW)]}
    print('SGC null p (500k):',{k:float(np.searchsorted(nulls[k],nat[k])/len(nulls[k])) for k in nat})
    for founders in ['random','SGC']:
        for sim in ['PR','KD','HW','MW','aaRS']:
            D=dist_fn(sim)
            for T in [0.3,0.0]:
                P=np.array([grow(D,T,rng,founders) for _ in range(n)])
                out=[]
                for s,v in [('PR',vPR),('KD',vKD)]:
                    for w,Cm in [('u',C0),('w',CW)]:
                        sc=ms(Cm,v[P]); pct=np.searchsorted(nulls[(s,w)],sc)/len(nulls[(s,w)])
                        out.append(f"{s}{w}: medpct={np.median(pct):.1e} >=SGC={(sc<=nat[(s,w)]).mean():.3f}")
                print(f"founders={founders:6s} sim={sim:4s} T={T}: "+' | '.join(out),flush=True)
