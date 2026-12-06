
import numpy as np
d=np.load('aam_monthly.npz'); ym=d['ym']; mot=d['mot']; mass=d['mass']
seas=['DJF','JFM','FMA','MAM','AMJ','MJJ','JJA','JAS','ASO','SON','OND','NDJ']
oni={}
for ln in open('../cycle44/oni.txt'):
    p=ln.split()
    if len(p)==4 and p[0] in seas: oni[int(p[1])*12+seas.index(p[0])]=float(p[3])
# drop incomplete Nov 2026
keep=ym<2026*12+10; ym=ym[keep]; mot=mot[keep]
mo=ym%12; yr=ym//12
clim=np.array([mot[(mo==m)&(yr>=1991)&(yr<=2020)].mean() for m in range(12)])
anom=mot-clim[mo]
an3=np.convolve(anom,np.ones(3)/3,'same'); an3[0]=an3[-1]=np.nan  # centred 3-mo, like ONI
O=np.array([oni.get(k,np.nan) for k in ym])
def runmean(x,w):
    out=np.full_like(x,np.nan)
    h=w//2
    for i in range(len(x)):
        lo,hi=max(0,i-h),min(len(x),i+h+1); out[i]=np.nanmean(x[lo:hi])
    return out
variants={'raw':an3,'detrend':None,'hp85':an3-runmean(an3,85)}
t=yr+mo/12
fit=(yr>=1979)&(ym<=2025*12+10)
m=fit&~np.isnan(an3)
p=np.polyfit(t[m],an3[m],1); variants['detrend']=an3-np.polyval(p,t)
print('linear trend of AAM motion anomaly ms/decade',p[0]*10)
Oh=O-runmean(O,85)
for name,y in variants.items():
    print('==',name)
    for lag in range(0,7):
        Ol=np.roll(O if name!='hp85' else Oh,lag)  # AAM at month i vs ONI at i-lag
        mm=fit&~np.isnan(y)&~np.isnan(Ol); mm[:lag]=False
        r=np.corrcoef(Ol[mm],y[mm])[0,1]; b,c=np.polyfit(Ol[mm],y[mm],1)
        res=y[mm]-(b*Ol[mm]+c); s=res.std()
        line=f' lag{lag} r={r:.2f} slope={b:.3f} ms/K sres={s:.3f} n={mm.sum()}'
        # 2026 check
        for k,lab in [(2026*12+6,'JJA26'),(2026*12+7,'JAS26'),(2026*12+8,'ASO26')]:
            i=np.where(ym==k)[0]
            if len(i) and not np.isnan(y[i[0]]):
                pred=b*Ol[i[0]]+c; line+=f' {lab} obs {y[i[0]]:+.3f} pred {pred:+.3f} z {(y[i[0]]-pred)/s:+.1f}'
        print(line)
# big events: peak anomaly and peak ONI
print('event peaks (raw an3 / ONI):')
for y0,y1 in [(1982,1983),(1986,1988),(1991,1992),(1997,1998),(2009,2010),(2015,2016),(2023,2024),(2026,2026)]:
    s=(yr>=y0)&(yr<=y1)&~np.isnan(an3)
    i=np.nanargmax(np.where(s,an3,-9)); j=np.nanargmax(np.where(s,O,-9))
    print(f' {y0}-{y1}: AAM max {an3[i]:+.3f} at {yr[i]}-{mo[i]+1:02d}; ONI max {O[j]:+.2f} at {yr[j]}-{mo[j]+1:02d}')
print('2026 monthly raw anom:', ' '.join(f'{mo[i]+1}:{anom[i]:+.2f}' for i in np.where(yr==2026)[0]))
print('2025 monthly raw anom:', ' '.join(f'{mo[i]+1}:{anom[i]:+.2f}' for i in np.where(yr==2025)[0]))
np.savez('c2_series.npz',ym=ym,anom=anom,an3=an3,O=O)
