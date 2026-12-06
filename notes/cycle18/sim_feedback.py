# H9.2b test: Jun protocol (A=0.5, Eb=13) as a feedback-trap virtual potential:
# force updated every ts=10 ms (=ts/tau0 with tau0=15 s), computed from the position observed DELAY updates earlier,
# held constant between updates; work from Jun Eq.2 at observed update positions. No measurement noise (unknown).
import numpy as np, sys
import os
Eb=13.0; A=float(os.environ.get("A","0.5")); tau0=15.0; ts=0.010/tau0; sub=10; delay=int(sys.argv[2]) if len(sys.argv)>2 else 1
def gf(t,tau):
    s=t/tau
    if s<0.25: return 1-np.sin(2*np.pi*t/tau), 0.0
    if s<0.5:  return 0.0, 4*s-1
    if s<0.75: return 1-np.sin(2*np.pi*(t-tau/4)/tau), 1.0
    return 1.0, 4-4*s
def u(x,g,f): return 4*Eb*(-0.5*g*x**2+0.25*x**4-A*f*x)
rng=np.random.default_rng(3); N=20000
for tau in [float(s) for s in sys.argv[1].split(',')]:
    xs=np.linspace(-2,2,200001); p=np.exp(-Eb*(xs**2-1)**2); c=np.cumsum(p); c/=c[-1]
    x=np.interp(rng.random(N),c,xs); hist=[x.copy()]*(delay+1)
    nup=int(round(tau/ts)); W=np.zeros(N); g,f=gf(0,tau); dts=ts/sub
    for n in range(nup):
        xobs=x.copy(); hist=hist[1:]+[xobs]
        g1,f1=gf(min((n+1)*ts,tau-1e-12),tau)
        W+=u(xobs,g1,f1)-u(xobs,g,f)
        xd=hist[0]   # delayed observation
        F=-4*4*Eb*(-g1*xd+xd**3-A*f1)
        for k in range(sub):
            x=x+F*dts+np.sqrt(8*dts)*rng.standard_normal(N)
        g,f=g1,f1
    m=W.mean(); print(f"delay={delay} tau={tau}: <W>={m:.4f}±{W.std()/np.sqrt(N):.4f}, tau*(W-ln2)={tau*(m-np.log(2)):.3f}, P(right)={(x>0).mean():.4f}",flush=True)
