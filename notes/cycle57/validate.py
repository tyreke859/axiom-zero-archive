
import numpy as np, ephem, datetime as dt
exec(open('phase.py').read().split('# Gardner')[0].replace("for lab,s,exp","for lab,s,exp in []:#"))
main=np.load('main.npy')
# 1) validate elong() against ephem on 2000 random epochs 1973-2026 and on all events' new/full moons
rng=np.random.default_rng(1)
js=rng.uniform(jd('1973-01-01T00:00:00'),jd('2026-01-01T00:00:00'),2000)
err=[]
for j in js:
    d=ephem.Date(j-2415020.0)  # ephem epoch = 1899-12-31 12:00 = JD 2415020.0
    m=ephem.Moon(d); s=ephem.Sun(d)
    lm=float(ephem.Ecliptic(m,epoch=d).lon); ls=float(ephem.Ecliptic(s,epoch=d).lon)
    e=np.degrees(lm-ls)%360
    err.append((elong(np.array([j]))[0]-e+180)%360-180)
err=np.array(err); print('elong vs ephem: mean %.3f sd %.3f max|%.3f| deg'%(err.mean(),err.std(),np.abs(err).max()))
d=ephem.next_full_moon('1977/03/01'); print('ephem full moon after 1977-03-01:',d)
# 2) empirical p via whole-catalog time shifts (preserves clustering)
def D2(th): return np.cos(th).sum()**2+np.sin(th).sum()**2
def emp(sel,k,n=1000):
    obs=D2(k*E[sel]); sh=rng.uniform(30,7300,n)
    null=np.array([D2(k*elong(J[sel]+s)*d2r) for s in sh])
    N=sel.sum()
    return obs/N, np.median(null)/N, ((null>=obs).sum()+1)/(n+1)
for lab,sel in [('all',np.ones(len(M),bool)),('decl',main),('decl M>=7',main&(M>=7)),('decl shallow',main&(Z<70)),('decl deep',main&(Z>=70))]:
    for k in (1,2):
        r,med,p=emp(sel,k)
        print(f'{lab:13s} k={k}: D2/N={r:.2f} (iid null mean 1, median 0.69; shift-null median {med:.2f}) Schuster p={np.exp(-r):.3g} shift-p={p:.3f}')
