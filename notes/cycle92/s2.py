
import numpy as np, pandas as pd
from scipy.stats import binomtest, chisquare
exec(open('s1.py').read().split('rng=np.random')[0])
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
# LS-1 weekly cycle
G=pd.read_csv('../cycle89/genesis.csv')
G['ts']=pd.Timestamp('1980-01-01')+pd.to_timedelta(G.t,unit='D')
sets={'NHC NA+EP 1988-2025':pd.concat([na[na.yr.between(1988,2025)].t,ep[ep.yr.between(1988,2025)].t]),
 'JTWC WP usa 1981-2025':G[(G['def']=='usa')&(G.basin=='WP')&G.season.between(1981,2025)].ts,
 'JTWC SH usa 1981-2025':G[(G['def']=='usa')&G.basin.isin(['SI','SP'])&G.season.between(1981,2025)].ts,
 'Tokyo WP tok 1981-2025':G[(G['def']=='tok')&(G.basin=='WP')&G.season.between(1981,2025)].ts}
for k,s in sets.items():
    dow=pd.to_datetime(s).dt.day_of_week.values; n=len(dow); wk=np.sum(dow>=5); c=np.bincount(dow,minlength=7)
    bt=binomtest(int(wk),n,2/7)
    print(f'LS1 {k}: n={n} weekend share {wk/n:.3f} (rel {wk/n/(2/7)-1:+.1%}) p={bt.pvalue:.3f}; Mon..Sun {c.tolist()} chi2 p={chisquare(c).pvalue:.3f}')
