
import pandas as pd, numpy as np, glob
df=pd.concat([pd.read_csv(f,usecols=['time','latitude','longitude','depth','mag','magType','type']) for f in sorted(glob.glob('cat_*.csv'))])
df=df[df.type=='earthquake'].copy()
tt=pd.to_datetime(df.time,format='ISO8601',utc=True); df['t']=(tt-pd.Timestamp('1995-01-01',tz='UTC')).dt.total_seconds()/86400
df=df.sort_values('t').reset_index(drop=True)
t=df.t.values; la=np.radians(df.latitude.values); lo=np.radians(df.longitude.values); m=df.mag.values; mt=df.magType.str.lower().values
print('events',len(df), 'span', df.time.iloc[0][:10], df.time.iloc[-1][:10])
def dist(i,idx):
    dl=la[idx]-la[i]; dn=lo[idx]-lo[i]
    a=np.sin(dl/2)**2+np.cos(la[i])*np.cos(la[idx])*np.sin(dn/2)**2
    return 6371*2*np.arcsin(np.sqrt(np.minimum(a,1)))
tend=(pd.Timestamp('2025-12-31',tz='UTC')-pd.Timestamp('1995-01-01',tz='UTC')).total_seconds()/86400
print('t range',t.min(),t.max(),tend)
def run(name,Rf,Tf,Mmin=7.0):
    rows=[]
    cand=np.where((m>=Mmin))[0]
    for i in cand:
        R=Rf(m[i]); T=Tf(m[i])
        if t[i]+T>tend: continue
        lo_i=np.searchsorted(t,t[i]-T); hi_i=np.searchsorted(t,t[i]+T,side='right')
        idx=np.arange(lo_i,hi_i); idx=idx[idx!=i]
        d=dist(i,idx); near=idx[d<=R]
        before=near[t[near]<t[i]]; after=near[t[near]>t[i]]
        # mainshock: no event >= its magnitude within window before or after
        if (m[before]>=m[i]).any() or (m[after]>=m[i]).any(): continue
        if len(after)==0: rows.append((i,m[i],np.nan,0,mt[i],'')); continue
        j=after[np.argmax(m[after])]
        rows.append((i,m[i],m[j],len(after),mt[i],mt[j]))
    r=pd.DataFrame(rows,columns=['i','Mm','Ma','n','mtm','mta'])
    r['dM']=r.Mm-r.Ma
    return r
GK_L=lambda M:10**(0.1238*M+0.983); GK_T=lambda M:10**(0.032*M+2.7389)
WC=lambda M:2*10**(-2.44+0.59*M)
res={}
for name,Rf,Tf in [('GK',GK_L,GK_T),('2L_365d',WC,lambda M:365.),('2L_30d',WC,lambda M:30.),('GK_R_30d',GK_L,lambda M:30.)]:
    r=run(name,Rf,Tf); res[name]=r
    v=r.dM.dropna()
    print(f"{name}: N={len(r)} noAS={r.Ma.isna().sum()} mean dM={v.mean():.2f} median={v.median():.2f} sd={v.std():.2f} se={v.std()/np.sqrt(len(v)):.2f} IQR={v.quantile(.25):.2f}-{v.quantile(.75):.2f}")
    for lo_,hi_ in [(7.0,7.3),(7.3,7.6),(7.6,8.0),(8.0,9.5)]:
        s=r[(r.Mm>=lo_)&(r.Mm<hi_)].dM.dropna()
        print(f"   Mm[{lo_},{hi_}) n={len(s)} mean={s.mean():.2f} sd={s.std():.2f}")
    c=np.polyfit(r.dropna().Mm,r.dropna().dM,1); print('   slope dM vs Mm',round(c[0],3))
    # Mw-only subset
    w=r.dropna(); w=w[w.mtm.str.startswith('mw')&w.mta.str.startswith('mw')]
    print(f"   both Mw-type: n={len(w)} mean={w.dM.mean():.2f}")
import pickle; pickle.dump((res,),open('res.pkl','wb'))
df.to_pickle('df.pkl')
