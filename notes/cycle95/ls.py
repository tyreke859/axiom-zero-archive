import numpy as np, pandas as pd, statsmodels.api as sm, warnings
warnings.filterwarnings('ignore')
N='/workspace/axiom-zero/notes/'
g=pd.read_csv(N+'cycle89/genesis.csv',keep_default_na=False); g=g[g['def']=='usa'].copy()
g['date']=pd.Timestamp('1980-01-01')+pd.to_timedelta(g.t,unit='D'); g['dn']=np.floor(g.t).astype(int)
print('date check', g[['season','basin','date']].head(2).to_string())
g['lonE']=np.where(g.lon<0,g.lon+360,g.lon)
def test(label,trig,target,shift_season=False,seed=9510,nsim=4000):
    d0,d1=0,int(pd.Timestamp('2024-12-31').toordinal()-pd.Timestamp('1980-01-01').toordinal())
    days=pd.DataFrame({'dn':np.arange(d0,d1+1)}); days['date']=pd.Timestamp('1980-01-01')+pd.to_timedelta(days.dn,unit='D')
    days['y']=days.date.dt.year; days['m']=days.date.dt.month
    if shift_season: days['y']=np.where(days.m>=7,days.y+1,days.y)
    days['doy']=days.date.dt.dayofyear
    days['n']=days.dn.map(target.groupby('dn').size()).fillna(0).values
    X=pd.DataFrame(index=days.index)
    for k in range(1,4):
        X[f'c{k}']=np.cos(2*np.pi*k*days.doy/365.25); X[f's{k}']=np.sin(2*np.pi*k*days.doy/365.25)
    X=sm.add_constant(X.join(pd.get_dummies(days.y,prefix='y',drop_first=True).astype(float)))
    mu=sm.GLM(days.n.values,X.values,family=sm.families.Poisson()).fit().mu
    w=lambda lags: np.bincount(np.clip(np.concatenate([trig.dn.values+L for L in lags]),0,d1),minlength=d1+1)[:len(days)].astype(float)
    wa,wb=w(range(1,8)),w(range(-7,0)); n=days.n.values
    rng=np.random.default_rng(seed); sims=rng.poisson(mu,(nsim,len(mu)))
    print(f'{label}: trig {len(trig)} target {int(n.sum())} | after {n@wa:.0f}/{mu@wa:.1f}={n@wa/(mu@wa):.2f} P<= {np.mean(sims@wa<=n@wa):.4f} | before {n@wb:.0f}/{mu@wb:.1f}={n@wb/(mu@wb):.2f} P<= {np.mean(sims@wb<=n@wb):.4f}',flush=True)
g=g[g.date.dt.year<=2024]
wp=g[(g.basin=='WP')]; ni=g[(g.basin=='NI')&(g.lonE>=78)]
test('LS1 BoB after WP<135E',wp[wp.lonE<135],ni)
test('LS1 extra: BoB after WP>=135E',wp[wp.lonE>=135],ni)
test('LS1 extra: WP<135E after BoB (reverse)',ni,wp[wp.lonE<135])
sh=g[g.basin.isin(['SI','SP'])]
coral=sh[(sh.lonE>=142)&(sh.lonE<=170)]; tim=sh[(sh.lonE>=100)&(sh.lonE<=135)]
test('LS2 SI 100-135E after Coral 142-170E',coral,tim,shift_season=True)
test('LS2 extra: Coral after SI 100-135E (reverse)',tim,coral,shift_season=True)
# LS3 longitude displacement
na=pd.read_csv(N+'cycle92/na_gen.csv'); ep=pd.read_csv(N+'cycle92/ep_gen.csv'); ep=ep[ep.lon>-140]
for df in (na,ep): df['dn']=np.floor(df.d).astype(int); df['m']=pd.to_datetime(df.t).dt.month
na=na[(na.yr>=1966)&(na.lon<=-75)]; ep=ep[(ep.yr>=1966)&(ep.m.between(6,10))].copy()
win=set(int(D+L) for D in na.dn for L in range(1,8))
ep['inw']=ep.dn.isin(win)
diff=ep[ep.inw].lon.mean()-ep[~ep.inw].lon.mean()
rng=np.random.default_rng(9513); null=[]
for _ in range(5000):
    p=ep.groupby('yr').inw.transform(lambda s: rng.permutation(s.values))
    null.append(ep[p].lon.mean()-ep[~p].lon.mean())
null=np.array(null)
print(f'LS3: in-window n={ep.inw.sum()} mean lon {ep[ep.inw].lon.mean():.2f}, others n={(~ep.inw).sum()} {ep[~ep.inw].lon.mean():.2f}; diff {diff:+.2f} deg (neg = west); P(null<=diff) {np.mean(null<=diff):.3f}; null sd {null.std():.2f}')
print('LS3 extra: mean lat in/out', round(ep[ep.inw].lat.mean(),2), round(ep[~ep.inw].lat.mean(),2))
