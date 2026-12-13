import json, numpy as np, math, datetime as dt
from math import erfc, sqrt
D=json.load(open('/workspace/axiom-zero/notes/cycle104/fireball_velcomp_new.json'))
O=json.load(open('/workspace/axiom-zero/notes/cycle103/fireball_velcomp.json'))
oldset=set(tuple(r) for r in O['data']); new=[r for r in D['data'] if tuple(r) not in oldset]
print('HO: records in fresh fetch not in 2026-12-12 file:',len(new),'| count',D['count'],'| newest',D['data'][0][0])
F=D['fields']; rows=[dict(zip(F,r)) for r in D['data']]
fl=lambda x: None if x is None else float(x)
ev=[]
for r in rows:
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); lat=fl(r['lat']); lon=fl(r['lon'])
    if lat is not None: lat*=(1 if r['lat-dir']=='N' else -1)
    if lon is not None: lon*=(1 if r['lon-dir']=='E' else -1)
    ev.append(dict(t=t,E=fl(r['energy']),lat=lat,lon=lon,alt=r['alt'],v=fl(r['vel'])))
def jd(t): return (t-dt.datetime(2000,1,1,12)).total_seconds()/86400.0
def gmst(t): return math.radians((280.46061837+360.98564736629*jd(t))%360)
eps=math.radians(23.4393)
def sunlon(t):
    d=jd(t); L=(280.460+0.9856474*d)%360; g=math.radians((357.528+0.9856003*d)%360)
    return math.radians(L+1.915*math.sin(g)+0.020*math.sin(2*g))
def moonlon(t):
    d=jd(t); L=218.316+13.176396*d; M=math.radians(134.963+13.064993*d); return math.radians((L+6.289*math.sin(M))%360)
def sunalt(t,lat,lon):
    lam=sunlon(t); ra=math.atan2(math.cos(eps)*math.sin(lam),math.cos(lam)); dec=math.asin(math.sin(eps)*math.sin(lam))
    H=gmst(t)+math.radians(lon)-ra; la=math.radians(lat)
    return math.degrees(math.asin(math.sin(la)*math.sin(dec)+math.cos(la)*math.cos(dec)*math.cos(H)))
def illum(t): return (1-math.cos(moonlon(t)-sunlon(t)))/2
loc=[e for e in ev if e['lat'] is not None]
y=np.array([e['v'] is not None for e in loc],float)
era=np.array([e['t'].year>=2018 for e in loc],float)
lon=np.array([e['lon'] for e in loc]); sec=((lon+180)//45).astype(int)%8
ut=np.array([e['t'].hour+e['t'].minute/60 for e in loc]); lt=(ut+lon/15)%24
wd=np.array([e['t'].weekday() for e in loc])
def logit(X,y,it=50):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9; b+=np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(y-p))
    p=1/(1+np.exp(-X@b)); return -2*np.sum(y*np.log(p+1e-12)+(1-y)*np.log(1-p+1e-12))
