# Cycle 75 fixes: tLN fit restricted to UA>=5000; finer-grid PL GoF bootstrap; contrast z-scores
import numpy as np, math
from scipy import stats
from scipy.optimize import minimize
ua=np.load('ua.npy'); x=ua[ua>=5000]; lx=np.log(x); xm=5000; n=len(x)
nll=lambda p: -(np.sum(stats.norm.logpdf(lx,p[0],abs(p[1])))-n*stats.norm.logsf(math.log(xm),p[0],abs(p[1])))
res=min((minimize(nll,s,method='Nelder-Mead',options={'maxiter':8000,'xatol':1e-8,'fatol':1e-8}) for s in ([lx.mean(),lx.std()],[8,1.5],[5,3],[0,4])),key=lambda r:r.fun)
m,s=res.x; s=abs(s); sf0=stats.norm.sf(math.log(xm),m,s)
print('tLN UA>=5000: n %d mu %.3f sd %.3f'%(n,m,s))
for q in [5e4,1e5,1e6,5e6]:
    pred=n*stats.norm.sf(math.log(q),m,s)/sf0; print('  >%g obs %d tLN pred %.1f (Poisson sd %.1f)'%(q,(x>q).sum(),pred,math.sqrt(pred)))
c=(stats.norm.cdf(lx,m,s)-stats.norm.cdf(math.log(xm),m,s))/sf0; k=stats.kstest(c,'uniform'); print('  KS tLN: D %.4f p %.2g (params fitted, so p is optimistic)'%(k.statistic,k.pvalue))
# PL GoF: Clauset bootstrap with same candidate grid in data and sims (every 5th rank from 30)
def ksfit(xs):
    best=None
    for k in range(30,len(xs),5):
        xmn=xs[k-1]; z=(k-1)/np.sum(np.log(xs[:k]/xmn)); s_=xs[k-1::-1]; D=np.max(np.abs(np.arange(1,k+1)/k-(1-(s_/xmn)**(-z))))
        if best is None or D<best[0]: best=(D,k,xmn,z)
    return best
D0,k0,xm0,z0=ksfit(ua); print('data KS (grid 5): D %.4f n %d xmin %d zeta %.3f'%(D0,k0,xm0,z0))
# semi-parametric: below xmin resample data, above draw PL
rng=np.random.default_rng(7575); below=ua[ua<xm0]; N=len(ua); B=200; cnt=0
for b in range(B):
    na=rng.binomial(N,k0/N); sim=np.concatenate([xm0*(1-rng.random(na))**(-1/z0), rng.choice(below,N-na)])
    sim=np.sort(sim)[::-1]; cnt+= ksfit(sim)[0]>=D0
print('semi-parametric PL GoF p = %.3f (B=%d)'%(cnt/B,B))
for nm,a,b in [('402k',(1.499,.216),(0.994,.098)),('191k',(1.437,.126),(0.935,.066)),('100k',(1.425,.079),(0.823,.047))]:
    print('places-UA Hill diff @%s: %.3f, z %.1f (independence assumed)'%(nm,a[0]-b[0],(a[0]-b[0])/math.hypot(a[1],b[1])))
