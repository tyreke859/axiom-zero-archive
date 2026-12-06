# Deterministic 1D Fokker-Planck solution of Jun et al. 2014 protocol (Eq.1 + Supp. Table II).
# Units as in cycle18/sim_jun.py: x in xm, t in tau0=(2xm)^2/D -> Dt=4, u=U/kT=4Eb(-g x^2/2 + x^4/4 - A f x).
# Scharfetter-Gummel fluxes, backward Euler. Reports mean work and per-stage entropy production
# Sigma_k = W_k - dF_neq,k with F_neq = <u> + <ln p> (kT=1); each Sigma_k >= 0 by the 2nd law.
import numpy as np, sys
from scipy.linalg import solve_banded
Eb=13.0; Dt=4.0
def gf(t,tau):
    s=t/tau
    if s<0.25: return 1-np.sin(2*np.pi*t/tau), 0.0
    if s<0.5:  return 0.0, 4*s-1
    if s<0.75: return 1-np.sin(2*np.pi*(t-tau/4)/tau), 1.0
    return 1.0, 4-4*s
def B(z):
    z=np.asarray(z,float); out=np.empty_like(z); sm=np.abs(z)<1e-8
    out[sm]=1-z[sm]/2; out[~sm]=z[~sm]/np.expm1(z[~sm]); return out
def run(tau,A,M=1201,L=2.2,steps=20000):
    x=np.linspace(-L,L,M); h=x[1]-x[0]
    def u(g,f): return 4*Eb*(-0.5*g*x**2+0.25*x**4-A*f*x)
    u0=u(1,0); p=np.exp(-(u0-u0.min())); p/=p.sum()*h
    dt=tau/steps; W=0.0; stages=[]; Wst=0.0
    def Fneq(p,uu): q=np.clip(p,1e-300,None); return np.sum(p*(uu+np.log(q)))*h
    g,f=gf(0,tau); uc=u(g,f); Fstart=Fneq(p,uc); Fprev=Fstart
    for n in range(steps):
        t1=(n+1)*dt; g1,f1=gf(min(t1,tau*(1-1e-12)),tau); un=u(g1,f1)
        dW=np.sum(p*(un-uc))*h; W+=dW; Wst+=dW
        # SG flux J_{i+1/2} = (D/h)[B(du) p_i - B(-du) p_{i+1}], du=u_{i+1}-u_i
        du=np.diff(un); c=Dt/h**2
        a_=c*B(du); b_=c*B(-du)   # J/h coefficients
        # dp_i/dt = (J_{i-1/2}-J_{i+1/2})/h
        diag=np.zeros(M); up=np.zeros(M); lo=np.zeros(M)
        diag[:-1]+=a_; diag[1:]+=b_
        up[1:]=-b_      # coefficient of p_{i+1} in row i
        lo[:-1]=-a_     # coefficient of p_{i-1} in row i
        ab=np.zeros((3,M)); ab[0]=up; ab[1]=1+dt*diag; ab[2]=lo
        ab[0]*=dt; ab[2]*=dt; ab[1]=1+dt*diag
        p=solve_banded((1,1),ab,p); p=np.clip(p,0,None); p/=p.sum()*h
        uc=un
        if any(abs(t1-k*tau/4)<dt/2 for k in (1,2,3,4)):
            globals().setdefault("PST",[]).append(p.copy()); Fn=Fneq(p,uc); stages.append((Wst,Fn-Fprev,Wst-(Fn-Fprev))); Fprev=Fn; Wst=0.0
    pr=np.sum(p[x>0])*h
    return W,Fprev-Fstart,stages,pr
if __name__=="__main__":
    A=float(sys.argv[2]); steps=int(sys.argv[3]) if len(sys.argv)>3 else 20000; M=int(sys.argv[4]) if len(sys.argv)>4 else 1201
    for tau in [float(s) for s in sys.argv[1].split(',')]:
        W,dF,st,pr=run(tau,A,M=M,steps=steps)
        S=W-dF
        print(f"A={A} tau={tau} steps={steps} M={M}: <W>={W:.4f} dF={dF:.4f} Sigma={S:.4f} tau*Sigma={tau*S:.3f} tau*(W-ln2)={tau*(W-np.log(2)):.3f} P(right)={pr:.4f} | stage tau*Sigma: "+" ".join(f"{tau*s[2]:.3f}" for s in st)+" | stage W: "+" ".join(f"{s[0]:.3f}" for s in st),flush=True)
