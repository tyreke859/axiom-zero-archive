
import numpy as np, pandas as pd
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
from scipy.stats import norm, genpareto
rng=np.random.default_rng(631)
m=(Y>=1990); m2=(Y>=2016)
obs_h=np.mean([recs(jit(X),1) for _ in range(20)],0); obs_l=np.mean([recs(jit(X),-1) for _ in range(20)],0)
T=trend_seas(31); R=A-T; sd=R.std(0); Zs=R/sd
# tail check: mean over days of top-k standardized order stats vs Gaussian expectation for n=254
srt=np.sort(Zs,0)
gq=norm.ppf((np.arange(1,N+1)-0.375)/(N+0.25))
for k in [1,2,3,5,10]:
    print('rank %2d from top: empirical mean %.2f (DJF %.2f JJA %.2f) | Gaussian %.2f ; bottom: emp %.2f gauss %.2f'%(k,srt[-k].mean(),srt[-k][np.isin(mon,[12,1,2])].mean(),srt[-k][np.isin(mon,[6,7,8])].mean(),gq[-k],srt[k-1].mean(),gq[k-1]))
for s,ms in seas.items():
    z=Zs[:,np.isin(mon,ms)]
    for sign,lab in [(1,'upper'),(-1,'lower')]:
        v=(sign*z).ravel(); u=np.quantile(v,0.95); ex=v[v>u]-u
        c,loc,sc=genpareto.fit(ex,floc=0)
        # gaussian reference: same procedure on gaussian sample of same size
        g=rng.standard_normal(v.size); ug=np.quantile(g,0.95); cg,_,_=genpareto.fit(g[g>ug]-ug,floc=0)
        print(s,lab,'GPD shape xi %.3f (gaussian-sample same procedure %.3f), n_exc %d'%(c,cg,ex.size))
# block bootstrap uncertainty for xi, JJA upper and DJF upper: resample years
for s,ms in [('DJF',[12,1,2]),('JJA',[6,7,8])]:
    xs=[]
    for b in range(100):
        z=Zs[rng.integers(0,N,N)][:,np.isin(mon,ms)].ravel(); u=np.quantile(z,0.95); xs.append(genpareto.fit(z[z>u]-u,floc=0)[0])
    print(s,'upper xi year-bootstrap 2.5-97.5%%: %.3f %.3f'%tuple(np.percentile(xs,[2.5,97.5])))

