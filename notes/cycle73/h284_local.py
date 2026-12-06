
import numpy as np, gzip
from scipy.stats import spearmanr, rankdata
z=np.loadtxt(gzip.open("../cycle72/zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1
def movvar(v,B):
    c=np.concatenate([[0],np.cumsum(v)]); m=(c[B:]-c[:-B])/B
    return np.var(m)/(np.var(v)/B)
s_all=np.diff(u)
ref=np.sort(s_all[1600000:2000000])
def localq(s,C):  # map each chunk of C spacings to common reference marginal (removes within-window marginal drift)
    out=np.empty_like(s)
    for a in range(0,len(s),C):
        c=s[a:a+C]; q=(rankdata(c)-0.5)/len(c); out[a:a+C]=np.quantile(ref,q)
    return out
print("A) B*ratio for s^2 after local marginal matching (chunks C)")
for name,i0 in [("low #1e4",10000),("high #1.6e6",1600000)]:
    s=s_all[i0:i0+400000]
    for C in (400000,20000,5000):
        m=localq(s,C)
        print(f"  {name} C={C:6d}:", np.round([B*movvar(m**2,B) for B in (100,300,1000,3000,10000)],2))
print("B) 22 x 90k windows, s^2 ratio at B=1000 with local matching C")
W=90000; starts=list(range(10000,2001000-W,W))
L=np.array([np.log(np.median(z[i0:i0+W])/(2*np.pi))/(2*np.pi*np.log(2)) for i0 in starts])
for C in (90000,10000,3000):
    col=np.array([movvar(localq(s_all[i0:i0+W],C)**2,1000) for i0 in starts])
    rho,p=spearmanr(L,col); rt,pt=spearmanr(L[4:],col[4:])
    print(f"  C={C:6d} first {col[0]:.4f} hi-mean {col[L>2.6].mean():.4f}±{col[L>2.6].std(ddof=1):.4f} rho {rho:+.2f} (p {p:.4f}) trimmed {rt:+.2f} (p {pt:.3f})")

