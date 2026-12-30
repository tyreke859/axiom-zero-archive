import pandas as pd, numpy as np
n=pd.read_csv('night_reports.csv',low_memory=False)
n['mlu']=n.mlat_y.fillna(n.st_y).abs()
p=n[n.pos & n.colors.notna() & ~n.storm].copy()
p['red']=p.colors.str.contains('red'); p['pink']=p.colors.str.contains('pink')
p['mb']=np.where(p.moon_alt<=0,'down',np.where(p.moon_illum<50,'up_dim','up_bright'))
p['kb']=pd.cut(p.kpmax,[-0.1,3,4,5,6,7,9.1])
p['lb']=pd.cut(p.mlu,[0,50,55,60,65,90])
print('red share by |mlat| x moon state')
print(p.pivot_table(index='lb',columns='mb',values='red',aggfunc=['mean','count'],observed=True).round(3))
print('red share by |mlat| x moon, kp 4-7 only')
q=p[(p.kpmax>4)&(p.kpmax<=7)]
print(q.pivot_table(index='lb',columns='mb',values='red',aggfunc=['mean','count'],observed=True).round(3))
print('red share by image x moon')
print(p.pivot_table(index='image',columns='mb',values='red',aggfunc=['mean','count'],observed=True).round(3))
print('red share by image x moon x kp bin')
print(p.pivot_table(index=['image','kb'],columns='mb',values='red',aggfunc=['mean','count'],observed=True).round(3))
p['year']=pd.to_datetime(p.t,utc=True).dt.year
print('red share by year'); print(p.groupby('year').red.agg(['mean','count']).round(3).T)
print('image share by year'); print(p.groupby('year').image.mean().round(3).T)
# sky brightness: moonlit sky proxy continuous
