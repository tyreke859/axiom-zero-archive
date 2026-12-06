# Cycle 75: Zipf exponent for 2020 Census Urban Areas vs incorporated places vs MSAs, range-matched
import csv, numpy as np, math, sys
from scipy import stats
from scipy.optimize import minimize
sys.path.insert(0,'.')
rows=list(csv.DictReader(open('ua2020.csv')))
excl=(', PR',', GU',', VI',', AS',', MP')
us=[r for r in rows if not any(r['NAME'].endswith(e) or (e+'--') in r['NAME'] for e in excl)]
ua=np.sort(np.array([int(r['POP']) for r in us]))[::-1]
print('UA rows',len(rows),'US (50+DC)',len(ua),'min',ua.min(),'max',ua[0],'total',ua.sum(),'n>=50k',(ua>=50000).sum())
top=sorted(us,key=lambda r:-int(r['POP']))[:5]; print([ (r['NAME'],r['POP']) for r in top])
pl=np.load('../cycle74/xs.npy'); me=np.load('../cycle74/cbsa_metro.npy')
U={'UA':ua,'places':pl,'MSA':me}
def fixed(x,xm):
    s=x[x>=xm]; n=len(s)
    if n<5: return n,float('nan'),float('nan'),float('nan')
    h=n/np.sum(np.log(s/xm))   # continuous MLE, fixed xmin
    r=np.arange(1,n+1)-0.5; g=-np.polyfit(np.log(np.sort(s)[::-1]),np.log(r),1)[0]
    return n,h,h/math.sqrt(n),g
print('\n== range-matched (fixed xmin): n, Hill zeta +- se, GI zeta')
for xm in [2e6,1e6,402000,191000,100000,50000,12000,5000]:
    line=f'xmin {int(xm):8d}'
    for k,x in U.items():
        n,h,se,g=fixed(x,xm); line+=f' | {k}: n {n:5d} H {h:.3f}±{se:.3f} GI {g:.3f}'
    print(line)
print('\n== top-n (as E112)')
for n in [50,100,135,300,1000]:
    s=ua[:n]; xm=s[-1]; h=(n-1)/np.sum(np.log(s/xm)); r=np.arange(1,n+1)-0.5; g=-np.polyfit(np.log(s),np.log(r),1)[0]
    print(f'UA top {n:5d} xmin {xm:8d} GI {g:.3f}±{g*math.sqrt(2/n):.3f} Hill {h:.3f}±{h/math.sqrt(n):.3f}')
# Clauset KS xmin
best=None
for n in range(30,len(ua)-1):
    xm=ua[n-1]; z=(n-1)/np.sum(np.log(ua[:n]/xm)); s=np.sort(ua[:n]); D=np.max(np.abs(np.arange(1,n+1)/n-(1-(s/xm)**(-z))))
    if best is None or D<best[0]: best=(D,n,xm,z)
print('\nUA Clauset KS best: D %.4f n %d xmin %d zeta %.3f'%best)
# goodness of fit of PL above KS xmin by parametric bootstrap (semi-parametric not needed: only above xmin)
D0,n0,xm0,z0=best; rng=np.random.default_rng(75); cnt=0; B=500
for b in range(B):
    sim=xm0*(1-rng.random(n0))**(-1/z0); sim=np.sort(sim)[::-1]
    bb=None
    for n in range(30,n0+1,max(1,n0//200)):
        xm=sim[n-1]; z=(n-1)/np.sum(np.log(sim[:n]/xm)); s=np.sort(sim[:n]); D=np.max(np.abs(np.arange(1,n+1)/n-(1-(s/xm)**(-z))))
        if bb is None or D<bb: bb=D
    cnt+= bb>=D0
print('PL GoF bootstrap (above xmin only, xmin re-searched on coarse grid) p ~ %.3f (B=%d)'%(cnt/B,B))
def vuong(x, xm):
    n=len(x); lx=np.log(x)
    a=1+n/np.sum(np.log(x/xm)); lp=np.log((a-1)/xm)-a*np.log(x/xm)
    def nll(p):
        m,s=p; s=abs(s)+1e-9
        return -(np.sum(stats.norm.logpdf(lx,m,s)-lx) - n*stats.norm.logsf(math.log(xm),m,s))
    best=None
    for st in ([lx.mean()-2,lx.std()*1.5],[lx.mean(),lx.std()],[math.log(xm),2.0],[0,4]):
        res=minimize(nll,st,method='Nelder-Mead',options={'maxiter':6000,'xatol':1e-7,'fatol':1e-7})
        if best is None or res.fun<best.fun: best=res
    m,s=best.x; s=abs(s)
    ll=stats.norm.logpdf(lx,m,s)-lx-stats.norm.logsf(math.log(xm),m,s)
    d=lp-ll; R=d.sum(); sig=d.std()*math.sqrt(n); p=math.erfc(abs(R)/sig/math.sqrt(2))
    return n,a-1,m,s,R,R/sig,p
print('\n== Vuong PL vs truncated LN (UA)')
for xm in [xm0,100000,50000,12000,5000]:
    x=ua[ua>=xm]; print('xmin %7d n %5d zeta %.3f | tLN mu %.2f sd %.2f | LR %.1f z %.2f p %.3g'%((xm,)+vuong(x,xm)))
# truncated lognormal over all UAs (>=5000 by definition) -- tail counts
x=ua; lx=np.log(x); xm=5000
nll=lambda p: -(np.sum(stats.norm.logpdf(lx,p[0],abs(p[1])))-len(x)*stats.norm.logsf(math.log(xm),p[0],abs(p[1])))
res=min((minimize(nll,s,method='Nelder-Mead',options={'maxiter':6000}) for s in ([lx.mean(),lx.std()],[7,2],[5,3])),key=lambda r:r.fun)
m,s=res.x; s=abs(s); sf0=stats.norm.sf(math.log(xm),m,s)
print('\ntLN all UA: mu %.3f sd %.3f'%(m,s))
for q in [5e4,1e5,1e6,5e6]:
    pred=len(x)*stats.norm.sf(math.log(q),m,s)/sf0; print('  >%g obs %d tLN pred %.1f'%(q,(x>q).sum(),pred))
c=(stats.norm.cdf(lx,m,s)-stats.norm.cdf(math.log(xm),m,s))/sf0; print('  KS tLN all: D %.4f'%stats.kstest(c,'uniform').statistic, 'p %.2g'%stats.kstest(c,'uniform').pvalue)
np.save('ua.npy',ua)
