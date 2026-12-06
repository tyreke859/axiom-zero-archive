
import numpy as np
d=np.load('c2_series.npz'); ym=d['ym']; an3=d['an3']; O=d['O']; anom=d['anom']
yr=ym//12; mo=ym%12
txt=open('qbo.u30.index').read().split('\n')
q={}
blk=0
for ln in txt:
    p=ln.split()
    if p and p[0]=='YEAR': blk+=1; continue
    if blk==1 and p and p[0].isdigit() and len(p[0])==4:
        y=int(p[0])
        for k,v in enumerate(p[1:13]):
            try:
                f=float(v)
                if abs(f)<900: q[y*12+k]=f
            except: pass
    if blk>1: break
Q=np.array([q.get(k,np.nan) for k in ym])
Q3=np.convolve(np.nan_to_num(Q),np.ones(3)/3,'same')
print('QBO last:', [(k//12,k%12+1,q[k]) for k in sorted(q)[-6:]])
Ol=np.roll(O,1)
fit=(yr>=1979)&(ym<=2025*12+10)
for qlag in [0,3,6]:
    Qx=np.roll(Q3,qlag)
    m=fit&~np.isnan(an3)&~np.isnan(Ol)&~np.isnan(np.roll(Q,qlag)); m[:8]=False
    X=np.c_[Ol[m],Qx[m],np.ones(m.sum())]
    beta,*_=np.linalg.lstsq(X,an3[m],rcond=None)
    pr=X@beta; r2=1-((an3[m]-pr)**2).sum()/((an3[m]-an3[m].mean())**2).sum()
    s=(an3[m]-pr).std()
    out=f'qlag{qlag}: b_oni={beta[0]:.3f} b_qbo={beta[1]*10:.3f} ms per 10 m/s R2={r2:.2f} sres={s:.3f}'
    for k,lab in [(2026*12+6,'JJA'),(2026*12+7,'JAS'),(2026*12+8,'ASO')]:
        i=np.where(ym==k)[0][0]
        if not np.isnan(Q[i-qlag]):
            p=beta[0]*Ol[i]+beta[1]*Qx[i]+beta[2]; out+=f' {lab} obs {an3[i]:+.2f} pred {p:+.2f}'
    print(out)
# ONI-only R2
m=fit&~np.isnan(an3)&~np.isnan(Ol); m[:1]=False
r=np.corrcoef(Ol[m],an3[m])[0,1]; print('ONI-only R2', round(r*r,2))
# annual-mean change check: mean of monthly anom Nov25-Oct26 minus Nov24-Oct25
def win(y1,m1):
    e=y1*12+m1-1; s=e-11; sel=(ym>=s)&(ym<=e); return sel
b,c=np.polyfit(Ol[m],an3[m],1)
for lab,(y1,m1) in [('end Oct26',(2026,10)),('end Oct25',(2025,10))]:
    sel=win(y1,m1); print(lab,'obs mean anom %+.3f'%anom[sel].mean(),' ONI-pred %+.3f'%np.nanmean(b*Ol[sel]+c))
# effective dof: lag-1 autocorr of residuals
res=an3[m]-(b*Ol[m]+c); ac=[np.corrcoef(res[:-L],res[L:])[0,1] for L in (1,3,6,12)]
print('resid autocorr lags 1,3,6,12:',np.round(ac,2))
# rank of 2026 JAS residual among all fit-period residuals
i=np.where(ym==2026*12+7)[0][0]; r26=an3[i]-(b*Ol[i]+c)
print('JAS26 resid %.3f; fraction of 1979-2025 months with resid >= that: %.4f'%(r26,(res>=r26).mean()))
print('months with resid>=0.20:',[f'{ym[m][j]//12}-{ym[m][j]%12+1:02d}' for j in np.where(res>=0.2)[0]])
