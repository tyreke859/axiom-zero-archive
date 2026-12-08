import numpy as np, pandas as pd
G=pd.read_csv('/workspace/axiom-zero/notes/cycle89/genesis.csv',keep_default_na=False)
def hav(a1,o1,a2,o2):
    a1,o1,a2,o2=map(np.radians,(a1,o1,a2,o2))
    return 2*6371*np.arcsin(np.sqrt(np.sin((a2-a1)/2)**2+np.cos(a1)*np.cos(a2)*np.sin((o2-o1)/2)**2))
def groups(defn,basins,y0=1981,y1=2025):
    S=G[(G['def']==defn)&G.basin.isin(basins)&(G.season>=y0)&(G.season<=y1)]
    out=[]
    for (b,s),g in S.groupby(['basin','season']):
        if len(g)<2: continue
        n=len(g); a,c=np.triu_indices(n,1)
        lat=g.lat.values; lon=g.lon.values
        dist=hav(lat[a],lon[a],lat[c],lon[c])
        dl=((lon[c]-lon[a]+180)%360)-180   # lon of c minus a
        out.append(dict(t=g.t.values,a=a,c=c,dist=dist,mlat=np.abs((lat[a]+lat[c])/2),dl=dl))
    return out
def knox(GR,stat,B=4000,seed=889):
    rng=np.random.default_rng(seed)
    def ev(perm):
        tot=0
        for g,p in zip(GR,perm):
            t=g['t'][p]; dt=t[g['c']]-t[g['a']]
            tot=tot+stat(g,dt)
        return tot
    obs=ev([np.arange(len(g['t'])) for g in GR])
    sims=np.array([ev([rng.permutation(len(g['t'])) for g in GR]) for _ in range(B)])
    return obs,sims
def cell(R0,R1,T0=0,T1=3,extra=None):
    def f(g,dt):
        m=(g['dist']>=R0)&(g['dist']<R1)&(np.abs(dt)>=T0)&(np.abs(dt)<T1)
        if extra is not None: m&=extra(g,dt)
        return np.sum(m)
    return f
def multi(fs):
    return lambda g,dt: np.array([f(g,dt) for f in fs])
def report(lab,obs,sims):
    obs=np.atleast_1d(obs); sims=sims.reshape(len(sims),-1)
    for j in range(len(obs)):
        m=sims[:,j].mean(); print(f'{lab}[{j}] obs {obs[j]} perm {m:.1f} ratio {obs[j]/m if m>0 else np.nan:.2f} P(<=) {np.mean(sims[:,j]<=obs[j]):.4f} P(>=) {np.mean(sims[:,j]>=obs[j]):.4f}',flush=True)
