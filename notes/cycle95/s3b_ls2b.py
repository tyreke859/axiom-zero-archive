import numpy as np, pandas as pd, warnings, sys, statsmodels.api as sm
from scipy.stats import chi2
warnings.filterwarnings('ignore'); sys.path.insert(0,'/workspace/axiom-zero/notes/cycle95')
import s1
k=pd.read_csv('/workspace/axiom-zero/notes/cycle95/kelvin_100W.csv')
print('POST HOC: Kelvin state lagged by s days (state on day t-s) vs EP genesis on day t, 1979-2022')
best=None
for s in range(0,7):
    kk=k[['dn','kw']].copy(); kk['dn']=kk.dn+s
    days=s1.o[(s1.o.y>=1979)&(s1.o.y<=2022)].copy().merge(kk,on='dn'); days['doy']=days.date.dt.dayofyear
    ep=s1.ep0[(s1.ep0.yr>=1979)&(s1.ep0.yr<=2022)]; days['n']=days.dn.map(ep.groupby('dn').size()).fillna(0).values
    f1=sm.GLM(days.n.values,s1.design(days,['st']).values,family=sm.families.Poisson()).fit()
    f2=sm.GLM(days.n.values,s1.design(days,['st','kw']).values,family=sm.families.Poisson()).fit()
    lr=f1.deviance-f2.deviance; mu=f1.mu; pk=days.m.between(6,10).values
    r=[days.n.values[pk&(days.kw.values==c)].sum()/mu[pk&(days.kw.values==c)].sum() for c in (1,2)]
    print(f' s={s}: LR {lr:.1f} P {chi2.sf(lr,f2.df_model-f1.df_model):.3f}; Jun-Oct obs/exp(MJO model) active {r[0]:.2f} suppressed {r[1]:.2f}')
    if best is None or lr>best[0]: best=(lr,s,kk)
lr,s,kk=best; print('best lag',s)
s1.run(1979,2022,extra_cols=('st','kw'),days_extra=kk,label=f'S3b W75 MJO+Kelvin(lag {s})')
# LS2b: MJO-conditioned SI-after-Coral (OMI-ERA5, 1980-2023)
g=pd.read_csv('/workspace/axiom-zero/notes/cycle89/genesis.csv',keep_default_na=False); g=g[g['def']=='usa'].copy()
g['date']=pd.Timestamp('1980-01-01')+pd.to_timedelta(g.t,unit='D')
g['dn']=(g.date.dt.floor('D')-pd.Timestamp('1900-01-01')).dt.days
g['lonE']=np.where(g.lon<0,g.lon+360,g.lon)
sh=g[g.basin.isin(['SI','SP'])]
coral=sh[(sh.lonE>=142)&(sh.lonE<=170)]; tim=sh[(sh.lonE>=100)&(sh.lonE<=135)]
days=s1.o[(s1.o.y>=1980)&(s1.o.y<=2022)].copy(); days['doy']=days.date.dt.dayofyear
days['y']=np.where(days.m>=7,days.y+1,days.y)
rng=np.random.default_rng(9520)
for lab,trig,tgt in (('LS2b SI100-135 after Coral',coral,tim),('LS2b Coral after SI100-135',tim,coral)):
    days['n']=days.dn.map(tgt.groupby('dn').size()).fillna(0).values
    idx={d:i for i,d in enumerate(days.dn.values)}
    def w(lags):
        v=np.zeros(len(days))
        for D in trig.dn:
            for L in lags:
                i=idx.get(D+L)
                if i is not None: v[i]+=1
        return v
    wa,wb=w(range(1,8)),w(range(-7,0)); n=days.n.values
    for nm,ex in (('noMJO',None),('MJO',['st'])):
        mu=sm.GLM(n,s1.design(days,ex).values,family=sm.families.Poisson()).fit().mu
        sims=rng.poisson(mu,(4000,len(mu)))
        print(f'{lab} {nm}: after {n@wa:.0f}/{mu@wa:.1f}={n@wa/(mu@wa):.2f} P<= {np.mean(sims@wa<=n@wa):.4f} | before {n@wb:.0f}/{mu@wb:.1f}={n@wb/(mu@wb):.2f}')
