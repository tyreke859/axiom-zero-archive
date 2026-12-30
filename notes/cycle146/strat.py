import pandas as pd, numpy as np
d=pd.read_csv('aurora_moon_kp.csv',low_memory=False)
d['pos']=d.see_aurora.astype(str).eq('True')
n=d[d.sun_alt<-12].copy()
n['kb']=pd.cut(n.kpmax,[-0.1,3,4,5,6,7,8,9.1])
n['mb']=np.where(n.moon_alt<=0,'down',np.where(n.moon_illum<50,'up_dim','up_bright'))
print('positive fraction by Kp bin x moon state (night, sun<-12)')
print(n.pivot_table(index='kb',columns='mb',values='pos',aggfunc=['mean','count'],observed=True).round(3))
# latitude of positive sightings
p=n[n.pos]
p['al']=p.st_y.abs()
print('median |lat| of positive sightings by Kp x moon')
print(p.pivot_table(index='kb',columns='mb',values='al',aggfunc=['median','count'],observed=True).round(2))
# counts of reports
print('report counts by Kp x moon')
print(n.pivot_table(index='kb',columns='mb',values='pos',aggfunc='count',observed=True))
