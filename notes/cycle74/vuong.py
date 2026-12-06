
import csv, numpy as np, math, io
from scipy import stats
xs=np.load('xs.npy'); N=len(xs)
L=np.log(xs); mu,sd=L.mean(),L.std()
print('KS lognormal all', stats.kstest((L-mu)/sd,'norm'))
for q in [1e4,1e5,1e6]:
    z=(math.log(q)-mu)/sd; print('lognormal local zeta at %g: %.3f  obs >q %d  lognormal predicts %.1f'%(q, stats.norm.pdf(z)/(sd*stats.norm.sf(z)), (xs>q).sum(), N*stats.norm.sf(z)))
# Vuong LR test above xmin: power law vs truncated lognormal (fit by MLE)
def vuong(x, xm):
    n=len(x); lx=np.log(x)
    a=1+n/np.sum(np.log(x/xm)); lp=np.log((a-1)/xm)-a*np.log(x/xm)
    def nll(p):
        m,s=p; s=abs(s)+1e-9
        return -(np.sum(stats.norm.logpdf(lx,m,s)-lx) - n*stats.norm.logsf(math.log(xm),m,s))
    from scipy.optimize import minimize
    res=minimize(nll,[lx.mean()-2,lx.std()*1.5],method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-6,'fatol':1e-6})
    m,s=res.x; s=abs(s)
    ll=stats.norm.logpdf(lx,m,s)-lx-stats.norm.logsf(math.log(xm),m,s)
    d=lp-ll; R=d.sum(); sig=d.std()*math.sqrt(n); p=math.erfc(abs(R)/sig/math.sqrt(2))
    return n,a-1,m,s,R,R/sig,p
for xm in [58056,10000,1000,100]:
    x=xs[xs>=xm]; print('xmin %6d n %5d zeta %.3f | lognormal mu %.2f sd %.2f | LR(PL-LN) %.1f  z %.2f p %.3g'%((xm,)+vuong(x,xm)))
