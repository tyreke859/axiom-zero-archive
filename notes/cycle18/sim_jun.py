# Overdamped Langevin simulation of Jun et al. 2014 full-erasure protocol (Eq.1 + Table II, A=0.5, Eb=13).
# Dimensionless: x in xm, t in tau0=(2xm)^2/D. dx = -4 du/dx dt + sqrt(8) dW, u=U/kT.
# Work: Sekimoto W = sum (du/dt) dt evaluated at current x (Ito-like, as in Jun Eq.2).
import numpy as np, sys, json
Eb=13.0; A=float(sys.argv[2]) if len(sys.argv)>2 else 0.5
def gf(t,tau):
    s=t/tau
    if s<0.25: return 1-np.sin(2*np.pi*t/tau), 0.0
    if s<0.5:  return 0.0, 4*s-1
    if s<0.75: return 1-np.sin(2*np.pi*(t-tau/4)/tau), 1.0
    return 1.0, 4-4*s
def u(x,g,f): return 4*Eb*(-0.5*g*x**2+0.25*x**4-A*f*x)
import os
def run(tau,N=20000,dt=float(os.environ.get("DT","1e-4")),seed=1):
    rng=np.random.default_rng(seed)
    # equilibrium start: sample from exp(-Eb(x^2-1)^2) by rejection on grid
    xs=np.linspace(-2,2,200001); p=np.exp(-Eb*(xs**2-1)**2); c=np.cumsum(p); c/=c[-1]
    x=np.interp(rng.random(N),c,xs)
    nsteps=int(round(tau/dt)); W=np.zeros(N)
    g,f=gf(0,tau)
    for n in range(nsteps):
        t1=(n+1)*dt
        g1,f1=gf(min(t1,tau-1e-12),tau)
        W+=u(x,g1,f1)-u(x,g,f)   # potential change at fixed x
        g,f=g1,f1
        force=-4*4*Eb*(-g*x+x**3-A*f)
        x=x+force*dt+np.sqrt(8*dt)*rng.standard_normal(N)
    return W.mean(), W.std()/np.sqrt(N), (x>0).mean()
res={}
taus=[float(s) for s in sys.argv[1].split(',')]
for tau in taus:
    m,se,pr=run(tau)
    res[tau]=(m,se,pr); print(f"A={A} tau={tau}: <W>={m:.4f}±{se:.4f} kT, excess={m-np.log(2):.4f}, tau*excess={tau*(m-np.log(2)):.3f}, P(right)={pr:.4f}",flush=True)
json.dump(res,open(f'sim_A{A}_'+sys.argv[1].replace(',','_')+os.environ.get('DT','')+'.json','w'),indent=1)
