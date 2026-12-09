import pandas as pd, numpy as np
G=pd.read_csv('sh_gen.csv')
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2)); a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 2*6371*np.arcsin(np.sqrt(a))
Y=np.arange(1981,2026)
def cnt(A,B,mp,offmode,offA=None,offB=None):
    c=np.zeros(4)
    for y in Y:
        a=A[A.yr==y]; b=B[B.yr==mp[y]]
        if not len(a) or not len(b): continue
        dist=hav(a.lat.values[:,None],a.lon.values[:,None],b.lat.values[None,:],b.lon.values[None,:])
        dt=np.abs(a.d.values[:,None]-(b.d.values[None,:]+np.round((y-mp[y])*365.2422*4)/4))
        same=(offA.loc[a.sid.values].to_numpy(dtype=object)[:,None]==offB.loc[b.sid.values].to_numpy(dtype=object)[None,:]) if offmode!='all' else np.ones(dist.shape,bool)
        sel=same if offmode in('same','all') else ~same
        far=(dist>=1500)&sel
        c[0]+=np.sum(far&(dt<1)); c[1]+=np.sum(far&(dt>=3)&(dt<7)); c[2]+=np.sum(far&(dist<4000)&(dt<1)); c[3]+=np.sum(far&(dist>=4000)&(dt<1))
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
    print(lab, f'0-1d {obs[0]:.0f}/{sims[:,0].mean():.1f}={obs[0]/sims[:,0].mean():.2f} P<={np.mean(sims[:,0]<=obs[0]):.3f} | 3-7d {obs[1]:.0f}/{sims[:,1].mean():.1f}={obs[1]/sims[:,1].mean():.2f} | 0-1d 1500-4000km {obs[2]:.0f}/{sims[:,2].mean():.1f}={obs[2]/sims[:,2].mean():.2f} | 0-1d >=4000km {obs[3]:.0f}/{sims[:,3].mean():.1f}={obs[3]/sims[:,3].mean():.2f} P<={np.mean(sims[:,3]<=obs[3]):.3f}',flush=True)
