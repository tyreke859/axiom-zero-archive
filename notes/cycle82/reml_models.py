
import sys, warnings; sys.path.insert(0,"/workspace/axiom-zero/notes/cycle81")
warnings.filterwarnings("ignore")
from load import *
from scipy.optimize import minimize
from scipy.special import gammaln
print("nino years", min(k[0] for k in N), max(k[0] for k in N), "aod", min(k[0] for k in A), max(k[0] for k in A), "gis", min(k[0] for k in T), max(k[0] for k in T))
def annual(endyear, start=1970):
    y,t,e,a=build(start=start,end=(endyear,11))
    yrs=np.floor(t).astype(int); U=np.unique(yrs)
    f=lambda v: np.array([v[yrs==u].mean() for u in U])
    return f(y),U+0.5,f(e),f(a)
Y,t,E,Aa=annual(2025); n=len(Y)
X0=np.column_stack([np.ones(n),t-2000,E,Aa])
i=np.arange(n); lagm=np.abs(i[:,None]-i[None,:])
def ar1(phi,v): return v*phi**lagm
def fdn(d,v):
    k=np.arange(n); rho=np.exp(gammaln(k+d)+gammaln(1-d)-gammaln(k-d+1)-gammaln(d)); return v*rho[lagm]
def cov(kind,p):
    if kind=='ar1': return ar1(np.tanh(p[1]),np.exp(2*p[0]))
    if kind=='ar1+slow': return ar1(np.tanh(p[1]),np.exp(2*p[0]))+ar1(np.exp(-1/p[3]),np.exp(2*p[2]))
    if kind=='fd': return fdn(0.49*np.tanh(p[1]),np.exp(2*p[0]))
def reml(X,S,y=Y):
    Si=np.linalg.inv(S); b=np.linalg.solve(X.T@Si@X,X.T@Si@y); r=y-X@b
    return -0.5*(r@Si@r+np.linalg.slogdet(S)[1]+np.linalg.slogdet(X.T@Si@X)[1]), b
def hingeX(tau): return np.column_stack([X0,np.clip(t-tau,0,None)])
# REML model comparison: linear vs hinge(2014) under each noise family
print("== REML (annual 1970-2025, ENSO+AOD); note REML across different X not strictly comparable -> also report ML")
def ml(X,S,y=Y):
    Si=np.linalg.inv(S); b=np.linalg.solve(X.T@Si@X,X.T@Si@y); r=y-X@b
    return -0.5*(r@Si@r+np.linalg.slogdet(S)[1])
res={}
for kind,inits in [('ar1',[[np.log(.08),.3]]),('fd',[[np.log(.08),.3],[np.log(.08),1.0]])]:
    for Xn,X in [('lin',X0),('hinge2014',hingeX(2014.5))]:
        best=min((minimize(lambda q:-ml(X,cov(kind,q)),q0,method='Nelder-Mead',options={'maxiter':4000}) for q0 in inits),key=lambda r:r.fun)
        q=best.x; par = np.tanh(q[1]) if kind=='ar1' else 0.49*np.tanh(q[1])
        res[(kind,Xn)]=-best.fun
        print(f" {kind:8s} {Xn:10s} ML {-best.fun:7.2f} sd {np.exp(q[0]):.3f} {'phi' if kind=='ar1' else 'd'} {par:.3f}")
for tau in (10,20,40):
    for Xn,X in [('lin',X0),('hinge2014',hingeX(2014.5))]:
        best=min((minimize(lambda q:-ml(X,cov('ar1+slow',list(q)+[tau])),q0,method='Nelder-Mead',options={'maxiter':4000}) for q0 in [[np.log(.07),.2,np.log(.02)],[np.log(.06),0,np.log(.06)]]),key=lambda r:r.fun)
        q=best.x; print(f" ar1+slow tau{tau} {Xn:10s} ML {-best.fun:7.2f} s1 {np.exp(q[0]):.3f} phi {np.tanh(q[1]):+.2f} s2 {np.exp(q[2]):.3f}")
np.save("/workspace/axiom-zero/notes/cycle82/annual.npy",np.column_stack([Y,t,E,Aa]))
