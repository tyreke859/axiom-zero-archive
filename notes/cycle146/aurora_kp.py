import pandas as pd, numpy as np
d=pd.read_csv('aurora_moon.csv',low_memory=False)
d['t']=pd.to_datetime(d.t,utc=True)
k=pd.read_csv('../cycle138/gfz_kp_ap_1932.txt',sep=r'\s+',comment='#',header=None)
k.columns=['Y','M','D','days','days_m','bsr','db']+[f'kp{i}' for i in range(1,9)]+[f'ap{i}' for i in range(1,9)]+['Ap','SN','f107o','f107a','DD']
k['date']=pd.to_datetime(dict(year=k.Y,month=k.M,day=k.D),utc=True)
rows=[]
for i in range(8):
    rows.append(pd.DataFrame({'t3':k.date+pd.Timedelta(hours=3*i),'kp':k[f'kp{i+1}'],'ap':k[f'ap{i+1}']}))
kp=pd.concat(rows).sort_values('t3')
d=d.sort_values('t')
d=pd.merge_asof(d,kp,left_on='t',right_on='t3',direction='backward')
# max kp over previous 6h too
kp2=kp.copy(); kp2['t3b']=kp2.t3+pd.Timedelta(hours=3)
d=pd.merge_asof(d,kp2[['t3b','kp']].rename(columns={'kp':'kp_prev'}),left_on='t',right_on='t3b',direction='backward')
d['kpmax']=d[['kp','kp_prev']].max(axis=1)
d.to_csv('aurora_moon_kp.csv',index=False)
print(d.kp.describe())
