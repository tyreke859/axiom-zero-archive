import numpy as np, pandas as pd
N='/workspace/axiom-zero/notes/'
na=pd.read_csv(N+'cycle92/na_gen.csv'); ep=pd.read_csv(N+'cycle92/ep_gen.csv'); ep=ep[ep.lon>-140]
cells=[(0,1),(1,3),(3,7),(7,14)]
def cnt(A,B,years,mp,lonmax=None):
    # signed lag: s = t_EP - t_NA ; 'after' s>0
    c=np.zeros((2,len(cells)))
    for y in years:
        a=A[A.yr==y]
        if lonmax is not None: a=a[a.lon<=lonmax]
        b=B[B.yr==mp[y]]
        if len(a)==0 or len(b)==0: continue
        s=(b.d.values[None,:]+np.round((y-mp[y])*365.2422*4)/4)-a.d.values[:,None]
        for k,(lo,hi) in enumerate(cells):
            c[0,k]+=np.sum((s>=lo)&(s<hi)&(s>0)) if lo>0 else np.sum((s>0)&(s<hi))
            c[1,k]+=np.sum((-s>=lo)&(-s<hi)&(s<0)) if lo>0 else np.sum((s<0)&(-s<hi))
    return c
rng=np.random.default_rng(9303)
for lab,(y0,y1),lm in [('post 1988-2025 all NA',(1988,2025),None),('post NA west of 75W',(1988,2025),-75),('pre 1966-1987 all NA',(1966,1987),None)]:
    Y=np.arange(y0,y1+1); obs=cnt(na,ep,Y,{y:y for y in Y},lm)
    sims=np.array([cnt(na,ep,Y,{y:rng.choice(Y[Y!=y]) for y in Y},lm) for _ in range(2000)])
    m=sims.mean(0); r=obs/m
    for i,o in enumerate(['EP after NA','EP before NA']):
        print(lab,o,'  '.join(f'{lo}-{hi}d {obs[i,k]:.0f}/{m[i,k]:.1f}={r[i,k]:.2f} P<={np.mean(sims[:,i,k]<=obs[i,k]):.3f} P>={np.mean(sims[:,i,k]>=obs[i,k]):.3f}' for k,(lo,hi) in enumerate(cells)))
    d=r[0,2]-r[1,2]; dsim=sims[:,0,2]/m[0,2]-sims[:,1,2]/m[1,2]
    print(lab,'3-7d after-minus-before',round(d,3),'null sd',round(dsim.std(),3),'P(null>=d)',round(np.mean(dsim>=d),3),flush=True)
