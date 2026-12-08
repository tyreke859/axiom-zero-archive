# LS4 (post hoc, formulated after ls3c): "live-storm occupancy" — the exclusion is a core around the EARLIER storm's
# concurrent position, not around its genesis point. Tracks shift rigidly with permuted genesis times.
import pandas as pd, numpy as np
exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read().split('def groups')[0])
cols=['SID','SEASON','BASIN','ISO_TIME','TRACK_TYPE','LAT','LON','USA_WIND','USA_LAT','USA_LON']
d=pd.read_csv('ib80.csv',usecols=cols,skiprows=[1],keep_default_na=False,low_memory=False)
d=d[d.TRACK_TYPE=='main']; t=pd.to_datetime(d.ISO_TIME); d=d[t.dt.hour.isin([0,6,12,18])&(t.dt.minute==0)]
d['t']=(pd.to_datetime(d.ISO_TIME)-pd.Timestamp('1980-01-01')).dt.total_seconds()/86400
for c in ['LAT','LON','USA_LAT','USA_LON']: d[c]=pd.to_numeric(d[c].astype(str).str.strip().replace('',np.nan),errors='coerce')
d['la']=d.USA_LAT.fillna(d.LAT); d['lo']=d.USA_LON.fillna(d.LON)
Gu=G[(G['def']=='usa')&(G.season>=1981)&(G.season<=2025)]
tr={sid:g.sort_values('t') for sid,g in d[d.SID.isin(set(Gu.sid))].groupby('SID')}
def build(basins):
    out=[]
    for (b,s),g in Gu[Gu.basin.isin(basins)].groupby(['basin','season']):
        if len(g)<2: continue
        T=[];LA=[];LO=[]
        for r in g.itertuples():
            h=tr[r.sid]; h=h[h.t>=r.t-1e-6]
            k=np.round((h.t.values-r.t)/0.25).astype(int); n=k.max()+1
            la=np.full(n,np.nan); lo=np.full(n,np.nan); la[k]=h.la.values; lo[k]=h.lo.values
            LA.append(la); LO.append(lo)
        out.append(dict(t=g.t.values,lat=g.lat.values,lon=g.lon.values,LA=LA,LO=LO))
    return out
def stat(GR,perm,R0,R1,T=3):
    tot=0
    for g,p in zip(GR,perm):
        t=g['t'][p]; n=len(t)
        for i in range(n):
            for j in range(n):
                dt=t[j]-t[i]
                if i==j or dt<0 or dt>=T: continue
                k=int(round(dt/0.25)); LA=g['LA'][i]
                if k>=len(LA) or np.isnan(LA[k]): continue
                dd=hav(LA[k],g['LO'][i][k],g['lat'][j],g['lon'][j])
                if R0<=dd<R1: tot+=1
    return tot
rng=np.random.default_rng(8896)
for lab,b in (('WP',['WP']),('NA+EP',['NA','EP']),('SH',['SI','SP'])):
    GR=build(b)
    for R0,R1 in ((0,750),(750,1500),(1500,3000)):
        obs=stat(GR,[np.arange(len(g['t'])) for g in GR],R0,R1)
        sims=np.array([stat(GR,[rng.permutation(len(g['t'])) for g in GR],R0,R1) for _ in range(400)])
        print(f'LS4 {lab} later genesis {R0}-{R1} km from EARLIER storm concurrent position, dt<3d: obs {obs} perm {sims.mean():.1f} ratio {obs/sims.mean():.2f} P(<=) {np.mean(sims<=obs):.4f} P(>=) {np.mean(sims>=obs):.4f}',flush=True)
