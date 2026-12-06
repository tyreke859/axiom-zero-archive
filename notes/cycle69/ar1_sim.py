
import numpy as np
exec(open('ar1_fit.py').read().split('out={}')[0])
rng=np.random.default_rng(69)
def ratio(t):
    i=np.arange(len(t)); r=t-np.polyval(np.polyfit(i,t,1),i); return np.sum(r**2)/np.sum(np.diff(r)**2)
def ar_path(N,rho,s=1.0):
    u=np.empty(N); u[0]=rng.normal(0,s/np.sqrt(1-rho**2))
    for k in range(1,N): u[k]=rho*u[k-1]+rng.normal(0,s)
    return u
print("Dicke ratio under clock+AR1 (N=25): P(R>=obs) for max 1.09, min 2.22; median")
for rho in [0,0.3,0.5,0.6,0.7,0.8,0.9,0.95]:
    R=np.array([ratio(ar_path(25,rho)) for _ in range(20000)])
    print(f" rho {rho}: median {np.median(R):.2f}  P(>=1.09) {np.mean(R>=1.09):.3f}  P(>=2.22) {np.mean(R>=2.22):.3f}")
def lr(t):
    N=len(t)
    rw=fit(lambda p: reml(t,V_rw(N,np.exp(p[0]),np.exp(p[1]))),[[0,0],[0.5,-2]])
    ar=fit(lambda p: reml(t,V_ar(N,np.exp(p[0]),np.tanh(p[1]))),[[0,1.5],[0,3]])
    return 2*(ar.fun-rw.fun)  # negative favours AR1-clock
print("Discrimination: 2(NLL_AR1clock - NLL_walk); negative favours clock")
for N in [25,84]:
    for lab,gen in [("walk sw1.16",lambda N: np.cumsum(rng.normal(0,1.16,N))),("AR1 rho.915 s1.12",lambda N: ar_path(N,0.915,1.12)),("AR1 rho.66 s1.75",lambda N: ar_path(N,0.66,1.75))]:
        v=np.array([lr(11*np.arange(N)+gen(N)) for _ in range(120)])
        print(f" N={N} truth {lab}: median {np.median(v):+.2f}  frac<0 {np.mean(v<0):.2f}  frac<-2 {np.mean(v<-2):.2f} frac>+2 {np.mean(v>2):.2f}")
