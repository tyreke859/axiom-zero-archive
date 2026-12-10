import numpy as np
from s1 import *
rng=np.random.default_rng(9604)
# post hoc robustness of LS2: nonparametric climatology null (draw each season's n genesis days-of-year from the pooled other-year days), by era
for B,lab in ((NA,'NA'),(EP,'EP')):
    a=arr(gen(B,'G0'))
    if lab=='EP': a=a[a[:,3]>-140]
    a=a[(a[:,0]>=1966)&(a[:,0]<=2025)]
    doy=np.array([a[i,1]-(np.datetime64(f'{int(a[i,0])}-01-01')-np.datetime64('1900-01-01')).astype(int) for i in range(len(a))])
    for y0,y1 in ((1966,2025),(1988,2025),(1966,1987)):
        Ys=[y for y in np.unique(a[:,0]) if y0<=y<=y1]
        def stats(groups):
            G=[];short=0;npair=0
            for v in groups:
                v=np.sort(v); n=len(v)
                if n>=2: d=np.diff(v); G.extend(d); short+=np.sum(d<2)
            G=np.array(G); return G.std()/G.mean(), short, np.median(G)
        obs=stats([doy[a[:,0]==y] for y in Ys])
        sims=np.array([stats([rng.choice(doy[a[:,0]!=y],np.sum(a[:,0]==y),replace=False) for y in Ys]) for _ in range(2000)])
        print(f'{lab} {y0}-{y1} raw-day gaps: CV obs {obs[0]:.3f} null {sims[:,0].mean():.3f} P<= {np.mean(sims[:,0]<=obs[0]):.4f} | gaps<2d obs {obs[1]} null {sims[:,1].mean():.1f} ratio {obs[1]/sims[:,1].mean():.2f} P<= {np.mean(sims[:,1]<=obs[1]):.4f} | median gap {obs[2]:.2f} vs {np.median(sims[:,2]):.2f}',flush=True)
