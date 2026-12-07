import numpy as np, gzip, sys
from scipy.linalg import eigvalsh_tridiagonal
rng=np.random.default_rng(851)
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1; n=np.arange(1,len(z)+1); dl=u-n   # counting residual at each zero (approx -S(t)-1/2 shift)
S=np.unique(np.round(np.geomspace(2,4000,26)/2).astype(int)*2)
def haarF(x,S):
    c=np.concatenate([[0],np.cumsum(x)]); out=[]
    for s in S:
        h=s//2; i=np.arange(0,len(x)-s+1)
        a=(c[i+h]-c[i])/h; b=(c[i+s]-c[i+h])/h; out.append(np.sqrt(np.mean((b-a)**2)))
    return np.array(out)
def locslope(F):
    return np.diff(np.log(F))/np.diff(np.log(S))
def sstar(F):
    ls=locslope(F); mid=np.sqrt(S[1:]*S[:-1]); k=np.where(ls< -0.25)[0]
    return mid[k[0]] if len(k) else np.nan
def fitslope(F,lo,hi):
    m=(S>=lo)&(S<=hi); return np.polyfit(np.log(S[m]),np.log(F[m]),1)[0]
print('mean delta',dl.mean().round(3),'sd',dl.std().round(3))
W=90000; res=[]
for i0 in np.linspace(10000,len(z)-W-1,8).astype(int):
    x=dl[i0:i0+W]; F=haarF(x,S); tm=np.median(z[i0:i0+W]); Lmax=np.log(tm/(2*np.pi))/(2*np.pi*np.log(2))
    res.append((tm,Lmax,sstar(F),fitslope(F,30,1000)))
    print(f"t~{tm:9.0f} Lmax {Lmax:.2f} s*={sstar(F):6.1f} slope[30,1000]={fitslope(F,30,1000):+.3f} F(2)={F[0]:.3f} locslopes={np.round(locslope(F),2)[:14].tolist()}")
r=np.array(res); print('s* ratio high/low',(r[-1,2]/r[0,2]).round(3),' Lmax ratio',(r[-1,1]/r[0,1]).round(3), ' Spearman s* vs t', np.corrcoef(np.argsort(np.argsort(r[:,0])),np.argsort(np.argsort(r[:,2])))[0,1].round(2))
def gue(N=4000,frac=0.5):
    d=rng.normal(0,np.sqrt(2),N); o=np.sqrt(rng.chisquare(2*np.arange(N-1,0,-1)))
    ev=eigvalsh_tridiagonal(d,o)/np.sqrt(2); xx=np.clip(ev/(2*np.sqrt(N)),-1,1)
    Fu=N*(0.5+(xx*np.sqrt(1-xx**2)+np.arcsin(xx))/np.pi); m=N//2; h=int(frac*N/2); v=Fu[m-h:m+h]
    return v-np.arange(len(v))-v[0]
SG=S[S<=600]; FG=[]
for _ in range(60):
    g=gue(); g=g-g.mean(); FG.append(haarF(g,SG))
FG=np.array(FG); Fm=np.sqrt((FG**2).mean(0))
lsG=np.diff(np.log(Fm))/np.diff(np.log(SG))
m=(SG>=30)&(SG<=300); print('GUE N=4000 bulk 2000 levels x60: slope[30,300]', np.polyfit(np.log(SG[m]),np.log(Fm[m]),1)[0].round(3), 'locslopes',np.round(lsG,2).tolist())
