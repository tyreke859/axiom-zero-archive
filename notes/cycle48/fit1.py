
import numpy as np
L=[l for l in open('slr_sla_gbl_free_all_66.csv') if not l.startswith('#') and not l.startswith('year')]
t=[];v=[];m=[]
for l in L:
    p=l.strip().split(',')
    vals=[(i,float(x)) for i,x in enumerate(p[1:]) if x!='']
    for i,x in vals: t.append(float(p[0])); v.append(x); m.append(i)
t=np.array(t);v=np.array(v);m=np.array(m)
names=['TP','J1','J2','J3','S6']
for i in range(5):
    s=m==i; print(names[i], s.sum(), t[s].min().round(3), t[s].max().round(3))
# overlap offsets
for i in range(4):
    a=m==i;b=m==i+1
    common=np.intersect1d(np.round(t[a],2),np.round(t[b],2))
    print('overlap',names[i],names[i+1],len(common))
# merged series: for each epoch use the newest mission available (cycle times may differ); simplest: mean of all missions by 10-day bin
bins=np.floor((t-1992.9)*36.5)  # ~10-day
ub=np.unique(bins)
T=np.array([t[bins==b].mean() for b in ub]); V=np.array([v[bins==b].mean() for b in ub])
np.save('merged.npy',np.vstack([T,V]))
print('merged n',len(T),T[0],T[-1])
def fit(T,V,t0=None):
    t0=T.mean() if t0 is None else t0
    x=T-t0; X=np.vstack([np.ones_like(x),x,x**2]).T
    c,res,_,_=np.linalg.lstsq(X,V,rcond=None)
    r=V-X@c
    return c,r,x,X
for lo,hi in [(1993,2018),(1993,2024),(1993,2025.2),(2000,2025.2)]:
    s=(T>=lo)&(T<hi)
    c,r,x,X=fit(T[s],V[s])
    # AR(1) inflated SE
    rho=np.corrcoef(r[:-1],r[1:])[0,1]; n=len(r)
    cov=np.linalg.inv(X.T@X)*r.var(ddof=3)
    neff=n*(1-rho)/(1+rho)
    se=np.sqrt(np.diag(cov)*n/neff)
    print(f'{lo}-{hi}: n={n} rate@mid {c[1]:.3f}±{se[1]:.3f} mm/yr accel 2c {2*c[2]:.4f}±{2*se[2]:.4f} mm/yr2 rho={rho:.2f} neff={neff:.0f}')
