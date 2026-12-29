#!/usr/bin/env python3
"""E180 LS-4 (H47.4) 'conserved slow drift' law for the inverse-Lindemann pattern: if the absolute slow (set-point) variance is
roughly fixed and only beat-to-beat jitter differs, log Λ(m) vs log CV has slope -2 (Λ = 1 + m·σ_slow²/σ_fast² approx).
Also Old Faithful: is the Λ plateau ~0.72 explained by short-lag correlations alone (1+2Σρ_k, k<=K)?"""
import numpy as np, json
B='/workspace/axiom-zero/notes/'
cv=[];L64=[];sl=[];sf=[]
for s in ['Y1','Y2','Y3','Y4','Y5','O1','O2','O3','O4','O5']:
    x=np.loadtxt(B+f'cycle141/data/fantasia_{s}.txt'); x=x[(x>0.3)&(x<2.0)]
    m=64; k=len(x)//m; blocks=x[:k*m].reshape(k,m)
    slow=blocks.mean(1).var()            # variance of 64-beat means (absolute, s^2)
    fast=np.diff(x).var()/2              # beat-to-beat jitter proxy (s^2)
    S=blocks.sum(1); lam=((S-m*x.mean())**2).mean()/(m*x.var())
    cv.append(x.std()/x.mean()); L64.append(lam); sl.append(slow); sf.append(fast)
    print(f'{s}: CV={cv[-1]:.3f} Λ64={lam:.2f} slow sd={np.sqrt(slow)*1000:.1f} ms  fast sd={np.sqrt(fast)*1000:.1f} ms  mean RR={x.mean():.3f}')
cv=np.array(cv);L64=np.array(L64);sl=np.array(sl);sf=np.array(sf)
b=np.polyfit(np.log(cv),np.log(L64),1); print('slope log Λ64 vs log CV = %.2f (conserved-slow-drift law predicts -2)'%b[0])
b2=np.polyfit(np.log(sf),np.log(L64),1); print('slope log Λ64 vs log fast-var = %.2f (law predicts -1)'%b2[0])
print('CV of slow sd across subjects %.2f vs CV of fast sd %.2f'%(np.std(np.sqrt(sl))/np.mean(np.sqrt(sl)),np.std(np.sqrt(sf))/np.mean(np.sqrt(sf))))
r=np.corrcoef(np.log(sl),np.log(sf))[0,1]; print('corr(log slow, log fast) = %.2f'%r)
# young vs old
print('young slow sd ms',np.round(np.sqrt(sl[:5])*1000,1),'old',np.round(np.sqrt(sl[5:])*1000,1))
print('young fast sd ms',np.round(np.sqrt(sf[:5])*1000,1),'old',np.round(np.sqrt(sf[5:])*1000,1))
# Old Faithful lag correlations within runs
t=np.load(B+'cycle142/geyser_Old_Faithful.npy'); dt=np.diff(t)/60; med=np.median(dt); ok=(dt>0.4*med)&(dt<1.8*med)
runs=[];cur=[]
for v,o in zip(dt,ok):
    if o: cur.append(v)
    else:
        if len(cur)>=2: runs.append(np.array(cur))
        cur=[]
mu=np.concatenate(runs).mean(); var=np.concatenate(runs).var()
rho=[]
for k in range(1,7):
    num=[];
    for r in runs:
        if len(r)>k: num.extend((r[:-k]-mu)*(r[k:]-mu))
    rho.append(np.mean(num)/var)
print('Old Faithful within-run rho_k k=1..6:',np.round(rho,3))
for K in (1,2,3,6): print(f'  1+2Σρ(k<=%d) = %.3f'%(K,1+2*sum(rho[:K])))
