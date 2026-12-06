
import numpy as np, pandas as pd
from scipy.signal import butter, filtfilt
d=np.loadtxt('co2_mm_mlo.txt',comments='#'); yr=d[:,0].astype(int); t=d[:,2]; c=d[:,3]
X=[np.ones_like(t),t-1990,(t-1990)**2,(t-1990)**3]
for k in range(1,5): X+=[np.cos(2*np.pi*k*t),np.sin(2*np.pi*k*t)]
X=np.array(X).T; b,*_=np.linalg.lstsq(X,c,rcond=None); harm=X[:,4:]@b[4:]; res=c-X@b
fs=12.0 # per year
lo=1/(540/365.25); hi=1/(90/365.25)
bb,aa=butter(2,[lo/(fs/2),hi/(fs/2)],btype='band'); f=filtfilt(bb,aa,res)
s=harm+f
amp={y:s[yr==y].max()-s[yr==y].min() for y in range(1959,2026) if (yr==y).sum()==12}
A=pd.Series(amp); A.to_csv('amp_thoning.csv')
def gls(y0,y1):
    a=A.loc[y0:y1]; y=a.index.values.astype(float); v=a.values
    Xd=np.c_[np.ones_like(y),y-y.mean()]
    # iterate Cochrane-Orcutt / Prais-Winsten
    bt,*_=np.linalg.lstsq(Xd,v,rcond=None)
    for _ in range(50):
        r=v-Xd@bt; phi=np.sum(r[1:]*r[:-1])/np.sum(r[:-1]**2)
        P=np.eye(len(y)); 
        for i in range(1,len(y)): P[i,i-1]=-phi
        P[0,0]=np.sqrt(1-phi**2)
        Xs=P@Xd; vs=P@v; bt,*_=np.linalg.lstsq(Xs,vs,rcond=None)
    rs=vs-Xs@bt; s2=rs@rs/(len(y)-2); cov=s2*np.linalg.inv(Xs.T@Xs)
    ols=np.polyfit(y,v,1)[0]
    return bt[1]*10, np.sqrt(cov[1,1])*10, phi, ols*10
for y0,y1 in [(1959,2019),(1960,2019),(1986,2019),(1959,1985),(1959,2025),(1986,2025)]:
    sl,se,phi,ols=gls(y0,y1); print(f'{y0}-{y1}: GLS {sl:.3f} ± {se:.3f} ppm/dec (phi {phi:.2f}); OLS {ols:.3f}')
print(A.loc[[1959,1960,1970,1980,1990,2000,2010,2015,2016,2019,2023,2024,2025]].round(2).to_dict())
