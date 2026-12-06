"""Control for gc_grow3: SGC founders (V,A,D,G in own blocks) + column-wise growth with UNIFORM choice (T=inf),
i.e. founder effect alone without any similarity rule. Also random founders T=inf as second control. n=3000."""
import numpy as np
from gc_grow3 import *
rng=np.random.default_rng(7); n=3000
vKD=np.array([KD[a] for a in AAS])
nat={(s,w):ms(Cm,v) for s,v in [('PR',vPR),('KD',vKD)] for w,Cm in [('u',C0),('w',CW)]}
nulls={(s,w):np.sort(null_sample(Cm,P_,500_000,rng)) for s,P_ in [('PR',PR),('KD',KD)] for w,Cm in [('u',C0),('w',CW)]}
D=dist_fn('PR')
for founders in ['random','SGC']:
    P=np.array([grow(D,np.inf,rng,founders) for _ in range(n)])
    out=[]
    for s,v in [('PR',vPR),('KD',vKD)]:
        for w,Cm in [('u',C0),('w',CW)]:
            sc=ms(Cm,v[P]); pct=np.searchsorted(nulls[(s,w)],sc)/len(nulls[(s,w)])
            out.append(f"{s}{w}: medpct={np.median(pct):.1e} >=SGC={(sc<=nat[(s,w)]).mean():.4f}")
    print(f"founders={founders:6s} T=inf: "+' | '.join(out),flush=True)
