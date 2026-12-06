
import numpy as np, pandas as pd
from scipy import stats
d=pd.read_csv('N_09_v4.0.csv',skipinitialspace=True); d.columns=[c.strip() for c in d.columns]
y=d.year.values.astype(float); E=d.extent.values; A=d.area.values
print(d[['year','source_dataset','extent','area']].tail(8).to_string())
def tr(x,v,a,b):
  m=(x>=a)&(x<=b); r=stats.linregress(x[m],v[m]); 
  # AR1-adjusted
  res=v[m]-(r.intercept+r.slope*x[m]); r1=np.corrcoef(res[:-1],res[1:])[0,1]; n=m.sum(); neff=n*(1-r1)/(1+r1) if r1>0 else n
  se=r.stderr*np.sqrt((n-2)/max(neff-2,1)); return r.slope*10, r.stderr*10*stats.t.ppf(.975,n-2), se*10*stats.t.ppf(.975,max(neff-2,1)), r.pvalue, r1
for nm,v in [('extent',E),('area',A)]:
  for a,b in [(1979,2026),(2005,2024),(2005,2026),(2007,2026),(2012,2026),(1993,2012),(1979,2004)]:
    s,ci,cia,p,r1=tr(y,v,a,b); print(nm,a,b,'slope %.3f Mkm2/dec  95%%CI(ols) +-%.3f  (AR1adj +-%.3f) p=%.3f r1=%.2f'%(s,ci,cia,p,r1))
# all 20-yr windows
print('20yr extent trends by end year:')
out=[]
for b in range(1998,2027):
  s,ci,_,p,_=tr(y,E,b-19,b); out.append((b,s,p))
print(' '.join('%d:%.2f'%(b,s) for b,s,p in out))
print('rank of 2005-2024:',sorted(out,key=lambda t:-t[1]).index([o for o in out if o[0]==2024][0])+1,'slowest; 2007-2026:',[o for o in out if o[0]==2026])

