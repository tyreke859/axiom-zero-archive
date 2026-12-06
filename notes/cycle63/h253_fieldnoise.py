
import numpy as np
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
rng=np.random.default_rng(633)
m=(Y>=1990)
T=trend_seas(31); R=A-T; sd=R.std(0); Zs=R/sd
flat=Zs.ravel()  # year-major, consecutive days
for lag in [1,2,5,10,20]:
    print('lag',lag,'acf %.3f'%np.corrcoef(Zs[:,:-lag].ravel(),Zs[:,lag:].ravel())[0,1])
phi=np.corrcoef(Zs[:,:-1].ravel(),Zs[:,1:].ravel())[0,1]
def field():
    e=rng.standard_normal((N,365)); F=np.empty_like(e); F[:,0]=e[:,0]
    for j in range(1,365): F[:,j]=phi*F[:,j-1]+np.sqrt(1-phi**2)*e[:,j]
    return F*sd
vals=[]
for s in range(24):
    F=field(); vals.append(np.mean([recs(clim+T+F[rng.permutation(N)],1)[m].sum() for _ in range(30)]))
vals=np.array(vals)
print('AR(1) phi=%.3f Gaussian fields: permutation-mean across fields %.1f sd %.1f (min %.1f max %.1f); empirical A ~169.6, D 137.2'%(phi,vals.mean(),vals.std(),vals.min(),vals.max()))
print('fraction of fields with permutation mean >= 169.6: %.3f'%(vals>=169.6).mean())

