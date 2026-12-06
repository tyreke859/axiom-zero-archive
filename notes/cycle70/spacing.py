
import numpy as np, gzip, json, sys
from numpy.polynomial.legendre import leggauss
# --- constants: Lambda, C (BBLM 2006 eq 18-19), recomputed
g0=0.5772156649015329; g1=-0.0728158454836767  # Stieltjes gamma0, gamma1
sv=np.ones(20_000_000,bool); sv[:2]=False
for i in range(2,int(20_000_000**0.5)+1):
    if sv[i]: sv[i*i::i]=False
P=np.nonzero(sv)[0].astype(float)
lp=np.log(P)
c0=np.sum(lp**2/(P-1)**2); Q=np.sum(lp**3/(P-1)**2)
# tail estimate via PNT: sum_{p>X} log^k p/p^2 ~ int log^{k-1} x / x^2 dx
X=2e7; tail2=(np.log(X)+1)/X; tail3=(np.log(X)**2+2*np.log(X)+2)/X
Lam=g0**2+2*g1+c0; C=Q/Lam
print("c0",c0,"+tail~",tail2," Q",Q,"+tail~",tail3)
print("Lambda",Lam,"(+tail",Lam+tail2,") C",C,"(+tail",(Q+tail3)/(Lam+tail2),")")
Lam=Lam+tail2; Q=Q+tail3; C=Q/Lam
# --- Fredholm: E(s) for kernel K0 + eps*K1
xg,wg=leggauss(40)
def E(s,eps=0.0):
    x=(xg+1)*s/2; w=wg*s/2
    d=x[:,None]-x[None,:]
    K0=np.sinc(d)  # sin(pi d)/(pi d)
    K1=(np.pi*d/6)*np.sin(np.pi*d)
    K=K0+eps*K1
    M=np.eye(len(x))-np.sqrt(w)[:,None]*K*np.sqrt(w)[None,:]
    return np.linalg.det(M)
h=0.002
sg=np.arange(0,4.0+h,h)
def pdens(eps):
    Ev=np.array([E(s,eps) if s>0 else 1.0 for s in sg])
    p=np.gradient(np.gradient(Ev,h),h)
    return p
p0=pdens(0.0); e=1e-3
p1=(pdens(e)-pdens(-e))/(2*e)
print("p0 norm",np.trapezoid(p0,sg)," mean",np.trapezoid(sg*p0,sg)," p1 int",np.trapezoid(p1,sg), "p1 first moment", np.trapezoid(sg*p1,sg))
np.savez("gue_p0p1.npz",s=sg,p0=p0,p1=p1)
# --- zeros & unfolding
z=np.loadtxt(gzip.open("zeros6.gz"))
def Nsm(t):
    th=t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
    return th/np.pi+1
x=Nsm(z)
print("check unfolding: mean x - n over all", np.mean(x-np.arange(1,len(z)+1)))
s=np.diff(x); tm=0.5*(z[1:]+z[:-1])
edges=np.arange(0,3.0+1e-9,0.05); cen=0.5*(edges[1:]+edges[:-1])
out={}
for lo,hi in [(1000,100000),(100000,500000),(500000,1000000),(1000000,2001051)]:
    ss=s[lo:hi]; tt=tm[lo:hi]
    L=np.log(tt/(2*np.pi)); Ne=L/np.sqrt(12*Lam); al=1+C/L
    H,_=np.histogram(ss,edges); n=len(ss); emp=H/(n*0.05); err=np.sqrt(H)/(n*0.05)
    # binned p0 and per-zero averaged prediction (subsample zeros for speed)
    def binavg(f): 
        fi=np.interp(np.linspace(0,3,3001),sg,f); 
        return np.array([fi[i*50:(i+1)*50+1].mean() for i in range(60)])
    b0=binavg(p0)
    idx=np.linspace(0,n-1,400).astype(int)
    pred=np.mean([binavg(np.interp(al[i]*sg,sg,p1,right=0))/Ne[i]**2 for i in idx],axis=0)
    pred_noal=np.mean([binavg(p1)/Ne[i]**2 for i in idx],axis=0)
    d=emp-b0
    A=np.sum(d*pred/err**2)/np.sum(pred**2/err**2); Ae=1/np.sqrt(np.sum(pred**2/err**2))
    chi0=np.sum((d/err)**2); chiA1=np.sum(((d-pred)/err)**2); chiA=np.sum(((d-A*pred)/err)**2)
    print(f"window {lo}-{hi}: t {tt[0]:.0f}-{tt[-1]:.0f}, n={n}, Neff {Ne.mean():.3f}, alpha {al.mean():.4f}, mean s {ss.mean():.5f}, var s {ss.var():.4f}")
    print(f"   chi2 vs GUE {chi0:.1f}/60 ; vs BBLM {chiA1:.1f} ; amplitude fit A={A:.3f}+-{Ae:.3f} chi2 {chiA:.1f}; no-alpha chi2 {np.sum(((d-pred_noal)/err)**2):.1f}")
    out[f"{lo}"]=dict(cen=cen.tolist(),d=d.tolist(),err=err.tolist(),pred=pred.tolist())
json.dump(out,open("windows.json","w"))
