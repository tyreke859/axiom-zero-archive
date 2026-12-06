
import numpy as np, pandas as pd
rng=np.random.default_rng(50)
d=pd.read_csv('N_09_v4.0.csv',skipinitialspace=True); d.columns=[c.strip() for c in d.columns]
y=d.year.values.astype(float); E=d.extent.values; n=len(y)
X=np.c_[np.ones(n),y-y.mean()]
b=np.linalg.lstsq(X,E,rcond=None)[0]; res=E-X@b; sd=res.std(ddof=2); r1=np.corrcoef(res[:-1],res[1:])[0,1]
print('full linear slope %.3f/dec resid sd %.3f r1 %.2f'%(b[1]*10,sd,r1))
def slope(x,v): return np.polyfit(x,v,1)[0]*10
def hinge_rss(v,knots=range(1990,2017)):
  best=(np.inf,None); lin=np.sum(([email redacted](X,v,rcond=None)[0])**2)
  for k in knots:
    H=np.c_[X,np.maximum(y-k,0)]; r=[email redacted](H,v,rcond=None)[0]; s=np.sum(r**2)
    if s<best[0]: best=(s,k)
  return best[0]/lin,best[1],lin
obs_last=slope(y[-20:],E[-20:]); obs_max=max(slope(y[i:i+20],E[i:i+20]) for i in range(n-19))
ratio,kn,_=hinge_rss(E); print('obs last20 %.3f, obs least-negative any20 %.3f, hinge ratio %.3f knot %d'%(obs_last,obs_max,ratio,kn))
# also hinge with continuous change to zero slope after knot? report hinge slope after knot
H=np.c_[X,np.maximum(y-kn,0)]; c=np.linalg.lstsq(H,E,rcond=None)[0]; print('hinge: pre slope %.3f post slope %.3f /dec'%(c[1]*10,(c[1]+c[2])*10))
def ar1(nn,phi,s):
  e=np.zeros(nn); e[0]=rng.normal()*s
  for t in range(1,nn): e[t]=phi*e[t-1]+rng.normal()*s*np.sqrt(1-phi**2)
  return e
for phi in [0.0,0.19,0.4]:
  N=4000; cl=cm=ch=0
  for _ in range(N):
    v=X@b+ar1(n,phi,sd)
    cl+= slope(y[-20:],v[-20:])>=obs_last
    cm+= max(slope(y[i:i+20],v[i:i+20]) for i in range(n-19))>=obs_max
    ch+= hinge_rss(v)[0]<=ratio
  print('phi %.2f: P(last20 slope>=obs)=%.4f  P(any20 >=obs)=%.4f  P(hinge ratio<=obs)=%.4f'%(phi,cl/N,cm/N,ch/N))
# quadratic null check and residual from straight line in recent years
print('mean resid 2007-2026 %.3f, 1997-2006 %.3f'%(res[y>=2007].mean(),res[(y>=1997)&(y<=2006)].mean()))

