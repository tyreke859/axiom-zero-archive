
import numpy as np
d=np.load('../cycle45/c2_series.npz'); ym=d['ym']; an3=d['an3']; O=d['O']
yr=ym//12; mo=ym%12; t=yr+mo/12
fit=(yr>=1979)&(ym<=2025*12+10)
m=fit&~np.isnan(an3); p=np.polyfit(t[m],an3[m],1); y=an3-np.polyval(p,t)
rng=np.random.default_rng(46)
def design(o,form):
    if form=='lin': return np.c_[np.ones_like(o),o]
    if form=='quad': return np.c_[np.ones_like(o),o,o**2]
    if form=='hinge0': return np.c_[np.ones_like(o),o,np.maximum(o,0)]
    if form=='hinge1': return np.c_[np.ones_like(o),o,np.maximum(o-1,0)]
res={}
for lag in [0,1,2]:
    Ol=np.roll(O,lag); mm=fit&~np.isnan(y)&~np.isnan(Ol); mm[:lag]=False
    idx=np.where(mm)[0]; X0=Ol[idx]; Y0=y[idx]; n=len(idx)
    i26=[np.where(ym==2026*12+k)[0][0] for k in (6,7,8)]
    for form in ['lin','quad','hinge0','hinge1']:
        X=design(X0,form); beta,*_=np.linalg.lstsq(X,Y0,rcond=None)
        r=Y0-X@beta; rss=(r**2).sum(); k=X.shape[1]
        aic=n*np.log(rss/n)+2*k
        # moving block bootstrap of coefficient on nonlinear term
        B=2000; L=24; cs=[]
        if form!='lin':
            for _ in range(B):
                st=rng.integers(0,n-L,size=n//L+1); ii=np.concatenate([np.arange(s,s+L) for s in st])[:n]
                bb,*_=np.linalg.lstsq(X[ii],Y0[ii],rcond=None); cs.append(bb[-1])
            cs=np.array(cs); ci=np.percentile(cs,[2.5,97.5]); pneg=(cs<=0).mean()
        else: ci=(np.nan,np.nan); pneg=np.nan
        X26=design(Ol[i26],form); pred=X26@beta
        s=f'lag{lag} {form:6s} beta={np.round(beta,3)} AIC={aic:.1f} nl CI=[{ci[0]:+.3f},{ci[1]:+.3f}] P(nl<=0)={pneg:.3f} | JJA/JAS/ASO26 obs {np.round(y[i26],3)} pred {np.round(pred,3)} resid {np.round(y[i26]-pred,3)}'
        print(s)
        # share of 12-mo mean change explained (window end Oct2025 -> Oct2026), using monthly anomalies? use an3-based monthly y
        res[(lag,form)]=(beta,)
# leave-one-event-out for quad lag1: does convexity survive dropping each strong event?
Ol=np.roll(O,1); mm=fit&~np.isnan(y)&~np.isnan(Ol); mm[:1]=False
for drop in [None,(1982,1983),(1997,1998),(2015,2016)]:
    k=mm.copy()
    if drop: k&=~((yr>=drop[0])&(yr<=drop[1]))
    X=design(Ol[k],'quad'); b,*_=np.linalg.lstsq(X,y[k],rcond=None)
    print('drop',drop,'quad coef',round(b[2],4),'lin',round(b[1],3))
# El Nino seasons only: residual from linear fit vs ONI among ONI>0.5
X=design(Ol[mm],'lin'); b,*_=np.linalg.lstsq(X,y[mm],rcond=None); r=y[mm]-X@b; o=Ol[mm]
for lo,hi in [(-3,-0.5),(-0.5,0.5),(0.5,1.5),(1.5,4)]:
    s=(o>=lo)&(o<hi); print(f'ONI[{lo},{hi}) n={s.sum()} mean resid {r[s].mean():+.3f} sd {r[s].std():.3f}')
# event table: peak ONI, peak AAM y, during each El Nino
print('events:')
for y0,y1 in [(1982,1983),(1986,1988),(1991,1992),(1994,1995),(1997,1998),(2002,2003),(2009,2010),(2015,2016),(2023,2024),(2026,2026)]:
    s=(yr>=y0)&(yr<=y1)&~np.isnan(y)&(ym<=2026*12+8)
    i=np.nanargmax(np.where(s,y,-9)); j=np.nanargmax(np.where(s,O,-9))
    print(f' {y0}-{y1}: ONI max {O[j]:+.2f} ({yr[j]}-{mo[j]+1:02d}) AAM(detr) max {y[i]:+.3f} ({yr[i]}-{mo[i]+1:02d}) ratio {y[i]/O[j]:.3f}')

