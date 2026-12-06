
import numpy as np, warnings
warnings.filterwarnings("ignore")
exec(open("/workspace/axiom-zero/notes/cycle82/lr_longmem.py").read().split("nrep=200")[0].split("print(\"observed")[0])
obs=LR(Y,'ar1')
def R_slow(s1,phi,s2,tau): return s1**2*phi**lagm+s2**2*np.exp(-lagm/tau)+1e-10*np.eye(n)
def mlS(X,S):
    Si=np.linalg.inv(S); b=np.linalg.solve(X.T@Si@X,X.T@Si@Y); r=Y-X@b; return -0.5*(r@Si@r+np.linalg.slogdet(S)[1]+n*np.log(2*np.pi))
from scipy.optimize import minimize
# best linear+slow ML for fixed s2, tau (free s1,phi) -> profile of ML vs s2; and LR test p under that null
best_lin=None
print("profile (linear X0), tau 20: s2 -> dML vs hinge2014+AR1 best (132.55 + const) and test-ar1 p")
Xh14=np.column_stack([X0,np.clip(t-2014.5,0,None)])
for tau in (20,):
  for s2 in (0.0,0.067,0.10,0.14,0.18,0.24):
    f=lambda q:-mlS(X0,R_slow(np.exp(q[0]),np.tanh(q[1]),s2,tau))
    r=minimize(f,[np.log(.06),.2],method='Nelder-Mead'); s1,phi=np.exp(r.x[0]),np.tanh(r.x[1])
    S=R_slow(s1,phi,s2,tau); Si=np.linalg.inv(S); b=np.linalg.solve(X0.T@Si@X0,X0.T@Si@Y)
    sims=[X0@b+np.linalg.cholesky(S)@rng.normal(size=n) for _ in range(120)]
    L=np.array([LR(y,'ar1') for y in sims]); p=(np.sum(L>=obs)+1)/121
    print(f" tau{tau} s2 {s2:.3f}: s1 {s1:.3f} phi {phi:+.2f} ML {-r.fun:.2f} lowfreq var share {s2**2/(s2**2+s1**2):.2f}  p {p:.3f}",flush=True)
# H32.3 out-of-sample: fit through 2022 with hinge year searched (AR1 GLS), predict 2023-25
m=t<2023
def fitsub(X,mask):
    Xs=X[mask]; ys=Y[mask]; nn=mask.sum(); li=np.abs(np.arange(nn)[:,None]-np.arange(nn)[None,:])
    best=None
    for phi in np.linspace(-0.5,0.95,146):
        R=phi**li/(1-phi**2); Lc=np.linalg.cholesky(R); Xw=np.linalg.solve(Lc,Xs); yw=np.linalg.solve(Lc,ys); b=np.linalg.lstsq(Xw,yw,rcond=None)[0]; rr=yw-Xw@b; s2=rr@rr/nn
        ll=-0.5*(nn*np.log(s2)+2*np.log(np.diag(Lc)).sum())
        if best is None or ll>best[0]: best=(ll,phi,b,s2)
    return best
for lab,tau in [("hinge2013",2013.5),("hinge2014",2014.5),("hinge2010",2010.5),("linear",None)]:
    X=X0 if tau is None else np.column_stack([X0,np.clip(t-tau,0,None)])
    ll,phi,b,s2=fitsub(X,m); pred=X[~m]@b; resid=Y[~m]-pred
    # last in-sample residual for AR(1) conditional forecast
    rlast=(Y[m]-X[m]@b)[-1]; cond=np.array([phi**(k+1)*rlast for k in range(3)])
    sd=np.sqrt(s2/(1-phi**2))
    print(f" {lab:10s} fit<=2022 phi {phi:.2f} sd {sd:.3f} post-slope {(b[1]+(b[-1] if tau else 0))*10:.3f} | obs-pred 2023-25: {np.round(resid,3)} (cond.{np.round(resid-cond,3)}) z {np.round((resid-cond)/sd,1)}")
# hinge searched on <=2022
bestt=None
for tau in np.arange(1985.5,2018.6,1.0):
    X=np.column_stack([X0,np.clip(t-tau,0,None)]); ll,phi,b,s2=fitsub(X,m)
    if bestt is None or ll>bestt[0]: bestt=(ll,tau,phi,b,s2)
print(" best hinge on <=2022:",bestt[1]-0.5,"post slope",round((bestt[3][1]+bestt[3][-1])*10,3))
