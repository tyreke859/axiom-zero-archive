import pandas as pd, numpy as np
n=pd.read_csv('night_reports.csv',low_memory=False)
n['kb']=pd.cut(n.kpmax,[-0.1,3,4,5,6,7,8,9.1])
n['mb']=np.where(n.moon_alt<=0,'down',np.where(n.moon_illum<50,'up_dim','up_bright'))
s=n[~n.storm]
print('IMAGE share of reports, excl superstorms')
print(s.pivot_table(index='kb',columns='mb',values='image',aggfunc=['mean','count'],observed=True).round(3))
p=s[s.pos].copy()
print('IMAGE share among POSITIVE reports')
print(p.pivot_table(index='kb',columns='mb',values='image',aggfunc=['mean','count'],observed=True).round(3))
# no-image positive = naked eye? not necessarily. 
# colors: red presence among positives
for col in ['red','pink','gree','whit']:
    p[col]=p.colors.fillna('').str.contains(col)
pc=p[p.colors.notna()]
print('positives with color info',len(pc),'of',len(p))
for col in ['red','pink','whit','gree']:
    print('share reporting',col)
    print(pc.pivot_table(index='kb',columns='mb',values=col,aggfunc=['mean','count'],observed=True).round(3))
# types glow
pc=p[p.types.notna()].copy(); pc['glow']=pc.types.str.contains('glow'); pc['arcs']=pc.types.str.contains('arcs')
print('types glow share'); print(pc.pivot_table(index='kb',columns='mb',values='glow',aggfunc=['mean','count'],observed=True).round(3))
