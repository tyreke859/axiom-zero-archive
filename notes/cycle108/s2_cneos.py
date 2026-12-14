# F2 (CNEOS PM excess under strata-fineness diagnostic) + LS3 (altitude mediation) — cycle108
import json, numpy as np, datetime as dt
exec(open('s1_sim.py').read().split('res={}')[0])  # reuse zstat, zinj, marg
from scipy.stats import chi2
D=json.load(open('fireball_velcomp.json')); F=D['fields']; rows=[dict(zip(F,r)) for r in D['data']]
fl=lambda x: None if x is None else float(x)
ev=[]
for r in rows:
    if r['lat'] is None: continue
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); lat=fl(r['lat'])*(1 if r['lat-dir']=='N' else -1); lon=fl(r['lon'])*(1 if r['lon-dir']=='E' else -1)
    ev.append((t,fl(r['energy']),lat,lon,fl(r['alt']) if r['alt'] is not None else np.nan, r['vel'] is not None))
N=len(ev); print('located',N)
yrf=np.array([e[0].year+(e[0].timetuple().tm_yday-1)/365.25 for e in ev])
E=np.array([e[1] for e in ev]); lat=np.array([e[2] for e in ev]); lon=np.array([e[3] for e in ev]); alt=np.array([e[4] for e in ev]); y=np.array([e[5] for e in ev],float)
ut=np.array([e[0].hour+e[0].minute/60 for e in ev]); lt=(ut+lon/15)%24; x=(lt>=12).astype(float)
era=np.digitize(yrf,[2005.0,2009.27,2012.56]); sec=((lon+180)//45).astype(int)%8
et=np.digitize(np.log10(E),np.percentile(np.log10(E),[33.33,66.67])); lb=(np.abs(lat)>=30).astype(int)
print('marginal PM-AM speed frac',round(marg(y,x),4),'PM',round(y[x==1].mean(),3),'AM',round(y[x==0].mean(),3))
schemes=[('none',np.zeros(N,int)),('era',era),('era x sector',era*8+sec),('era x sector x Etert',(era*8+sec)*3+et),('era x sec x Et x |lat|',((era*8+sec)*3+et)*2+lb)]
d=marg(y,x)
for nm,g in schemes:
    u,ii=np.unique(g,return_inverse=True); n=np.bincount(ii)
    zo=zstat(y,x,g)
    # injected distribution for power
    my=np.bincount(ii,y)/n; mx=np.bincount(ii,x)/n; p=np.clip(my[ii]+d*(x-mx[ii]),0.001,0.999)
    zi=np.array([zstat((rng.random(N)<p).astype(float),x,g) for _ in range(400)])
    eff=sum(1 for k in range(len(n)) if n[k]>1 and 0<my[k]<1 and 0<mx[k]<1)
    print(f'F2 {nm:24s} strata {len(n):4d} informative {eff:4d} z_obs {zo:+.2f} z_inj med {np.median(zi):+.2f} power {np.mean(zi>1.96):.2f} r {zo/np.median(zi):+.2f}  r-band(10-90% of inj) {zo/np.percentile(zi,90):+.2f}..{zo/np.percentile(zi,10):+.2f}')
# post hoc: small-N sim of the diagnostic (W and C2 at CNEOS-like size)
def smallworld(kind,N=888,G=60):
    g=rng.integers(0,G,N); b=-0.6+rng.normal(0,0.7,G)
    if kind=='W': x=(rng.random(N)<0.5).astype(float); yy=(rng.random(N)<sig(b[g]+0.5*x)).astype(float)
    else: x=(rng.random(N)<sig(1.6*(b[g]+0.6))).astype(float); yy=(rng.random(N)<sig(b[g])).astype(float)
    return yy,x,g
for kind in ['W','C']:
    R=[]
    for _ in range(100):
        yy,xx,g=smallworld(kind); dd=marg(yy,xx); R.append((zstat(yy,xx,g)/zinj(yy,xx,g,dd,reps=15), zstat(yy,xx,np.zeros(len(yy),int))))
    R=np.array(R); print(f'posthoc small-N sim {kind}: marginal z med {np.median(R[:,1]):.2f}, r med {np.median(R[:,0]):+.2f}, frac r>=0.5 {(R[:,0]>=0.5).mean():.2f}, frac r>=0.7 {(R[:,0]>=0.7).mean():.2f}, frac r<=0.3 {(R[:,0]<=0.3).mean():.2f}')
# LS3
def logit(X,yv,it=60):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        pp=1/(1+np.exp(-X@b)); W=pp*(1-pp)+1e-9; H=X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]); b+=np.linalg.solve(H,X.T@(yv-pp))
    pp=1/(1+np.exp(-X@b)); W=pp*(1-pp); cov=np.linalg.inv(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]))
    return b,np.sqrt(np.diag(cov)),-2*np.sum(yv*np.log(pp+1e-12)+(1-yv)*np.log(1-pp+1e-12))
m=(~np.isnan(alt))&(yrf>=2005.0)
print('LS3 n with altitude 2005+',m.sum(),'speed frac',round(y[m].mean(),3))
base=[np.ones(m.sum()),np.log10(E[m])]+[(era[m]==k).astype(float) for k in [2,3]]+[(sec[m]==k).astype(float) for k in range(1,8)]
X0=np.column_stack(base+[x[m]]); b0,s0,d0=logit(X0,y[m])
X1=np.column_stack(base+[x[m],alt[m]]); b1,s1_,d1=logit(X1,y[m])
print(f'LS3 PM coef without alt {b0[-1]:+.3f}±{s0[-1]:.3f}; with alt {b1[-2]:+.3f}±{s1_[-2]:.3f}; shrink {(1-b1[-2]/b0[-1])*100:.0f}%; alt coef {b1[-1]:+.4f}/km ±{s1_[-1]:.4f}, LR {d0-d1:.2f} P {chi2.sf(d0-d1,1):.4f}')
for lo,hi in [(0,25),(25,32),(32,40),(40,100)]:
    k=m&(alt>=lo)&(alt<hi); print(f'   alt {lo}-{hi} km n {k.sum()} speed frac {y[k].mean():.3f} PM share {x[k].mean():.3f}')
print('   median alt PM',np.median(alt[m&(x==1)]),'AM',np.median(alt[m&(x==0)]))
