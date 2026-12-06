
import numpy as np
T0,V0=np.load('/workspace/axiom-zero/notes/cycle48/merged.npy')
s=(T0>=1993)&(T0<2025.2); T0=T0[s]; V0=V0[s]
knots=np.arange(1998.0,2020.01,0.25)
def ratio(T,V):
    n=len(T); x=T-T.mean()
    Xq=np.vstack([np.ones(n),x,x**2]).T
    rq=(([email redacted](Xq,V,rcond=None)[0])**2).sum()
    best=1e18;kb=None
    for k in knots:
        X=np.vstack([np.ones(n),x,np.maximum(T-k,0)]).T
        r=(([email redacted](X,V,rcond=None)[0])**2).sum()
        if r<best: best=r;kb=k
    return best/rq,kb
out=[]
for a in np.arange(1993.0,2022.75,0.5):
    m=~((T0>=a)&(T0<a+2.5)); r,k=ratio(T0[m],V0[m]); out.append((a,r,k))
for a,r,k in out: print(f'{a:.1f}-{a+2.5:.1f}: ratio {r:.3f} knot {k}')
rs=np.array([o[1] for o in out]); print('max ratio',rs.max(),'at',out[rs.argmax()][0],' 2nd max',np.sort(rs)[-2])
