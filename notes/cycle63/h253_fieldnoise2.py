
import numpy as np
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
rng=np.random.default_rng(634)
m=(Y>=1990)
T=trend_seas(31); R=A-T; sd=R.std(0)
w=0.07; ps=0.99; pf=(0.765-w*ps)/(1-w)
def ar(p):
    e=rng.standard_normal((N,365)); F=np.empty_like(e); F[:,0]=e[:,0]
    for j in range(1,365): F[:,j]=p*F[:,j-1]+np.sqrt(1-p**2)*e[:,j]
    return F
F=np.sqrt(1-w)*ar(pf)+np.sqrt(w)*ar(ps)
for lag in [1,2,5,10,20]: print('model lag',lag,'acf %.3f'%np.corrcoef(F[:,:-lag].ravel(),F[:,lag:].ravel())[0,1])
vals=[]
for s in range(24):
    F=(np.sqrt(1-w)*ar(pf)+np.sqrt(w)*ar(ps))*sd
    vals.append(np.mean([recs(clim+T+F[rng.permutation(N)],1)[m].sum() for _ in range(30)]))
vals=np.array(vals)
print('2-component Gaussian fields: permutation-mean across fields %.1f sd %.1f (min %.1f max %.1f); P(>=169.6) %.3f'%(vals.mean(),vals.std(),vals.min(),vals.max(),(vals>=169.6).mean()))

