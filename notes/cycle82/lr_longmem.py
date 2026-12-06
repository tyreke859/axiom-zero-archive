
import numpy as np, warnings, time
warnings.filterwarnings("ignore")
from scipy.optimize import minimize_scalar
from scipy.special import gammaln
D=np.load("/workspace/axiom-zero/notes/cycle82/annual.npy"); Y,t,E,Aa=D.T; n=len(Y)
rng=np.random.default_rng(822)
X0=np.column_stack([np.ones(n),t-2000,E,Aa]); i=np.arange(n); lagm=np.abs(i[:,None]-i[None,:])
taus=np.arange(1985.5,2021.6,1.0)
Xh=[np.column_stack([X0,np.clip(t-tau,0,None)]) for tau in taus]
def R_ar1(phi): return phi**lagm/(1-phi**2)
def R_fd(d):
    k=np.arange(n); return np.exp(gammaln(k+d)+gammaln(1-d)-gammaln(k-d+1)-gammaln(d))[lagm]
def conc_ml(X,R,y):
    L=np.linalg.cholesky(R); Xw=np.linalg.solve(L,X); yw=np.linalg.solve(L,y)
    b=np.linalg.lstsq(Xw,yw,rcond=None)[0]; r=yw-Xw@b; s2=r@r/n
    return -0.5*(n*np.log(s2)+2*np.log(np.diag(L)).sum()+n)
def prof(X,y,fam):
    if fam=='ar1': f=lambda p:-conc_ml(X,R_ar1(p),y); r=minimize_scalar(f,bounds=(-0.9,0.97),method='bounded')
    else: f=lambda d:-conc_ml(X,R_fd(d),y); r=minimize_scalar(f,bounds=(-0.45,0.49),method='bounded')
    return -r.fun, r.x
def LR(y,fam):
    l0,_=prof(X0,y,fam); best=max(prof(X,y,fam)[0] for X in Xh); return 2*(best-l0)
obs={f:LR(Y,f) for f in ('ar1','fd')}
print("observed LR (hinge searched 1985-2021):",{k:round(v,2) for k,v in obs.items()})
# null models fitted to data under linear X0
def sim_from(R,s2,b,nrep):
    L=np.linalg.cholesky(R*s2); return [X0@[email redacted](size=n) for _ in range(nrep)]
def fit_null(fam):
    ll,p=prof(X0,Y,fam); R=R_ar1(p) if fam=='ar1' else R_fd(p)
    L=np.linalg.cholesky(R); Xw=np.linalg.solve(L,X0); yw=np.linalg.solve(L,Y); b=np.linalg.lstsq(Xw,yw,rcond=None)[0]; r=yw-Xw@b
    return R,r@r/n,b,p
nulls={}
for fam in ('ar1','fd'):
    R,s2,b,p=fit_null(fam); nulls[fam]=(R,s2,b); print(f"null {fam}: param {p:.3f} innov-scale {np.sqrt(s2):.4f}")
# ar1+slow nulls from reml_models.py (linear fits): tau 20: s1 .061 phi .20 s2 .067; tau40: .061 .21 .087; plus stronger ones
def R_slow(s1,phi,s2,tau): return s1**2*phi**lagm+s2**2*np.exp(-lagm/tau)
for (s1,phi,s2,tau) in [(0.061,0.20,0.067,20),(0.061,0.21,0.087,40),(0.055,0.2,0.10,20),(0.05,0.2,0.12,20)]:
    S=R_slow(s1,phi,s2,tau); Si=np.linalg.inv(S); b=np.linalg.solve(X0.T@Si@X0,X0.T@Si@Y); nulls[f"slow s2={s2} tau={tau}"]=(S,1.0,b)
nrep=200
t0=time.time()
for name,(R,s2,b) in nulls.items():
    sims=sim_from(R,s2,b,nrep)
    out=[]
    for fam in ('ar1','fd'):
        L=np.array([LR(y,fam) for y in sims]); out.append(f"test-{fam}: p {(np.sum(L>=obs[fam])+1)/(nrep+1):.3f} (95th {np.percentile(L,95):.1f})")
    print(f"null {name:22s} | "+" | ".join(out), f"[{time.time()-t0:.0f}s]",flush=True)
