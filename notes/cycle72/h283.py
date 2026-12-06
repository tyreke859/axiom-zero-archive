
import numpy as np, gzip
from scipy.linalg import eigvalsh_tridiagonal
rng=np.random.default_rng(72)
z=np.loadtxt(gzip.open("zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1          # unfolded positions (mean spacing 1)
wins={"low #1e4-1e5":(10000,100000),"mid #4e5-4.9e5":(400000,490000),"high #1.91e6-2e6":(1910000,2000000)}
Bs=[1,3,10,30,100,300,1000]
def movvar(v,B):
    c=np.concatenate([[0],np.cumsum(v)]); m=(c[B:]-c[:-B])/B
    return np.var(m)/(np.var(v)/B)
def sigma2(x,L,n=200000):
    a=rng.uniform(x[0],x[-1]-L,n); cnt=np.searchsorted(x,a+L)-np.searchsorted(x,a)
    return np.var(cnt)
funcs={"s":lambda s:s,"s^2":lambda s:s**2,"1[s<0.5]":lambda s:(s<0.5)*1.,"1[s>1.5]":lambda s:(s>1.5)*1.}
res={}
for name,(i0,i1) in wins.items():
    x=u[i0:i1+1]; s=np.diff(x); tm=np.median(z[i0:i1])
    Lmax=np.log(tm/(2*np.pi))/(2*np.pi*np.log(2)); plateau=(np.log(np.log(tm/(2*np.pi)))+1.4009)/np.pi**2
    print(f"== {name}: t {z[i0]:.0f}-{z[i1]:.0f} (median {tm:.0f}), mean s {s.mean():.5f}, var s {s.var():.4f}, nn corr {np.corrcoef(s[:-1],s[1:])[0,1]:.3f}; Berry Lmax {Lmax:.2f}, plateau {plateau:.3f}")
    print("  Sigma2(L) L=1,3,10,30,100,1000:",[round(sigma2(x,L),3) for L in [1,3,10,30,100,1000]])
    print("  var of B-gap (sum of B spacings), B=",Bs,":",[round(float(np.var(x[B:]-x[:-B])),3) for B in Bs])
    for f,fn in funcs.items():
        r=[round(movvar(fn(s),B),4) for B in Bs]; res[(name,f)]=r
        print(f"  var ratio {f:9s} B={Bs}: {r}")
def gue(N=4000,frac=0.4):
    d=rng.normal(0,np.sqrt(2),N); o=np.sqrt(rng.chisquare(2*np.arange(N-1,0,-1)))
    ev=eigvalsh_tridiagonal(d,o)/np.sqrt(2); xx=np.clip(ev/(2*np.sqrt(N)),-1,1)
    F=N*(0.5+(xx*np.sqrt(1-xx**2)+np.arcsin(xx))/np.pi); m=N//2; h=int(frac*N/2); return F[m-h:m+h]
print("== GUE N=4000 (central 40%), 150 matrices, moving blocks within each matrix")
mats=[gue() for _ in range(150)]
for f,fn in funcs.items():
    out=[]
    for B in Bs[:-1]:
        num=[];vs=[]
        for X in mats:
            v=fn(np.diff(X)); c=np.concatenate([[0],np.cumsum(v)]); num.append((c[B:]-c[:-B])/B); vs.append(v)
        V=np.concatenate(vs); out.append(round(float(np.var(np.concatenate(num))/(np.var(V)/B)),4))
    print(f"  var ratio {f:9s} B={Bs[:-1]}: {out}")
print("  GUE nn corr:",round(float(np.mean([np.corrcoef(np.diff(X)[:-1],np.diff(X)[1:])[0,1] for X in mats])),4))
print("  GUE var of B-gap B=1,10,100:",[round(float(np.mean([np.var(X[B:]-X[:-B]) for X in mats])),3) for B in [1,10,100]])
