
import pandas as pd, numpy as np
cols=['SID','SEASON','BASIN','ISO_TIME','TRACK_TYPE','LAT','LON','USA_WIND','REUNION_WIND','BOM_WIND','NADI_WIND','WELLINGTON_WIND']
d=pd.read_csv('../cycle89/ib80.csv',usecols=cols,skiprows=[1],keep_default_na=False,low_memory=False)
d=d[(d.TRACK_TYPE=='main')]
t=pd.to_datetime(d.ISO_TIME); d=d[t.dt.hour.isin([0,6,12,18])&(t.dt.minute==0)]; d['d']=(pd.to_datetime(d.ISO_TIME)-pd.Timestamp('1980-01-01')).dt.total_seconds()/86400
for c in ['SEASON','LAT','LON','USA_WIND','REUNION_WIND','BOM_WIND','NADI_WIND','WELLINGTON_WIND']: d[c]=pd.to_numeric(d[c].astype(str).str.strip().replace('',np.nan),errors='coerce')
d=d.sort_values(['SID','d'])
ags=['REUNION','BOM','NADI','WELLINGTON']
rows=[]
for sid,g in d.groupby('SID',sort=False):
    b=g.BASIN.iloc[0]
    if b not in('SI','SP'): continue
    m=g[ags[0]+'_WIND'].ge(34)
    for a in ags[1:]: m=m|g[a+'_WIND'].ge(34)
    if m.any():
        r=g[m].iloc[0]; off=[a for a in ags if r[a+'_WIND']>=34][0]
        rows.append(('reg',sid,int(r.SEASON),b,r.d,r.LAT,r.LON,off))
    mu=g.USA_WIND.ge(34)
    if mu.any():
        r=g[mu].iloc[0]; rows.append(('usa',sid,int(r.SEASON),b,r.d,r.LAT,r.LON,'JTWC'))
G=pd.DataFrame(rows,columns=['def','sid','yr','basin','d','lat','lon','off'])
G.to_csv('sh_gen.csv',index=False)
print(G.groupby(['def','basin','off']).size())
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2)); a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 2*6371*np.arcsin(np.sqrt(a))
Y=np.arange(1981,2026)
def cnt(A,B,mp,offmode,offA=None,offB=None):
    c=np.zeros(2)
    for y in Y:
        a=A[A.yr==y]; b=B[B.yr==mp[y]]
        if not len(a) or not len(b): continue
        dist=hav(a.lat.values[:,None],a.lon.values[:,None],b.lat.values[None,:],b.lon.values[None,:])
        dt=np.abs(a.d.values[:,None]-(b.d.values[None,:]+(y-mp[y])*365.2422))
        same=(offA.loc[a.sid.values].to_numpy(dtype=object)[:,None]==offB.loc[b.sid.values].to_numpy(dtype=object)[None,:]) if offmode!='all' else np.ones(dist.shape,bool)
        sel=same if offmode in('same','all') else ~same
        far=(dist>=1500)&sel
        c[0]+=np.sum(far&(dt<1)); c[1]+=np.sum(far&(dt>=3)&(dt<7))
    return c
reg=G[G['def']=='reg']; usa=G[G['def']=='usa']
off=pd.Series(reg.off.astype(object).to_numpy(dtype=object),index=reg.sid.values,dtype=object)
rng=np.random.default_rng(9203)
for lab,D,mode in [('reg diff-office',reg,'diff'),('reg same-office',reg,'same'),('reg all',reg,'all'),('usa(JTWC) all',usa,'all'),('usa restricted to reg diff-office storm pairs',usa,'diff')]:
    A=D[D.basin=='SI']; B=D[D.basin=='SP']
    if mode!='all':
        A=A[A.sid.isin(off.index)]; B=B[B.sid.isin(off.index)]
    obs=cnt(A,B,{y:y for y in Y},mode,off,off)
    sims=np.array([cnt(A,B,{y:rng.choice(Y[Y!=y]) for y in Y},mode,off,off) for _ in range(1000)])
    print(lab, f'0-1d {obs[0]:.0f}/{sims[:,0].mean():.1f}={obs[0]/sims[:,0].mean():.2f} P<={np.mean(sims[:,0]<=obs[0]):.3f} | 3-7d {obs[1]:.0f}/{sims[:,1].mean():.1f}={obs[1]/sims[:,1].mean():.2f}',flush=True)
