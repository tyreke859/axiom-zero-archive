
import numpy as np
exec(open('dicke.py').read().split('rng=np.random')[0])
rng=np.random.default_rng(2)
def parts(t):
    i=np.arange(len(t)); c=np.polyfit(i,t,1); r=t-np.polyval(c,i); return np.sum(r**2),np.sum(np.diff(r)**2)
for N in [10,25]:
    a=np.array([parts(np.cumsum(rng.normal(0,1,N))) for _ in range(40000)]); b=np.array([parts(rng.normal(0,1,N)) for _ in range(40000)])
    print(N,"RW ratio of means (sums)",round(a[:,0].mean()/a[:,1].mean(),3),"x (N-1)/N",round(a[:,0].mean()/a[:,1].mean()*(N-1)/N,3),"th",round(rw_th(N),3),"| clock",round(b[:,0].mean()/b[:,1].mean(),3),round(b[:,0].mean()/b[:,1].mean()*(N-1)/N,3),"th",round(ck_th(N),3))
# subset: cycles 1-21 (to 1976, Gough-era SILSO list), and 1-24
for lo,hi in [(0,21),(0,24),(0,25),(4,25)]:
    for name,t in [('max',tmax),('min',tmin)]:
        tt=t[lo:hi]; P=np.diff(tt); N=len(tt); sdp=P.std(ddof=1)
        rw=np.array([ratio(np.cumsum(rng.normal(0,1,N))) for _ in range(20000)]); ck=np.array([ratio(rng.normal(0,1,N)) for _ in range(20000)])
        o=ratio(tt); print(f"cycles {lo+1}-{hi} {name}: N={N} ratio {o:.2f}  P_RW(<=) {np.mean(rw<=o):.3f}  P_clock(>=) {np.mean(ck>=o):.4f}  lag1 {np.corrcoef(P[:-1],P[1:])[0,1]:+.2f}")
# lag-1 null under clock: r(P) expected -0.5
ck=[np.corrcoef(np.diff(rng.normal(0,1,25))[:-1],np.diff(rng.normal(0,1,25))[1:])[0,1] for _ in range(1)]
r=[ (lambda P: np.corrcoef(P[:-1],P[1:])[0,1])(np.diff(rng.normal(0,1,25))) for _ in range(20000)]
r2=[ (lambda P: np.corrcoef(P[:-1],P[1:])[0,1])(rng.normal(0,1,24)) for _ in range(20000)]
print("lag1 under clock: mean",np.mean(r).round(3),"95% upper",np.percentile(r,97.5).round(3),"P(>= -0.085)",np.mean(np.array(r)>=-0.085).round(4),"| under RW mean",np.mean(r2).round(3),"2.5-97.5%",np.percentile(r2,[2.5,97.5]).round(2))
