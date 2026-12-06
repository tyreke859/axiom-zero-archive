
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(731)
N=40000; Bs=(10,30,100,300,1000,3000)
def gue_spacings():
    # Dumitriu-Edelman beta=2 tridiagonal, scaled so semicircle radius = 2 sqrt(N)
    d=rng.normal(0,np.sqrt(2),N); e=np.sqrt(rng.chisquare(2*np.arange(N-1,0,-1)))
    x=eigh_tridiagonal(d/np.sqrt(2),e/np.sqrt(2),eigvals_only=True)
    R=2*np.sqrt(N); y=np.clip(x/R,-1,1)
    F=N*(0.5+(y*np.sqrt(1-y*y)+np.arcsin(y))/np.pi)   # semicircle counting function
    a,b=int(0.3*N),int(0.7*N); return np.diff(F[a:b])
acc={B:[] for B in Bs}; vs=[]; ms=[]
for k in range(12):
    s=gue_spacings(); f=s**2; ms.append(s.mean()); vs.append(f.var())
    c=np.concatenate([[0],np.cumsum(f-f.mean())])
    for B in Bs: acc[B].append(np.var(c[B:]-c[:-B]))
print("mean spacing", np.round(np.mean(ms),4), "n per matrix", len(s))
vf=np.mean(vs)
print("GUE s^2 B*ratio:", {B: round(np.mean(acc[B])/vf,2) for B in Bs})

