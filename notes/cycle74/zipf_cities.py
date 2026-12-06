
import csv, numpy as np, math
from scipy import stats, optimize
rows=[r for r in csv.DictReader(open('sub-est2023.csv',encoding='latin-1')) if r['SUMLEV']=='162']
x=np.array([int(r['ESTIMATESBASE2020']) for r in rows]); x=x[x>0]
names=[r['NAME']+', '+r['STNAME'] for r in rows]
xs=np.sort(x)[::-1]; N=len(xs)
print('N places',N,'zeros dropped',len(rows)-N,'max',xs[0],'median',np.median(xs),'total',xs.sum())
# GI estimator: log(rank-1/2) = a - zeta log x ; se = zeta*sqrt(2/n)
def gi(n):
    r=np.arange(1,n+1)-0.5; b=np.polyfit(np.log(xs[:n]),np.log(r),1)[0]; z=-b; return z, z*math.sqrt(2/n)
def hill(n):  # MLE continuous alpha-1 using xmin = xs[n-1]
    xm=xs[n-1]; z=(n-1)/np.sum(np.log(xs[:n]/xm)); return z, z/math.sqrt(n)
for n in [50,100,135,300,1000,3000,10000,N]:
    g=gi(n); h=hill(n); print(f'top {n:6d} xmin {xs[n-1]:8d}  GI zeta {g[0]:.3f}±{g[1]:.3f}  Hill {h[0]:.3f}±{h[1]:.3f}')
# Clauset xmin by KS over candidate cutoffs
best=None
for n in list(range(50,2000,10))+list(range(2000,15000,100)):
    xm=xs[n-1]; z=(n-1)/np.sum(np.log(xs[:n]/xm)); emp=np.arange(n,0,-1)/n  # ccdf at sorted desc? compute properly
    s=np.sort(xs[:n]); cdf_emp=np.arange(1,n+1)/n; cdf_th=1-(s/xm)**(-z); D=np.max(np.abs(cdf_emp-cdf_th))
    if best is None or D<best[0]: best=(D,n,xm,z)
print('Clauset KS best: D %.4f n %d xmin %d zeta %.3f'%best)
np.save('xs.npy',xs)
# lognormal fit to all
mu,sd=np.mean(np.log(xs)),np.std(np.log(xs)); print('lognormal all: mu %.3f sd %.3f (log e)'%(mu,sd))
ks=stats.kstest(np.log(xs),'norm',args=(mu,sd)); print('KS lognormal all D %.4f p %.2g'%(ks.statistic,ks.pvalue))
# implied local Zipf slope of lognormal at size x: zeta(x)= phi(z)/(sd*(1-Phi(z)))
for q in [1e4,1e5,1e6]:
    z=(math.log(q)-mu)/sd; print('lognormal local zeta at',q, round(stats.norm.pdf(z)/(sd*stats.norm.sf(z)),3), 'obs count >q',int((xs>q).sum()),'lognormal predicts',round(N*stats.norm.sf(z),1))
print('top5',[ (names[i],x[i]) for i in np.argsort(-x)[:5]])
