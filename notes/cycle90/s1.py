# S1: H35.4 within-region, earlier storm's ROCI at the concurrent fix (see prereg.md)
import pandas as pd, numpy as np, sys, os
os.chdir('/workspace/axiom-zero/notes/cycle89')
exec(open('knox2.py').read().split('def groups')[0])
cols=['SID','ISO_TIME','TRACK_TYPE','LAT','LON','USA_LAT','USA_LON','USA_ROCI']
d=pd.read_csv('ib80.csv',usecols=cols,skiprows=[1],keep_default_na=False,low_memory=False)
d=d[d.TRACK_TYPE=='main']; t=pd.to_datetime(d.ISO_TIME); d=d[t.dt.hour.isin([0,6,12,18])&(t.dt.minute==0)]
d['t']=(pd.to_datetime(d.ISO_TIME)-pd.Timestamp('1980-01-01')).dt.total_seconds()/86400
for c in ['LAT','LON','USA_LAT','USA_LON','USA_ROCI']: d[c]=pd.to_numeric(d[c].astype(str).str.strip().replace('',np.nan),errors='coerce')
d['la']=d.USA_LAT.fillna(d.LAT); d['lo']=d.USA_LON.fillna(d.LON); d['ro']=d.USA_ROCI*1.852
Gu=G[(G['def']=='usa')&(G.season>=1981)&(G.season<=2025)]
tr={sid:g.sort_values('t') for sid,g in d[d.SID.isin(set(Gu.sid))].groupby('SID')}
def build(basins):
    out=[]
    for (b,s),g in Gu[Gu.basin.isin(basins)].groupby(['basin','season']):
        if len(g)<2: continue
        LA=[];LO=[];RO=[]
        for r in g.itertuples():
            h=tr[r.sid]; h=h[h.t>=r.t-1e-6]
            k=np.round((h.t.values-r.t)/0.25).astype(int); n=k.max()+1
            a=[np.full(n,np.nan) for _ in range(3)]
            a[0][k]=h.la.values; a[1][k]=h.lo.values; a[2][k]=h.ro.values
            LA.append(a[0]);LO.append(a[1]);RO.append(a[2])
        out.append(dict(t=g.t.values,lat=g.lat.values,lon=g.lon.values,LA=LA,LO=LO,RO=RO))
    return out
def pairs(GR,perm,T=3):
    D=[];R=[]
    for g,p in zip(GR,perm):
        t=g['t'][p]; n=len(t)
        for i in range(n):
            for j in range(n):
                dt=t[j]-t[i]
                if i==j or dt<0 or dt>=T: continue
                k=int(round(dt/0.25)); LA=g['LA'][i]
                if k>=len(LA) or np.isnan(LA[k]) or np.isnan(g['RO'][i][k]): continue
                D.append(hav(LA[k],g['LO'][i][k],g['lat'][j],g['lon'][j])); R.append(g['RO'][i][k])
    return np.array(D),np.array(R)
rng=np.random.default_rng(9001); B=300
regs=(('WP',['WP']),('NA+EP',['NA','EP']),('SH',['SI','SP']))
allobs=[];allsims=[]
for lab,b in regs:
    GR=build(b)
    sids=Gu[Gu.basin.isin(b)].sid
    med=np.nanmedian(np.concatenate([tr[s].ro.values for s in sids]))
    def S(D,R):
        out=[]
        for big in (True,False):
            m=(R>=med) if big else (R<med)
            out+= [np.sum(m&(D<750)),np.sum(m&(D>=750)&(D<1500)),np.sum(m&(D>=1500)&(D<3000))]
        x=D/R; out+=[np.sum(x<2),np.sum((x>=2)&(x<4)),np.sum((x>=4)&(x<8))]
        return np.array(out)
    obs=S(*pairs(GR,[np.arange(len(g['t'])) for g in GR]))
    sims=np.array([S(*pairs(GR,[rng.permutation(len(g['t'])) for g in GR])) for _ in range(B)])
    allobs.append(obs);allsims.append(sims)
    names=['L<750','L750-1500','L1500-3000','S<750','S750-1500','S1500-3000','x<2','x2-4','x4-8']
    print(lab,'median concurrent ROCI km',round(med))
    for n,o,sm in zip(names,obs,sims.T): print(f'  {lab} {n}: obs {o} perm {sm.mean():.1f} ratio {o/sm.mean():.2f} P(<=) {np.mean(sm<=o):.3f}',flush=True)
o=sum(allobs); sm=sum(allsims)
for n,oo,ss in zip(names[6:],o[6:],sm.T[6:]): print(f'POOLED {n}: obs {oo} perm {ss.mean():.1f} ratio {oo/ss.mean():.2f} P(<=) {np.mean(ss<=oo):.3f}')
