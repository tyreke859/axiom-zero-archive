#!/usr/bin/env python3
import numpy as np,pandas as pd,json
from collections import defaultdict

p='/workspace/axiom-zero/notes/cycle89/ib80.csv'
cols=['SID','SEASON','BASIN','ISO_TIME','NATURE','LAT','LON','TRACK_TYPE','DIST2LAND','USA_WIND']
d=pd.read_csv(p,usecols=cols,skiprows=[1],low_memory=False,dtype={'SID':str})
for c in ['LAT','LON','DIST2LAND','USA_WIND','SEASON']:
 d[c]=pd.to_numeric(d[c],errors='coerce')
d=d[d.TRACK_TYPE.eq('main')].copy()
d['time']=pd.to_datetime(d.ISO_TIME)
d=d.dropna(subset=['LAT','LON'])
peak=d.groupby('SID').USA_WIND.max()
d=d[d.time.dt.hour.eq(0)].copy()
d=d.sort_values(['SID','time']).drop_duplicates(['SID','time'])
n=d.copy();n['time']=n.time-pd.Timedelta(days=1)
n=n[['SID','time','USA_WIND','DIST2LAND','NATURE','LAT','LON']].rename(columns={c:'n_'+c for c in ['USA_WIND','DIST2LAND','NATURE','LAT','LON']})
d=d.merge(n,on=['SID','time'],how='inner')
d=d[(d.NATURE=='TS')&(d.n_NATURE=='TS')&(d.DIST2LAND>100)&(d.n_DIST2LAND>100)].dropna(subset=['USA_WIND','n_USA_WIND']).copy()
d['dw']=d.n_USA_WIND-d.USA_WIND
d['month']=d.time.dt.month
d['wb']=pd.cut(d.USA_WIND,[-1,24,34,49,63,82,99,114,300],labels=False)
d['lb']=pd.cut(d.LAT.abs(),[-1,10,15,20,25,30,90],labels=False)
# iterative additive residualization
d['res']=d.dw-d.dw.mean()
for _ in range(8):
 for keys in [['BASIN','month'],['wb','lb'],['BASIN','wb']]:
   d['res']-=d.groupby(keys).res.transform('mean')
d['peak']=d.SID.map(peak)
d['pres']=d.peak-d.groupby(['BASIN','month']).peak.transform('mean')
d['year']=d.time.dt.year
d['md']=d.time.dt.strftime('%m-%d')
d=d[d.md!='02-29'].reset_index(drop=True)
print('observations',len(d),'storms',d.SID.nunique(),'years',d.year.min(),d.year.max())

def dist(a,b):
 la1=np.radians(a.LAT.to_numpy())[:,None];la2=np.radians(b.LAT.to_numpy())[None,:]
 lo1=np.radians(a.LON.to_numpy())[:,None];lo2=np.radians(b.LON.to_numpy())[None,:]
 h=np.sin((la1-la2)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo1-lo2)/2)**2
 return 12742*np.arcsin(np.sqrt(np.clip(h,0,1)))

byday={k:g for k,g in d.groupby('md')}
def make_pairs(shift=0):
 rows=[]
 years=sorted(d.year.unique())
 for md,g in byday.items():
  yy={int(y):gg for y,gg in g.groupby('year')}
  for y,a in yy.items():
   if shift==0:
    b=a
   else:
    # cyclic over observed years isn't necessary; skip missing
    idx=years.index(y)
    b=yy.get(years[(idx+shift)%len(years)])
    if b is None:continue
   D=dist(a,b)
   if shift==0:
    ii,jj=np.triu_indices(len(a),1)
   else:
    ii,jj=np.indices(D.shape);ii=ii.ravel();jj=jj.ravel()
   if len(ii)==0:continue
   A=a.iloc[ii];B=b.iloc[jj]
   same=np.sign(A.LAT.to_numpy())==np.sign(B.LAT.to_numpy())
   rows.append(pd.DataFrame({
    'year':y,'dist':D[ii,jj],'same':same,
    'samebasin':A.BASIN.to_numpy()==B.BASIN.to_numpy(),
    'x':A.res.to_numpy(),'y':B.res.to_numpy(),
    'px':A.pres.to_numpy(),'py':B.pres.to_numpy()
   }))
 return pd.concat(rows,ignore_index=True)

def cats(P):
 return {
 'same basin <1500':(P.samebasin)&(P['dist']<1500),
 'same basin >=1500':(P.samebasin)&(P['dist']>=1500),
 'different basin 1500-4000 same hem':(~P.samebasin)&(P['dist']>=1500)&(P['dist']<4000)&P.same,
 'different basin >=4000 same hem':(~P.samebasin)&(P['dist']>=4000)&P.same,
 'opposite hemispheres':~P.same,
 'all different basins':~P.samebasin
 }
def cr(x,y):
 m=np.isfinite(x)&np.isfinite(y)
 if m.sum()<10:return np.nan
 return float(np.corrcoef(x[m],y[m])[0,1])

obs=make_pairs(0)
# Use a fixed set of year offsets, symmetric in a sense
shifts=[1,2,3,4,5,7,9,11,-1,-2,-3,-5]
nulls=[make_pairs(s) for s in shifts]
print('observed pairs',len(obs))
out={}
for metric in [('x','y'),('px','py')]:
 a,b=metric
 print('=== ',a,b)
 for name,m in cats(obs).items():
  P=obs[m]
  r=cr(P[a].to_numpy(),P[b].to_numpy())
  nr=[]
  for Q in nulls:
   q=Q[cats(Q)[name]]
   nr.append(cr(q[a].to_numpy(),q[b].to_numpy()))
  nr=np.array(nr)
  early=P[P.year<=2002];late=P[P.year>=2003]
  re=cr(early[a].to_numpy(),early[b].to_numpy())
  rl=cr(late[a].to_numpy(),late[b].to_numpy())
  vals=dict(n=int(len(P)),r=r,null_mean=float(np.nanmean(nr)),null_sd=float(np.nanstd(nr,ddof=1)),
            null_min=float(np.nanmin(nr)),null_max=float(np.nanmax(nr)),early=re,late=rl)
  out[a+':'+name]=vals
  print(f'{name:38s} n={len(P):6d} r={r:+.3f} null={np.nanmean(nr):+.3f} sd={np.nanstd(nr,ddof=1):.3f} early={re:+.3f} late={rl:+.3f}')
with open('/workspace/axiom-zero/notes/cycle149/cyclones.json','w') as f:json.dump(out,f,indent=1)
