# Build genesis tables from IBTrACS since1980 for several definitions.
import pandas as pd, numpy as np
cols=['SID','SEASON','BASIN','ISO_TIME','TRACK_TYPE','LAT','LON','USA_WIND','USA_LAT','USA_LON','TOKYO_WIND','TOKYO_GRADE','TOKYO_LAT','TOKYO_LON','USA_AGENCY']
d=pd.read_csv('ib80.csv',usecols=cols,skiprows=[1],keep_default_na=False,low_memory=False)
d=d[d.TRACK_TYPE=='main']
t=pd.to_datetime(d.ISO_TIME); d['t']=(t-pd.Timestamp('1980-01-01')).dt.total_seconds()/86400
d=d[t.dt.hour.isin([0,6,12,18])&(t.dt.minute==0)]
num=lambda s: pd.to_numeric(s.astype(str).str.strip().replace('',np.nan),errors='coerce')
for c in ['SEASON','LAT','LON','USA_WIND','USA_LAT','USA_LON','TOKYO_WIND','TOKYO_GRADE','TOKYO_LAT','TOKYO_LON']: d[c]=num(d[c])
d=d.sort_values(['SID','t'])
out=[]
def first(g,mask,latc,lonc,lab):
    g2=g[mask.loc[g.index]]
    if len(g2)==0: return
    r=g2.iloc[0]; la=r[latc]; lo=r[lonc]
    if np.isnan(la): la,lo=r['LAT'],r['LON']
    out.append((lab,r.SID,int(r.SEASON),r.BASIN,r.t,la,lo))
musa=d.USA_WIND>=34; mtok=(d.TOKYO_WIND>=34)|(d.TOKYO_GRADE>=3); many=pd.Series(True,index=d.index)
mtd=d.USA_WIND>=25
for sid,g in d.groupby('SID',sort=False):
    first(g,musa,'USA_LAT','USA_LON','usa'); first(g,mtok,'TOKYO_LAT','TOKYO_LON','tok')
    first(g,many,'LAT','LON','any'); first(g,mtd,'USA_LAT','USA_LON','td')
G=pd.DataFrame(out,columns=['def','sid','season','basin','t','lat','lon'])
G.to_csv('genesis.csv',index=False)
print(G.groupby(['def','basin']).size().unstack())
