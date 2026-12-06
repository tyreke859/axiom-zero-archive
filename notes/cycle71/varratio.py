
import numpy as np, gzip, time, sys
from scipy.linalg import eigvalsh_tridiagonal
rng=np.random.default_rng(71)
d0=np.load("../cycle70/gue_p0p1.npz"); sg=d0["s"]; p0=d0["p0"]; p1=d0["p1"]
Lam=1.573151; C=1.472107
bw=0.1; edges=np.arange(0,3.0001,bw); nb=len(edges)-1
fine=np.linspace(0,3,3001); k=100
ba=lambda f: np.array([np.interp(fine,sg,f,right=0)[i*k:(i+1)*k+1].mean() for i in range(nb)])
b0=ba(p0)
L=np.log(8.5e5/(2*np.pi)); Ne=L/np.sqrt(12*Lam); al=1+C/L
pred=ba(np.interp(al*sg,sg,p1,right=0))/Ne**2
# A = sum_b (emp_b - b0_b) w_b with w_b = pred/err^2 / norm ; err^2 = b0/(n bw)  -> per-spacing contribution
wb=pred/np.maximum(b0,1e-6); norm=np.sum(pred**2/np.maximum(b0,1e-6))
def gfun(s):
    idx=np.floor(s/bw).astype(int); out=np.zeros_like(s)
    ok=idx<nb; out[ok]=wb[idx[ok]]/bw
    return out/norm   # A = mean(g) - const
const=np.sum(b0*wb)/norm
def A_of(s): return gfun(s).mean()-const
def naive(n): return 1/np.sqrt(np.sum(pred**2/(np.maximum(b0,1e-6)/(n*bw))))
# zeros
z=np.loadtxt(gzip.open("../cycle70/zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)
s=np.diff(th(z)/np.pi+1)
sw=s[1000000:2000000]
print("check A on 1e6..2e6 window (per-spacing route):",round(A_of(sw),4))
g=gfun(sw); g=g-g.mean()
ac=[np.mean(g[:-j]*g[j:])/np.mean(g*g) for j in range(1,41)]
print("zeros: autocorr of g, lags1-6:",np.round(ac[:6],4)," sum lags1-40:",round(sum(ac),4))
print("zeros: predicted var ratio 1+2*sum rho =",round(1+2*sum(ac),4)," sd ratio",round(np.sqrt(max(1+2*sum(ac),0)),3))
# also autocorr of s itself
sc=sw-sw.mean(); print("zeros: corr(s_i,s_i+1)",round(np.mean(sc[:-1]*sc[1:])/np.var(sw),4))
for B in [20000,50000,100000]:
    As=[A_of(sw[i:i+B]) for i in range(0,len(sw)-B+1,B)]
    print(f"zeros blocks of {B}: n={len(As)} sd {np.std(As,ddof=1):.4f} naive {naive(B):.4f} ratio {np.std(As,ddof=1)/naive(B):.3f}")
idx=np.arange(len(sw)//20000)
for B in [5000,20000,50000]:
    As=np.array([A_of(sw[i:i+B]) for i in range(0,len(sw)-B+1,B)]); x=np.arange(len(As))
    r=As-np.polyval(np.polyfit(x,As,1),x)
    print(f"zeros detrended blocks {B}: sd {np.std(r,ddof=2):.4f} naive {naive(B):.4f} ratio {np.std(r,ddof=2)/naive(B):.3f}")

def gue_spacings(N,frac=0.4):
    dgn=rng.normal(0,np.sqrt(2),N); off=np.sqrt(rng.chisquare(2*np.arange(N-1,0,-1)))
    ev=eigvalsh_tridiagonal(dgn,off)/np.sqrt(2); x=np.clip(ev/(2*np.sqrt(N)),-1,1)
    F=N*(0.5+(x*np.sqrt(1-x**2)+np.arcsin(x))/np.pi); m=N//2; h=int(frac*N/2)
    return np.diff(F[m-h:m+h])
G=np.concatenate([gue_spacings(4000) for _ in range(500)])
cdf=np.cumsum(p0)*(sg[1]-sg[0]); cdf/=cdf[-1]; I=np.interp(rng.random(800000),cdf,sg)
Z=sw[:800000]; Zs=rng.permutation(Z)
funcs={"g(template)":gfun,"1[s<0.5]":lambda s:(s<0.5).astype(float),"1[s>1.5]":lambda s:(s>1.5).astype(float),"s^2":lambda s:s**2}
for name,f in funcs.items():
    for lab,S in [("zeros",Z),("zeros shuffled",Zs),("GUE N=4000",G),("iid p0",I)]:
        v=f(S); out=[]
        for B in [10,100,1000,10000]:
            m=v[:len(v)//B*B].reshape(-1,B).mean(1)
            out.append(round(float(np.var(m,ddof=1)/(np.var(v)/B)),3))
        print(f"{name:12s} {lab:15s} var ratio (block mean var / iid expectation) B=10,100,1e3,1e4: {out}")

