
import numpy as np, pandas as pd
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
from scipy.stats import norm, rankdata
rng=np.random.default_rng(63)
m=(Y>=1990); m2=(Y>=2016)
obs_h=np.mean([recs(jit(X),1) for _ in range(20)],0); obs_l=np.mean([recs(jit(X),-1) for _ in range(20)],0)
T=trend_seas(31); R=A-T; sd=R.std(0)
# Gaussianized copula: per-column rank -> normal score scaled to column sd (keeps within-year dependence and per-day sd)
G=np.empty_like(R)
for j in range(365): G[:,j]=norm.ppf((rankdata(R[:,j])-0.5)/N)*sd[j]
G=G-G.mean(0)
print('check Gaussianized col sd ratio', np.median(G.std(0)/sd))
def run(name,gen,K=300):
    H=[];L=[];H2=[];L2=[]
    for k in range(K):
        Xs=jit(clim+T+gen()); h=recs(Xs,1); l=recs(Xs,-1)
        H.append(h[m].sum());L.append(l[m].sum());H2.append(h[m2].sum());L2.append(l[m2].sum())
    H,L,H2,L2=map(np.array,(H,L,H2,L2))
    print('%-34s 1990-25 hi %.1f±%.1f (P>=%.1f: %.2f) lo %.1f±%.1f | 2016-25 hi %.1f±%.1f lo %.1f±%.1f'%(name,H.mean(),H.std(),obs_h[m].sum(),(H>=obs_h[m].sum()).mean(),L.mean(),L.std(),H2.mean(),H2.std(),L2.mean(),L2.std()))
    return H.mean()
print('obs hi %.1f lo %.1f'%(obs_h[m].sum(),obs_l[m].sum()))
run('A empirical, permuted', lambda: R[rng.permutation(N)])
run('B empirical, bootstrap years', lambda: R[rng.integers(0,N,N)])
run('C Gaussianized copula, permuted', lambda: G[rng.permutation(N)])
run('D iid Gaussian per day (no corr)', lambda: rng.standard_normal(R.shape)*sd)
# E: empirical marginals, independent across days (permute each column separately)
def colperm():
    Z=np.empty_like(R)
    for j in range(365): Z[:,j]=R[rng.permutation(N),j]
    return Z
run('E empirical, cols permuted indep', colperm, K=150)
# F: empirical residuals but Gaussian ranks reversed? -> standardized residual pooled by season, sampled with replacement (smooth tail beyond sample max?)

