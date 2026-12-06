
import numpy as np, pandas as pd
d=np.loadtxt('co2_mm_mlo.txt',comments='#')
yr,mo,t,co2,ndays=d[:,0].astype(int),d[:,1].astype(int),d[:,2],d[:,3],d[:,5]
print('N months',len(t),'range',t[0],t[-1],'interp(ndays<0 & yr>=1974.4)',np.sum((ndays<0)&(t>1974.4)))
# Method B: sliding 3-yr windows centred on each calendar year: quadratic + 2 harmonics
def fitwin(tc,half=1.5,nh=2):
    m=(t>=tc-half)&(t<tc+half)
    tt=t[m]-tc; X=[np.ones_like(tt),tt,tt**2]
    for k in range(1,nh+1): X+= [np.cos(2*np.pi*k*tt),np.sin(2*np.pi*k*tt)]
    X=np.array(X).T; b,*_=np.linalg.lstsq(X,co2[m],rcond=None)
    ph=np.linspace(0,1,1000,endpoint=False); s=np.zeros_like(ph)
    for k in range(1,nh+1): s+=b[1+2*k]*np.cos(2*np.pi*k*ph)+b[2+2*k]*np.sin(2*np.pi*k*ph)
    return s.max()-s.min(), m.sum()
rows=[]
for y in range(1960,2026):
    aB,n=fitwin(y+0.5)
    aB3,_=fitwin(y+0.5,nh=3)
    aB1,_=fitwin(y+0.5,half=0.5+1e-9, nh=2) # single year, quadratic
    rows.append((y,aB,aB3,aB1,n))
# Method A: residual from 25-month centered moving avg (approx), per-year max-min
s=pd.Series(co2); trend=s.rolling(25,center=True).mean()
# better: 2x12 then 24 -> use 13-term centred (2x12) MA
ma=s.rolling(12).mean().rolling(2).mean().shift(-6)
res=co2-ma.values
A={}
for y in range(1960,2026):
    m=(yr==y); r=res[m]
    if np.isfinite(r).sum()==12: A[y]=np.nanmax(r)-np.nanmin(r)
df=pd.DataFrame(rows,columns=['year','B2','B3','B1yr','n']); df['A']=df.year.map(A)
df.to_csv('amp.csv',index=False)
print(df.iloc[::5].round(2).to_string(index=False))
def trend(y,a,label):
    m=np.isfinite(a); y=y[m];a=a[m]
    b=np.polyfit(y,a,1); r=a-np.polyval(b,y); phi=np.corrcoef(r[:-1],r[1:])[0,1]
    n=len(y); se=np.sqrt(np.sum(r**2)/(n-2)/np.sum((y-y.mean())**2)); neff=n*(1-phi)/(1+phi)
    se2=se*np.sqrt((n-2)/max(neff-2,1))
    f0=np.polyval(b,y[0]); f1=np.polyval(b,y[-1])
    print(f'{label}: slope {b[0]*10:.3f} ppm/dec ±{1.96*se2*10:.3f} (AR1 phi {phi:.2f}), fitted {y[0]} {f0:.2f} -> {y[-1]} {f1:.2f} = {100*(f1/f0-1):+.1f}%  ; rel slope {100*b[0]*10/a.mean():.2f}%/dec')
for c in ['B2','B3','B1yr','A']: trend(df.year.values.astype(float),df[c].values,c)
for lo,hi in [(1960,1990),(1990,2025),(1960,2000),(2000,2025),(1975,2025)]:
    m=(df.year>=lo)&(df.year<=hi); trend(df.year[m].values.astype(float),df.B2[m].values,f'B2 {lo}-{hi}')
