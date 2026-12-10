import numpy as np
from s1 import *
rng=np.random.default_rng(9603)
# post hoc: LS2 in 1988-2025, and time-only pair deficit split by distance (within-season permutation)
def pairs(a,y0,y1,T=3,B=2000):
    S=[a[a[:,0]==y] for y in range(y0,y1+1)]; S=[s for s in S if len(s)>=2]
    D=[hav(s[:,2][:,None],s[:,3][:,None],s[:,2][None,:],s[:,3][None,:]) for s in S]; iu=[np.triu_indices(len(s),1) for s in S]
    def st(P):
        r=np.zeros(3)
        for s,d,(i,j),p in zip(S,D,iu,P):
            c=np.abs(s[p,1][i]-s[p,1][j])<T; dd=d[i,j]
            r+= [np.sum(c&(dd<1500)),np.sum(c&(dd>=1500)),np.sum(c)]
        return r
    o=st([np.arange(len(s)) for s in S]); sims=np.array([st([rng.permutation(len(s)) for s in S]) for _ in range(B)]); m=sims.mean(0)
    return ' '.join(f'{k} {o[q]:.0f}/{m[q]:.1f}={o[q]/m[q]:.2f} P<={np.mean(sims[:,q]<=o[q]):.3f}' for q,k in enumerate(('<1500km','>=1500km','all')))
for B,lab in ((NA,'NA'),(EP,'EP')):
    a=arr(gen(B,'G0'))
    if lab=='EP': a=a[a[:,3]>-140]
    for y0,y1 in ((1966,2025),(1988,2025),(1966,1987)):
        print(lab,y0,y1,'|dt|<3d',pairs(a,y0,y1),flush=True)
