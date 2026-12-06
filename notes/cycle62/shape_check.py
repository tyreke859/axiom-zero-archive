
import numpy as np
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
from scipy.stats import norm, skew, kurtosis
T=trend_seas(31); R=A-T
for s,ms in seas.items():
    c=np.isin(mon,ms); print(s,'skew %.2f exkurt %.2f'%(skew(R[:,c].ravel()),kurtosis(R[:,c].ravel())))
x=np.linspace(-8,8,1601); lc=np.zeros_like(x); out=[]
for i in range(N):
    out.append(np.trapezoid(norm.pdf(x)*np.exp(lc),x)); lc+=norm.logcdf(x)
out=np.array(out); print('quadrature iid check max rel err', np.max(np.abs(out*np.arange(1,N+1)-1)))
# empirical vs gaussian: hi records in 1990-2025 by season, perm null
m=(Y>=1990); rng=np.random.default_rng(5)
obs=np.mean([recs(jit(X),1) for _ in range(10)],0)
for s,ms in seas.items():
    c=np.isin(mon,ms)
    Z=X[:,c]
    def rc(Z):
        cm=np.maximum.accumulate(Z,0); r=np.zeros_like(Z,bool); r[1:]=Z[1:]>cm[:-1]; return r.sum(1)
    o=np.mean([rc(jit(Z))[m].sum() for _ in range(10)])
    nl=[rc(jit((clim+T+R[rng.permutation(N)])[:,c]))[m].sum() for _ in range(200)]
    print(s,'1990-25 hi obs %.1f drift-perm null %.1f±%.1f iid %.1f'%(o,np.mean(nl),np.std(nl),c.sum()*(1/np.arange(1,N+1))[m].sum()))

