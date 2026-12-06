
import numpy as np, pandas as pd
df=pd.read_csv('amp.csv')
for col in ['B2','A','B1yr']:
    m=(df.year<=2019)&df[col].notna(); b=np.polyfit(df.year[m],df[col][m],1); print(col,'1960-2019 slope ppm/dec',round(b[0]*10,3))
# PDO
raw=open('pdo.txt').read().split('\n')
rows=[]
for l in raw:
    p=l.split()
    if len(p)==13 and p[0].isdigit():
        v=[float(x) for x in p[1:]]; v=[x if x<90 else np.nan for x in v]; rows.append((int(p[0]),np.nanmean(v)))
pdo=dict(rows)
df['pdo']=df.year.map(pdo)
for col in ['A','B1yr','B2']:
    m=df[col].notna()&df.pdo.notna(); y=df.year[m]; a=df[col][m]; r=a-np.polyval(np.polyfit(y,a,1),y)
    p=df.pdo[m]; rp=p-np.polyval(np.polyfit(y,p,1),y)
    print(col,'corr detrended amp vs annual PDO',round(np.corrcoef(r,rp)[0,1],2),'raw',round(np.corrcoef(a,p)[0,1],2),'n',m.sum())
