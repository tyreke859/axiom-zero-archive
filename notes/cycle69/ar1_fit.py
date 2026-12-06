
import numpy as np, csv
from scipy.optimize import minimize
rows=list(csv.DictReader(open('/workspace/axiom-zero/notes/cycle68/silso_minmax.csv')))
tmin=np.array([int(r['ymin'])+(int(r['mmin'])-0.5)/12 for r in rows])
tmax=np.array([int(r['ymax'])+(int(r['mmax'])-0.5)/12 for r in rows])
def reml(t,V):
  try:
    return _reml(t,V)
  except Exception:
    return 1e10
def _reml(t,V):
    N=len(t); X=np.column_stack([np.ones(N),np.arange(N)])
    L=np.linalg.cholesky(V); Li=np.linalg.inv(L)
    Xs=Li@X; ys=Li@t
    beta=np.linalg.lstsq(Xs,ys,rcond=None)[0]; r=ys-Xs@beta
    XtVX=Xs.T@Xs
    return 0.5*(2*np.sum(np.log(np.diag(L)))+np.linalg.slogdet(XtVX)[1]+r@r)
def V_ar(N,s,rho,se=0.0):
    rho=float(np.clip(rho,-0.9999,0.9999)); i=np.arange(N); return s**2/(1-rho**2)*rho**np.abs(i[:,None]-i[None,:])+se**2*np.eye(N)
def V_rw(N,sw,se):
    i=np.arange(N)+1; return sw**2*np.minimum(i[:,None],i[None,:])+se**2*np.eye(N)+1e-9*np.eye(N)
def fit(f,x0):
    best=None
    for x in x0:
        r=minimize(f,x,method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-8,'maxiter':4000})
        if best is None or r.fun<best.fun: best=r
    return best
out={}
for name,t in [('max',tmax),('min',tmin)]:
    N=len(t)
    # walk + iid
    frw=lambda p: reml(t,V_rw(N,np.exp(p[0]),np.exp(p[1])))
    rw=fit(frw,[[0,0],[0.5,-2],[-1,0.5]])
    # clock + iid only
    fck=lambda p: reml(t,V_ar(N,np.exp(p[0]),0.0))
    ck=fit(fck,[[0],[1]])
    # clock + AR1 (rho in (-1,1) via tanh)
    far=lambda p: reml(t,V_ar(N,np.exp(p[0]),np.tanh(p[1])))
    ar=fit(far,[[0,0],[0,1.5],[0,3],[0.5,-0.5]])
    # profile over rho
    prof=[]
    for rho in [0,0.3,0.5,0.6,0.7,0.8,0.85,0.9,0.95,0.98,0.99]:
        r=fit(lambda p: reml(t,V_ar(N,np.exp(p[0]),rho)),[[0],[1],[-1]])
        prof.append((rho,r.fun))
    # clock + AR1 + iid
    far3=lambda p: reml(t,V_ar(N,np.exp(p[0]),np.tanh(p[1]),np.exp(p[2])))
    ar3=fit(far3,[[0,1,-1],[0,2,-0.5],[-0.5,2.5,0]])
    print(f"== {name} N={N}")
    print(f" REML NLL  walk+iid {rw.fun:.3f} (sw {np.exp(rw.x[0]):.2f}, se {np.exp(rw.x[1]):.2f})")
    print(f"           clock+iid {ck.fun:.3f}  2dNLL vs walk {2*(ck.fun-rw.fun):.2f}")
    rho=np.tanh(ar.x[1]); s=np.exp(ar.x[0])
    print(f"           clock+AR1 {ar.fun:.3f}  rho {rho:.3f} innov sd {s:.2f} stat sd {s/np.sqrt(max(1-rho**2,1e-12)):.2f} 2dNLL vs walk {2*(ar.fun-rw.fun):.2f}")
    rho3=np.tanh(ar3.x[1]); print(f"           clock+AR1+iid {ar3.fun:.3f} rho {rho3:.3f} s {np.exp(ar3.x[0]):.2f} se {np.exp(ar3.x[2]):.2f}")
    m=min(p[1] for p in prof)
    print("  profile 2dNLL(rho) rel. to best AR1:", ", ".join(f"{r}:{2*(v-ar.fun):.2f}" for r,v in prof))
    out[name]=dict(rw=rw,ar=ar)
np.save('/workspace/axiom-zero/notes/cycle69/fits.npy',np.array([0]))
