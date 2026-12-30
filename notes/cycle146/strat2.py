import pandas as pd, numpy as np
d=pd.read_csv('aurora_moon_kp.csv',low_memory=False)
d['pos']=d.see_aurora.astype(str).eq('True')
d['t']=pd.to_datetime(d.t,utc=True)
d['night']=(d.t-pd.Timedelta(hours=12)).dt.date.astype(str)
n=d[(d.sun_alt<-12)].copy()
n['mlat']=n_mlat=np.nan
# cleaned file has mlat; merge by obs_id
c=pd.read_csv('aurora_cleaned.csv',low_memory=False)[['obs_id','mlat']].drop_duplicates('obs_id')
n=n.merge(c,on='obs_id',how='left')
print('mlat coverage',n.mlat_y.notna().mean())
n['mlat_use']=n.mlat_y.fillna(n.st_y)
n['storm']=n.night.isin(['2024-05-10','2024-05-11','2024-05-12','2024-10-10','2024-10-11'])
n['mb']=np.where(n.moon_alt<=0,'down',np.where(n.moon_illum<50,'up_dim','up_bright'))
n['kb']=pd.cut(n.kpmax,[-0.1,3,4,5,6,7,8,9.1])
for lab,s in [('excluding May/Oct 2024 superstorm nights',n[~n.storm]),('superstorm nights only',n[n.storm])]:
    print(lab)
    print(s.pivot_table(index='kb',columns='mb',values='pos',aggfunc=['mean','count'],observed=True).round(3))
# moonlit fraction of sky brightness: illum * sin(alt) if up
n['moonlight']=np.where(n.moon_alt>0, n.moon_illum/100*np.sin(np.radians(n.moon_alt.clip(lower=0))),0)
n['mlb']=pd.cut(n.moonlight,[-0.01,0.001,0.1,0.3,0.6,1.0])
s=n[~n.storm]
print('excl superstorms: pos frac by Kp x moonlight proxy')
print(s.pivot_table(index='kb',columns='mlb',values='pos',aggfunc=['mean','count'],observed=True).round(3))
print('|mlat| quantiles of positives, excl superstorms, by moonlight proxy and kp>=4')
p=s[s.pos]
print(p.pivot_table(index='kb',columns='mlb',values='mlat_use',aggfunc=lambda x: np.median(np.abs(x)),observed=True).round(1))
print(p.pivot_table(index='kb',columns='mlb',values='mlat_use',aggfunc='count',observed=True))
n.to_csv('night_reports.csv',index=False)
