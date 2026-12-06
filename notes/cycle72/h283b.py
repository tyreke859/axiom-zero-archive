
import numpy as np, gzip
rng=np.random.default_rng(722)
z=np.loadtxt(gzip.open("zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1
def movvar(v,B):
    c=np.concatenate([[0],np.cumsum(v)]); m=(c[B:]-c[:-B])/B
    return np.var(m)/(np.var(v)/B)
funcs={"s^2":lambda s:s**2,"1[s<0.5]":lambda s:(s<0.5)*1.,"1[s>1.5]":lambda s:(s>1.5)*1.,"s":lambda s:s}
W=90000; starts=list(range(10000,2001000-W,W))
rows=[]
for i0 in starts:
    s=np.diff(u[i0:i0+W+1]); tm=np.median(z[i0:i0+W]); Lm=np.log(tm/(2*np.pi))/(2*np.pi*np.log(2))
    rows.append([tm,Lm]+[movvar(f(s),B) for f in funcs.values() for B in (100,1000)])
R=np.array(rows)
names=[f"{k}@{B}" for k in funcs for B in (100,1000)]
print("windows:",len(R)," Lmax range",R[:,1].min().round(2),R[:,1].max().round(2))
from scipy.stats import spearmanr
for j,n in enumerate(names):
    col=R[:,2+j]; rho,p=spearmanr(R[:,1],col)
    b=np.polyfit(R[:,1],col,1)
    hi=col[R[:,1]>2.6]
    print(f"{n:12s} first {col[0]:.4f} | windows Lmax>2.6: mean {hi.mean():.4f} sd {hi.std(ddof=1):.4f} (n={len(hi)}) | spearman vs Lmax {rho:+.2f} p {p:.3f} | slope/unit Lmax {b[0]:+.4f}")
np.savetxt("h283b_windows.txt",R,header="t_median Lmax "+" ".join(names))
# low-height split: #1e3-1e4 too short for B=1000; use B=100 on 9k windows
print("-- small windows (9000 spacings), B=100 only")
for i0 in [1000,10000,100000,1000000,1990000]:
    s=np.diff(u[i0:i0+9001]); tm=np.median(z[i0:i0+9000])
    print(f"  start #{i0}: t~{tm:.0f} Lmax {np.log(tm/(2*np.pi))/(2*np.pi*np.log(2)):.2f}", {k:round(movvar(f(s),100),3) for k,f in funcs.items()})
# CUE nn spacing correlation (no unfolding needed)
def cue(N):
    Zm=(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))/np.sqrt(2)
    Q,Rr=np.linalg.qr(Zm); Q=Q*(np.diag(Rr)/abs(np.diag(Rr)))
    a=np.sort(np.angle(np.linalg.eigvals(Q))); s=np.diff(np.concatenate([a,[a[0]+2*np.pi]]))*N/(2*np.pi); return s
for N in (50,200):
    cs=[];ss=[]
    for _ in range(int(40000/N)):
        s=cue(N); ss.append(s); cs.append(np.mean((s-1)*(np.roll(s,-1)-1)))
    S=np.concatenate(ss); print(f"CUE N={N}: nn spacing corr {np.mean(cs)/np.var(S):.4f} (var s {np.var(S):.4f}, n spacings {len(S)})")
