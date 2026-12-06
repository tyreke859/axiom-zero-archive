import json,numpy as np
from scipy import stats
S=json.load(open('storms2.json'))
yrs=np.arange(1990,2021)
for nm,f in (('long',lambda s:s['dur']>2),('short',lambda s:s['dur']<=2),('all',lambda s:True)):
    y=np.array([sum(1 for s in S if s['yr']==v and f(s)) for v in yrs],float)
    r=stats.linregress(yrs,y); print(nm,'1990-2020 slope %.3f/yr p %.3f mean %.2f'%(r.slope,r.pvalue,y.mean()))
