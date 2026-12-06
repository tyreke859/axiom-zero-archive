
import numpy as np, pandas as pd
rng=np.random.default_rng(59)
raw=open('../cycle58/pdo.txt').read().split('\n'); pdo={}
for l in raw:
    p=l.split()
    if len(p)==13 and p[0].isdigit():
        v=np.array([float(x) for x in p[1:]]); v[v>90]=np.nan; pdo[int(p[0])]=np.nanmean(v)
def load(f): s=pd.read_csv(f,index_col=0).iloc[:,0]; s.index=s.index.astype(int); return s
series={'MLO_thoning_1960_2025':load('../cycle58/amp_thoning.csv').loc[1960:2025],
        'BRW_thoning_1974_2025':load('brw_amp_thoning.csv').loc[1974:2025],
        'BRW_MA_1975_2024':load('brw_amp_ma.csv').loc[1975:2024]}
def design(yy,cov,k=None):
    X=[np.ones_like(yy),yy-yy.mean()]
    if cov is not None: X.append(cov)
    if k is not None: X.append(np.maximum(yy-k,0))
    return np.array(X).T
def rss(X,z): b,*_=np.linalg.lstsq(X,z,rcond=None); r=z-X@b; return r@r,b,r
def sup(yy,z,cov,ks):
    r0,_,_=rss(design(yy,cov),z); best=min((rss(design(yy,cov,k),z)[0],k) for k in ks)
    n=len(z); p=design(yy,cov).shape[1]+1
    return (r0-best[0])/(best[0]/(n-p)),best[1]
def ar1(n,phi,sd):
    e=np.zeros(n); e[0]=rng.normal(0,sd/np.sqrt(1-phi**2))
    for j in range(1,n): e[j]=phi*e[j-1]+rng.normal(0,sd)
    return e
def phase_rand(x):
    f=np.fft.rfft(x-x.mean()); ph=rng.uniform(0,2*np.pi,len(f)); ph[0]=0
    if len(x)%2==0: ph[-1]=0
    return np.fft.irfft(np.abs(f)*np.exp(1j*ph),n=len(x))
for name,S in series.items():
    yy=S.index.values.astype(float); z=S.values; P=np.array([pdo[int(y)] for y in yy])
    y0=int(yy[0]); ks=range(max(1975,y0+6),min(2011,int(yy[-1])-6)+1)
    # correlation detrended amp vs detrended PDO, random-phase test
    da=z-np.polyval(np.polyfit(yy,z,1),yy); dp=P-np.polyval(np.polyfit(yy,P,1),yy); r=np.corrcoef(da,dp)[0,1]
    rn=np.array([abs(np.corrcoef(da,phase_rand(dp))[0,1]) for _ in range(5000)]); pr=np.mean(rn>=abs(r))
    print(f'{name}: n {len(z)} corr(detr amp, detr PDO) r={r:.2f}, random-phase p={pr:.4f}')
    for cov,lab in [(None,'no cov'),(dp,'PDO cov')]:
        F,k=sup(yy,z,cov,ks); r0,b0,res0=rss(design(yy,cov),z)
        phi=np.clip(np.corrcoef(res0[:-1],res0[1:])[0,1],-0.5,0.95); sd=np.std(res0)*np.sqrt(1-phi**2)
        Fs=np.array([sup(yy,design(yy,cov)@b0+ar1(len(z),phi,sd),cov,ks)[0] for _ in range(2000)])
        _,bk,_=rss(design(yy,cov,1985),z); _,bb,_=rss(design(yy,cov,k),z)
        sl=bk[1]*10; sl2=(bk[1]+bk[-1])*10
        # residual sd reduction
        print(f'  {lab}: resid sd {np.std(res0):.3f} phi {phi:.2f} trend {b0[1]*10:.3f}/dec; best break {k} slopes {bb[1]*10:.3f}->{(bb[1]+bb[-1])*10:.3f}; supF {F:.2f} p={np.mean(Fs>=F):.3f}; fixed-1985 slopes {sl:.3f}->{sl2:.3f}')
    # relative growth: percent per decade relative to fitted mean
    print(f'  relative trend {100*np.polyfit(yy,z,1)[0]*10/z.mean():.2f} %/decade of mean amp {z.mean():.2f}')

