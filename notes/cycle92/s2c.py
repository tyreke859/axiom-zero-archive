
import numpy as np, pandas as pd
from scipy.stats import binomtest, chisquare
exec(open('s1c.py').read().split('rng=np.random')[0])
# post-hoc: lag-shape statistic R = (obs/exp at 0-1 d)/(obs/exp at 3-7 d), season-block bootstrap of observed+expected per season
rng=np.random.default_rng(9202)
def per_season(Y,NB=300):
    o=np.array([cnt(na,ep,[y],{y:y}) for y in Y])
    e=np.zeros((len(Y),3))
    for i,y in enumerate(Y):
        others=Y[Y!=y]
        e[i]=np.mean([cnt(na,ep,[y],{y:yy}) for yy in others],axis=0)
    return o,e
for lab,(y0,y1) in [('pre',(1966,1987)),('post',(1988,2025))]:
    Y=np.arange(y0,y1+1); o,e=per_season(Y)
    R=lambda idx:(o[idx,0].sum()/e[idx,0].sum())/(o[idx,2].sum()/e[idx,2].sum())
    bs=np.array([R(rng.integers(0,len(Y),len(Y))) for _ in range(4000)])
    print(lab,'R=%.2f'%R(np.arange(len(Y))),'95%% [%.2f, %.2f]'%tuple(np.percentile(bs,[2.5,97.5])),'P(R>=1)=%.3f'%np.mean(bs>=1),flush=True)
    globals()['bs_'+lab]=bs
d=bs_post-bs_pre; print('post-pre diff 95%% [%.2f, %.2f], P(diff>=0)=%.3f'%(*np.percentile(d,[2.5,97.5]),np.mean(d>=0)))
