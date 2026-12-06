
import numpy as np, gzip
z=np.loadtxt(gzip.open("../cycle72/zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1
def acsum(v,Ks):
    v=v-v.mean(); n=len(v); F=np.fft.rfft(v,2*n); ac=np.fft.irfft(F*np.conj(F))[:n]/np.arange(n,0,-1); r=ac/ac[0]
    cs=1+2*np.cumsum(r[1:]); return [cs[K-1] for K in Ks], r[1:4]
def movvar(v,B):
    c=np.concatenate([[0],np.cumsum(v)]); m=(c[B:]-c[:-B])/B
    return np.var(m)/(np.var(v)/B)
Ks=[10,100,300,1000,3000]
for name,i0,W in [("low #1e4",10000,400000),("high #1.6e6",1600000,400000)]:
    s=np.diff(u[i0:i0+W+1]); t=np.median(z[i0:i0+W]); Lm=np.log(t/(2*np.pi))/(2*np.pi*np.log(2))
    b=np.polyfit(s,s**2,1); r=s**2-np.polyval(b,s)
    print(f"{name} t~{t:.0f} Lmax {Lm:.2f}")
    for fn,v in [("s^2",s**2),("resid s^2 | s",r),("s",s)]:
        cs,r13=acsum(v,Ks)
        print(f"  {fn:14s} 1+2sum rho_k, K={Ks}: {np.round(cs,4)}  rho1-3 {np.round(r13,3)}")
        print(f"  {'':14s} B*ratio  B={[100,300,1000,3000,10000]}: {np.round([B*movvar(v,B) for B in (100,300,1000,3000,10000)],3)}")

