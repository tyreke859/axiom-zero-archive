
import numpy as np
d=np.load('../cycle45/c2_series.npz'); ym=d['ym']; an3=d['an3']; O=d['O']
yr=ym//12; mo=ym%12; t=yr+mo/12
fit=(yr>=1979)&(ym<=2025*12+10)
m=fit&~np.isnan(an3); p=np.polyfit(t[m],an3[m],1); y=an3-np.polyval(p,t)
S={}
for ln in open('sstoi.txt'):
    q=ln.split()
    if len(q)==10 and q[0].isdigit(): S[int(q[0])*12+int(q[1])-1]=[float(q[i]) for i in (3,5,7,9)]
def idx(j):
    a=np.array([S.get(k,[np.nan]*4)[j] for k in ym]); o=np.convolve(a,np.ones(3)/3,'same'); o[0]=o[-1]=np.nan
    o[np.isnan(np.convolve(np.isnan(a).astype(float),np.ones(3),'same')) | (np.convolve(np.isnan(a).astype(float),np.ones(3),'same')>0)]=np.nan
    return o
N12,N3,N4,N34=[idx(j) for j in range(4)]
al=np.where(N3*N4>0,0.4,0.0); NCT=N3-al*N4; NWP=N4-al*N3
np.savez('nino3m.npz',ym=ym,N12=N12,N3=N3,N4=N4,N34=N34,NCT=NCT,NWP=NWP,y=y,O=O)
i26=[np.where(ym==2026*12+k)[0][0] for k in (6,7,8)]
print('2026 JJA/JAS/ASO: y',np.round(y[i26],3),'ONI',O[i26],'N34',np.round(N34[i26],2),'N12',np.round(N12[i26],2),'N3',np.round(N3[i26],2),'N4',np.round(N4[i26],2),'NCT',np.round(NCT[i26],2),'NWP',np.round(NWP[i26],2))
lag=1
def L(x): z=np.roll(x,lag); z[:lag]=np.nan; return z
models={'ONI':[O],'N34':[N34],'N3+N4':[N3,N4],'NCT+NWP':[NCT,NWP],'N12+N34':[N12,N34],'N12+N3+N4':[N12,N3,N4],'N12':[N12],'N3':[N3],'N4':[N4]}
def run(name,Xs,excl=None,verbose=True):
    Xl=[L(x) for x in Xs]; mm=fit&(yr>=1982)&~np.isnan(y)
    for x in Xl: mm&=~np.isnan(x)
    if excl: mm&=~((ym>=excl[0])&(ym<=excl[1]))
    X=np.c_[np.ones(mm.sum()),*[x[mm] for x in Xl]]; b,*_=np.linalg.lstsq(X,y[mm],rcond=None)
    r=y[mm]-X@b; R2=1-(r**2).sum()/((y[mm]-y[mm].mean())**2).sum(); n=mm.sum(); k=X.shape[1]
    aic=n*np.log((r**2).sum()/n)+2*k
    X26=np.c_[np.ones(3),*[x[i26] for x in Xl]]; pr=X26@b
    if verbose: print(f'{name:10s} n={n} b={np.round(b[1:],3)} R2={R2:.3f} AIC={aic:.1f} sres={r.std():.3f} pred26={np.round(pr,3)} resid26={np.round(y[i26]-pr,3)}')
    return b,r,mm,pr
for k,v in models.items(): run(k,v)
print('--- drop Jun1997-Jun1998')
for k in ['ONI','N3+N4','NCT+NWP','N12+N34']: run(k,models[k],excl=(1997*12+5,1998*12+5))
print('--- drop 1982-83 (Jun82-Jun83)')
for k in ['ONI','N3+N4','NCT+NWP','N12+N34']: run(k,models[k],excl=(1982*12+5,1983*12+5))
# event table
print('events (peak 3-mo values; lag ignored):')
for y0,y1 in [(1982,1983),(1986,1988),(1991,1992),(1994,1995),(1997,1998),(2002,2003),(2009,2010),(2015,2016),(2023,2024),(2026,2026)]:
    s=(yr>=y0)&(yr<=y1)&(ym<=2026*12+8)
    f=lambda a: np.nanmax(np.where(s,a,np.nan))
    print(f' {y0}-{y1}: AAM {f(y):+.3f} ONI {f(O):+.2f} N12 {f(N12):+.2f} N3 {f(N3):+.2f} N4 {f(N4):+.2f} NCT {f(NCT):+.2f} NWP {f(NWP):+.2f}')

