
import numpy as np, sys
from scipy.optimize import minimize
d=np.genfromtxt('silso_minmax.csv',delimiter=',',names=True)
tmin=d['ymin']+(d['mmin']-0.5)/12; tmax=d['ymax']+(d['mmax']-0.5)/12
def ratio(t):
    i=np.arange(len(t)); c=np.polyfit(i,t,1); r=t-np.polyval(c,i)
    return np.sum(r**2)/np.sum(np.diff(r)**2)  # Dicke: mean sq resid / mean sq successive diff (sums: N vs N-1 terms)
def ratio_ms(t):
    i=np.arange(len(t)); c=np.polyfit(i,t,1); r=t-np.polyval(c,i)
    return np.mean(r**2)/np.mean(np.diff(r)**2)
def rw_th(N): return (N+1)*(N**2-1)/(3*(5*N**2+6*N-3))
def ck_th(N): return (N**2-1)/(2*(N**2+2*N+3))
rng=np.random.default_rng(1)
# verify formulas by simulation (which normalisation matches?)
for N in [10,25,100]:
    rw=[ratio(np.cumsum(rng.normal(11,1,N))) for _ in range(20000)]
    ck=[ratio(11*np.arange(N)+rng.normal(0,1,N)) for _ in range(20000)]
    rw2=[ratio_ms(np.cumsum(rng.normal(11,1,N))) for _ in range(20000)]
    ck2=[ratio_ms(11*np.arange(N)+rng.normal(0,1,N)) for _ in range(20000)]
    print(f"N={N} RW sim sums {np.mean(rw):.3f} ms {np.mean(rw2):.3f} th {rw_th(N):.3f} | clock sim sums {np.mean(ck):.3f} ms {np.mean(ck2):.3f} th {ck_th(N):.3f}")
for name,t in [('max',tmax),('min',tmin)]:
    P=np.diff(t); N=len(t)
    r1=np.corrcoef(P[:-1],P[1:])[0,1]
    print(f"{name}: N={N} meanP {P.mean():.3f} sdP {P.std(ddof=1):.3f} Dicke(sums) {ratio(t):.3f} (ms {ratio_ms(t):.3f}) RWth {rw_th(N):.3f} clockth {ck_th(N):.3f} lag1 r(P) {r1:.3f}")
    # Monte Carlo null distributions for this N
    sdp=P.std(ddof=1)
    rw=np.array([ratio(np.cumsum(rng.normal(P.mean(),sdp,N))) for _ in range(50000)])
    ck=np.array([ratio(P.mean()*np.arange(N)+rng.normal(0,sdp/np.sqrt(2),N)) for _ in range(50000)])
    obs=ratio(t)
    print(f"   P_RW(ratio<=obs)={np.mean(rw<=obs):.4f}  P_clock(ratio>=obs)={np.mean(ck>=obs):.4f}  RW 5-95% {np.percentile(rw,[5,50,95]).round(2)} clock {np.percentile(ck,[5,50,95]).round(2)}")
    # state-space: t_i = c_i + e_i, c_i = c_{i-1} + mu + w_i ; w~N(0,q), e~N(0,s). periods P_i = mu + w_i + e_i - e_{i-1}: MA(1)
    def nll(th):
        mu,lq,ls=th; q=np.exp(lq); s=np.exp(ls); n=len(P)
        C=np.eye(n)*(q+2*s)+(np.eye(n,k=1)+np.eye(n,k=-1))*(-s)
        sign,ld=np.linalg.slogdet(C); x=P-mu
        return 0.5*([email redacted](C,x))
    best=min((minimize(nll,[P.mean(),np.log(a),np.log(b)],method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-6,'fatol':1e-8}) for a in [0.01,0.5,2] for b in [0.01,0.5,2]),key=lambda r:r.fun)
    mu,q,s=best.x[0],np.exp(best.x[1]),np.exp(best.x[2])
    # pure clock (q->0) and pure RW (s->0) constrained fits
    nl_ck=min(minimize(lambda th: nll([th[0],-30,th[1]]),[P.mean(),np.log(b)],method='Nelder-Mead').fun for b in [0.1,1,3])
    nl_rw=min(minimize(lambda th: nll([th[0],th[1],-30]),[P.mean(),np.log(a)],method='Nelder-Mead').fun for a in [0.1,1,3])
    print(f"   state-space ML: mu {mu:.3f} sd_walk {np.sqrt(q):.3f} yr sd_jitter {np.sqrt(s):.3f} yr  nll {best.fun:.3f}; clock-only nll {nl_ck:.3f} (2dNLL {2*(nl_ck-best.fun):.2f}); RW-only nll {nl_rw:.3f} (2dNLL {2*(nl_rw-best.fun):.2f})")
    # profile likelihood over walk sd
    prof=[]
    for sw in [0,0.1,0.2,0.3,0.5,0.7,1.0,1.5]:
        lq=np.log(sw**2) if sw>0 else -30
        f=min(minimize(lambda th: nll([th[0],lq,th[1]]),[P.mean(),np.log(b)],method='Nelder-Mead').fun for b in [0.1,1,3])
        prof.append((sw,round(2*(f-best.fun),2)))
    print("   profile sd_walk -> 2dNLL:",prof)
