
import numpy as np, pandas as pd
from scipy.signal import butter, filtfilt
rows=[l.split() for l in open('co2_brw_surface-insitu_1_ccgg_MonthlyData.txt') if l.startswith('BRW')]
df=pd.DataFrame([(int(r[1]),int(r[2]),float(r[10]),int(r[12]),float(r[17]),r[18]) for r in rows],columns=['y','m','v','n','ih','qc'])
bad=(df.v<0)|(df.qc.str[0]!='.')
print('months',len(df),'missing/rejected',bad.sum(), 'first',df.y.iloc[0],df.m.iloc[0],'last',df.y.iloc[-1],df.m.iloc[-1])
print('intake heights', df.groupby('ih').y.agg(['min','max']).to_dict())
print('low-n months (<10):', df[(df.n<10)&~bad][['y','m','n']].values.tolist()[:20])
df.loc[bad,'v']=np.nan
t=df.y+(df.m-0.5)/12; c=df.v.interpolate().values
miss_by_year=df[bad].groupby('y').size().to_dict(); print('missing by year',miss_by_year)
t=t.values; yr=df.y.values
X=[np.ones_like(t),t-2000,(t-2000)**2,(t-2000)**3]
for k in range(1,5): X+=[np.cos(2*np.pi*k*t),np.sin(2*np.pi*k*t)]
X=np.array(X).T; b,*_=np.linalg.lstsq(X,c,rcond=None); harm=X[:,4:]@b[4:]; res=c-X@b
fs=12.0; lo=1/(540/365.25); hi=1/(90/365.25)
bb,aa=butter(2,[lo/(fs/2),hi/(fs/2)],btype='band'); s=harm+filtfilt(bb,aa,res)
A=pd.Series({y:s[yr==y].max()-s[yr==y].min() for y in range(1974,2026) if (yr==y).sum()==12})
# simple estimator: max-min of residual from 2x12 centred MA, per calendar year (raw, with interpolation)
ma=pd.Series(c).rolling(13,center=True,win_type=None).mean()  # approx; use 2x12
w=np.r_[0.5,np.ones(11),0.5]/12; ma=np.convolve(c,w,mode='same'); r=c-ma
B=pd.Series({y:r[yr==y].max()-r[yr==y].min() for y in range(1974,2026) if (yr==y).sum()==12})
A.to_csv('brw_amp_thoning.csv'); B.to_csv('brw_amp_ma.csv')
def gls(S,y0,y1):
    a=S.loc[y0:y1]; y=a.index.values.astype(float); v=a.values
    Xd=np.c_[np.ones_like(y),y-y.mean()]; bt,*_=np.linalg.lstsq(Xd,v,rcond=None)
    for _ in range(50):
        rr=v-Xd@bt; phi=np.clip(np.sum(rr[1:]*rr[:-1])/np.sum(rr[:-1]**2),-0.9,0.9)
        P=np.eye(len(y))
        for i in range(1,len(y)): P[i,i-1]=-phi
        P[0,0]=np.sqrt(1-phi**2); Xs=P@Xd; vs=P@v; bt,*_=np.linalg.lstsq(Xs,vs,rcond=None)
    rs=vs-Xs@bt; s2=rs@rs/(len(y)-2); cov=s2*np.linalg.inv(Xs.T@Xs)
    return bt[1]*10,np.sqrt(cov[1,1])*10,phi,bt[0]
for nm,S in [('Thoning',A),('MA',B)]:
    for y0,y1 in [(1974,2025),(1974,1985),(1986,2025),(1974,2019),(1986,2019)]:
        sl,se,phi,mu=gls(S,y0,y1); print(f'{nm} {y0}-{y1}: {sl:.3f} ± {se:.3f} ppm/dec phi {phi:.2f}')
    yy=S.index.values.astype(float); fit=np.polyfit(yy,S.values,1)
    print(nm,'fitted 1975 -> 2025', round(np.polyval(fit,1975),2), round(np.polyval(fit,2025),2), f'{100*(np.polyval(fit,2025)/np.polyval(fit,1975)-1):.1f}%')
print('Thoning amps', A.loc[[1974,1980,1985,1990,2000,2010,2015,2020,2023,2024,2025]].round(2).to_dict())

print('MA amps', B.loc[[1974,1980,1985,1990,2000,2010,2015,2020,2025]].round(2).to_dict())