from scipy.stats import chi2, fisher_exact, mannwhitneyu
base=np.column_stack([np.ones(len(y)),era]+[(sec==k).astype(float) for k in range(1,8)])
d0=logit(base,y)
U=np.column_stack([np.cos(2*np.pi*ut/24),np.sin(2*np.pi*ut/24),np.cos(4*np.pi*ut/24),np.sin(4*np.pi*ut/24)])
dU=logit(np.column_stack([base,U]),y); print('LS1 UT harmonics LR',round(d0-dU,2),'df4 P',round(chi2.sf(d0-dU,4),4))
ltb=(lt//6).astype(int); L=np.column_stack([(ltb==k).astype(float) for k in range(1,4)])
dL=logit(np.column_stack([base,L]),y); print('LS2 local-time bins after lon+era LR',round(d0-dL,2),'df3 P',round(chi2.sf(d0-dL,3),4))
dLU=logit(np.column_stack([base,L,U]),y); print('  UT given LT bins LR',round(dL-dLU,2),'P',round(chi2.sf(dL-dLU,4),4),'| LT given UT LR',round(dU-dLU,2),'P',round(chi2.sf(dU-dLU,3),4))
dE=logit(np.column_stack([np.ones(len(y)),era]),y); print('  lon sectors given era LR',round(dE-d0,2),'df7 P',round(chi2.sf(dE-d0,7),5))
for k in range(8): m=sec==k; print('   sector',-180+45*k,'n',m.sum(),'frac',round(y[m].mean(),3))
for k in range(4): m=ltb==k; print('   LT bin',6*k,'n',m.sum(),'frac',round(y[m].mean(),3))
we=wd>=5; a,b=y[~we].mean(),y[we].mean()
tab=[[int(y[~we].sum()),int((~we).sum()-y[~we].sum())],[int(y[we].sum()),int(we.sum()-y[we].sum())]]
print('LS1 weekday frac',round(a,3),'n',(~we).sum(),'weekend',round(b,3),'n',we.sum(),'diff',round(a-b,3),'Fisher P',round(fisher_exact(tab)[1],3))
for k in range(4):
    m=(ut//6).astype(int)==k; print('   UT bin',6*k,'n',m.sum(),'frac',round(y[m].mean(),3))
# LS3
sa=np.array([sunalt(e['t'],e['lat'],e['lon']) for e in loc]); il=np.array([illum(e['t']) for e in loc]); En=np.array([e['E'] for e in loc])
print('sanity: illum mean all events',round(il.mean(),3),'(expect ~0.5); sunalt>0 share',round((sa>0).mean(),3))
for nm,m in [('night',sa<-12),('day',sa>12)]:
    hi=m&(il>0.75); lo=m&(il<0.25)
    print(f'LS3 {nm}: n hi {hi.sum()} lo {lo.sum()} ratio {hi.sum()/lo.sum():.3f} | speed frac hi {y[hi].mean():.3f} lo {y[lo].mean():.3f} diff {y[hi].mean()-y[lo].mean():+.3f} | median E hi {np.median(En[hi]):.2f} lo {np.median(En[lo]):.2f} ratio {np.median(En[hi])/np.median(En[lo]):.2f} MW P {mannwhitneyu(En[hi],En[lo]).pvalue:.3f}')
# illum time-fraction expectation check
ts=[dt.datetime(2000,1,1)+dt.timedelta(hours=7*i) for i in range(40000)]
iz=np.array([illum(t) for t in ts]); print('   time share illum>0.75',round((iz>0.75).mean(),3),'<0.25',round((iz<0.25).mean(),3))
# all events (incl unlocated) count by illum, no day/night
ila=np.array([illum(e['t']) for e in ev]); print('   all 1074: hi',(ila>0.75).sum(),'lo',(ila<0.25).sum())
# LS4
A=[(e['alt'],e['v'] is not None, e['t'].year) for e in loc if e['alt'] is not None]
def z0(s): return s.split('.')[-1]=='0' if '.' in s else True
for nm,sel in [('no-speed',False),('speed',True)]:
    L_=[a for a,v,yr in A if v==sel]; k=sum(z0(a) for a in L_); print(f'LS4 {nm}: alt listed {len(L_)} x.0 {k} share {k/len(L_):.3f}')
ns=[z0(a) for a,v,yr in A if not v]; ss=[z0(a) for a,v,yr in A if v]
print('   Fisher P',fisher_exact([[sum(ns),len(ns)-sum(ns)],[sum(ss),len(ss)-sum(ss)]])[1])
print('   alt missing among located: no-speed',sum(1 for e in loc if e['alt'] is None and e['v'] is None),'speed',sum(1 for e in loc if e['alt'] is None and e['v'] is not None))
for era_ in [(1988,2018),(2018,2030)]:
    for sel in [False,True]:
        L_=[a for a,v,yr in A if v==sel and era_[0]<=yr<era_[1]]
        if L_: print(f'   era {era_} speed={sel} n {len(L_)} x.0 share {np.mean([z0(a) for a in L_]):.3f}')
from collections import Counter
print('   top no-speed alt values',Counter(a for a,v,yr in A if not v).most_common(8))
print('   top speed alt values',Counter(a for a,v,yr in A if v).most_common(8))
