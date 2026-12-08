exec(open('/workspace/axiom-zero/notes/cycle89/ls4.py').read().split("rng=np.random.default_rng(8896)")[0])
d2=pd.read_csv('ib80.csv',usecols=['SID','TRACK_TYPE','USA_ROCI'],skiprows=[1],keep_default_na=False,low_memory=False)
d2['r']=pd.to_numeric(d2.USA_ROCI.astype(str).str.strip().replace('',np.nan),errors='coerce')
roci=d2[d2.TRACK_TYPE=='main'].groupby('SID').r.median()
med=roci.loc[list(set(Gu.sid)&set(roci.dropna().index))].median(); print('median of storm-median ROCI (nmi)',med, 'storms with ROCI',roci.loc[list(set(Gu.sid))].notna().sum(),'of',len(Gu))
def build2(basins):
    GR=build(basins)
    for (key,g),gr in zip([(k,g) for k,g in Gu[Gu.basin.isin(basins)].groupby(['basin','season']) if len(g)>=2],GR):
        gr['big']=np.array([roci.get(s,np.nan) for s in g.sid])
    return GR
def stat2(GR,perm,R0,R1,big,T=3):
    tot=0
    for g,p in zip(GR,perm):
        t=g['t'][p]; n=len(t)
        for i in range(n):
            bi=g['big'][i]
            if np.isnan(bi) or ((bi>med)!=big): continue
            for j in range(n):
                dt=t[j]-t[i]
                if i==j or dt<0 or dt>=T: continue
                k=int(round(dt/0.25)); LA=g['LA'][i]
                if k>=len(LA) or np.isnan(LA[k]): continue
                dd=hav(LA[k],g['LO'][i][k],g['lat'][j],g['lon'][j])
                if R0<=dd<R1: tot+=1
    return tot
rng=np.random.default_rng(8897)
GR=[]
for b in (['WP'],['NA','EP'],['SI','SP']): GR+=build2(b)
for big in (True,False):
    for R0,R1 in ((0,750),(750,1500),(1500,3000)):
        obs=stat2(GR,[np.arange(len(g['t'])) for g in GR],R0,R1,big)
        sims=np.array([stat2(GR,[rng.permutation(len(g['t'])) for g in GR],R0,R1,big) for _ in range(300)])
        print(f'H35.4 earlier {"LARGE" if big else "small"} {R0}-{R1} km: obs {obs} perm {sims.mean():.1f} ratio {obs/sims.mean():.2f} P(<=) {np.mean(sims<=obs):.3f}',flush=True)
