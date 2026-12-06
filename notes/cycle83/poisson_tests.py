
import numpy as np, csv, sys, datetime as dt
rng=np.random.default_rng(83)
rows=list(csv.DictReader(open('/workspace/axiom-zero/notes/cycle83/usgs_m7_1900_2026.csv')))
rows=[r for r in rows if r['type']=='earthquake']
t=np.array([dt.datetime.fromisoformat(r['time'].replace('Z','+00:00')).timestamp()/86400 for r in rows])
la=np.radians([float(r['latitude']) for r in rows]); lo=np.radians([float(r['longitude']) for r in rows])
M=np.array([float(r['mag']) for r in rows])
o=np.argsort(t); t,la,lo,M=t[o],la[o],lo[o],M[o]
mt=[rows[i]['magType'] for i in o]
T0=dt.datetime(1900,1,1,tzinfo=dt.timezone.utc).timestamp()/86400; t=t-T0
def decl(fs=False, ge=False, R=1000., Y=3.):
  keep=np.ones(len(t),bool)
  for i in range(len(t)):
    dtt=t[i]-t
    w=(np.abs(dtt)<=Y*365.25) if fs else ((dtt>0)&(dtt<=Y*365.25))
    w&= (M>=M[i]) if ge else (M>M[i])
    w[i]=False
    if w.any():
      d=6371*np.arccos(np.clip(np.sin(la[i])*np.sin(la[w])+np.cos(la[i])*np.cos(la[w])*np.cos(lo[i]-lo[w]),-1,1))
      if (d<=R).any(): keep[i]=False
  return keep
def stats(x,L,nw=100):
  u=np.sort(x/L); n=len(u)
  ks=max(np.max(np.arange(1,n+1)/n-u),np.max(u-np.arange(n)/n))
  c=np.bincount(np.minimum((u*nw).astype(int),nw-1),minlength=nw)
  pd=c.var()
  return ks,pd,c
from scipy.stats import poisson
def mcstat(c,n,nw=100):
  lam=n/nw
  Km=0
  while nw*poisson.cdf(Km,lam)<5: Km+=1
  Kp=int(lam*3)+20
  while nw*poisson.sf(Kp-1,lam)<5: Kp-=1
  if Kp<=Km: Kp=Km+1
  ks=list(range(Km,Kp+1)); obs=[]; exp=[]
  for k in ks:
    if k==Km: obs.append((c<=k).sum()); exp.append(nw*poisson.cdf(k,lam))
    elif k==Kp: obs.append((c>=k).sum()); exp.append(nw*poisson.sf(k-1,lam))
    else: obs.append((c==k).sum()); exp.append(nw*poisson.pmf(k,lam))
  obs=np.array(obs); exp=np.array(exp)
  return ((obs-exp)**2/exp).sum(),(Km,Kp)
def test(x,L,nsim=20000):
  n=len(x); ks,pd,c=stats(x,L); mc,K=mcstat(c,n)
  S=np.array([[*stats(rng.uniform(0,L,n),L)[:2], mcstat(stats(rng.uniform(0,L,n),L)[2],n)[0]] for _ in range(nsim)])
  # note: mc uses separate draw (fine; iid)
  return n,[(S[:,0]>=ks).mean(),(S[:,1]>=pd).mean(),(S[:,2]>=mc).mean()],K
Lss=dt.datetime(2011,8,13,tzinfo=dt.timezone.utc).timestamp()/86400-T0
Lall=dt.datetime(2026,12,6,tzinfo=dt.timezone.utc).timestamp()/86400-T0
mode=sys.argv[1] if len(sys.argv)>1 else 'main'
if mode=='main':
  K={'none':np.ones(len(t),bool),'AS':decl(),'AS,FS':decl(fs=True),'AS(ge)':decl(ge=True)}
  for end,L in [('2011-08-13',Lss),('2026-12-06',Lall)]:
    print('=== end',end)
    for mth in [7.0,7.5,8.0,8.5]:
      for k,kp in K.items():
        sel=kp&(M>=mth)&(t<=L)
        n,p,Kk=test(t[sel],L,nsim=5000 if mth<8 else 20000)
        print(f"M>={mth} {k:7s} n={n:4d} KS {p[0]:.3f} PD {p[1]:.3f} MC {p[2]:.3f} K={Kk}")
  np.save('/workspace/axiom-zero/notes/cycle83/keepAS.npy',K['AS'])
