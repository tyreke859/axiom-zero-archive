import numpy as np, pandas as pd
N='/workspace/axiom-zero/notes/'
na=pd.read_csv(N+'cycle92/na_gen.csv'); ep=pd.read_csv(N+'cycle92/ep_gen.csv'); ep=ep[ep.lon>-140]
g=pd.read_csv(N+'cycle89/genesis.csv'); wp=g[(g['def']=='tok')&(g.basin=='WP')].copy()
# convert to days since 1900-01-01
wp['d']=wp.t+(pd.Timestamp('1980-01-01')-pd.Timestamp('1900-01-01')).days
wp['yr']=(pd.Timestamp('1980-01-01')+pd.to_timedelta(wp.t,unit='D')).dt.year
print('WP tok n',len(wp),'frac on 6h grid',np.mean(np.isclose((wp.d*4)%1,0)|np.isclose((wp.d*4)%1,1)),'on 3h',np.mean(np.isclose((wp.d*8)%1,0)|np.isclose((wp.d*8)%1,1)), 'yrs',wp.yr.min(),wp.yr.max())
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 2*6371*np.arcsin(np.sqrt(a))
cells=[(0,1),(1,3),(3,7)]
def cnt(A,B,years,mp):
    c=np.zeros(3)
    for y in years:
        a=A[A.yr==y]; b=B[B.yr==mp[y]]
        if len(a)==0 or len(b)==0: continue
        dist=hav(a.lat.values[:,None],a.lon.values[:,None],b.lat.values[None,:],b.lon.values[None,:])
        dt=np.abs(a.d.values[:,None]-(b.d.values[None,:]+np.round((y-mp[y])*365.2422)))
        far=dist>=1500
        for k,(lo,hi) in enumerate(cells): c[k]+=np.sum(far&(dt>=lo)&(dt<hi))
    return c
rng=np.random.default_rng(9302); Y=np.arange(1980,2026)
tot_o=np.zeros(3); tot_s=None
for name,B in [('WP-NA',na),('WP-EP',ep)]:
    obs=cnt(wp,B,Y,{y:y for y in Y})
    maps=[{y:rng.choice(Y[Y!=y]) for y in Y} for _ in range(2000)]
    sims=np.array([cnt(wp,B,Y,m) for m in maps])
    tot_o=tot_o+obs; tot_s=sims if tot_s is None else tot_s+sims
    print(name,'  '.join(f'{lo}-{hi}d {obs[k]:.0f}/{sims[:,k].mean():.1f}={obs[k]/sims[:,k].mean():.2f} P<={np.mean(sims[:,k]<=obs[k]):.3f}' for k,(lo,hi) in enumerate(cells)),flush=True)
print('POOLED (independent swaps per pair; P from summed sims)','  '.join(f'{lo}-{hi}d {tot_o[k]:.0f}/{tot_s[:,k].mean():.1f}={tot_o[k]/tot_s[:,k].mean():.2f} P<={np.mean(tot_s[:,k]<=tot_o[k]):.3f}' for k,(lo,hi) in enumerate(cells)))
# sanity: null on data with no effect: WP year y vs NA year y+1 (should be ~1)
Y2=np.arange(1980,2025); obs=cnt(wp,na,Y2,{y:y+1 for y in Y2}); sims=np.array([cnt(wp,na,Y2,{y:rng.choice(np.arange(1981,2026)[np.arange(1981,2026)!=y+1]) for y in Y2}) for _ in range(500)])
print('SANITY WP(y) vs NA(y+1):',' '.join(f'{obs[k]/sims[:,k].mean():.2f}' for k in range(3)))
