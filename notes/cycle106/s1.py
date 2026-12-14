import io,contextlib,json,math,numpy as np,datetime as dt
# reuse cycle104 loader/helpers (Sun altitude, logit) but point at this cycle's fetch
src=open('/workspace/axiom-zero/notes/cycle104/s1.py').read().split("d0=logit(base,y)")[0]
src=src.replace('/workspace/axiom-zero/notes/cycle104/fireball_velcomp_new.json','/workspace/axiom-zero/notes/cycle106/fireball_velcomp.json')
with contextlib.redirect_stdout(io.StringIO()): exec(src)
from scipy.stats import chi2, fisher_exact
from global_land_mask import globe
rng=np.random.default_rng(106)
def coef(X,y,it=60):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9; b+=np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(y-p))
    H=X.T@(X*(p*(1-p))[:,None]); se=np.sqrt(np.diag(np.linalg.inv(H+1e-8*np.eye(len(b)))))
    return b,se
sa=np.array([sunalt(e['t'],e['lat'],e['lon']) for e in loc]); En=np.array([e['E'] for e in loc]); lE=np.log10(En)
pm=(lt>=12).astype(float)
bands=[(-91,-30),(-30,0),(0,30),(30,91)]; bi=np.zeros(len(y),int)
for k,(a,b) in enumerate(bands): bi[(sa>=a)&(sa<b)]=k
Bd=np.column_stack([(bi==k).astype(float) for k in range(1,4)])
B=np.column_stack([base,Bd,lE])
print('n located',len(y),'speed',int(y.sum()))
b,se=coef(np.column_stack([B,pm]),y); print('replicate LS5 PM coef %.3f se %.3f'%(b[-1],se[-1]))
# LS1
oc=np.array([0.0 if globe.is_land(e['lat'],e['lon']) else 1.0 for e in loc])
print('LS1 ocean share',round(oc.mean(),3))
X1=np.column_stack([B,oc,pm]); X2=np.column_stack([X1,pm*oc])
d1=logit(X1,y); d2=logit(X2,y); b2,se2=coef(X2,y)
print('LS1 PM(land) %.3f se %.3f | PMxocean %.3f se %.3f LR %.2f P %.4f | PM(ocean)=%.3f'%(b2[-2],se2[-2],b2[-1],se2[-1],d1-d2,chi2.sf(d1-d2,1),b2[-2]+b2[-1]))
for o in [0,1]:
    for p_ in [0,1]:
        m=(oc==o)&(pm==p_); print('   ocean=%d PM=%d n %d frac %.3f'%(o,p_,m.sum(),y[m].mean()))
# LS2
for nm,m in [('pre2018',era==0),('2018+',era==1)]:
    Bm=np.column_stack([np.ones(m.sum())]+[(sec[m]==k).astype(float) for k in range(1,8)]+[(bi[m]==k).astype(float) for k in range(1,4)]+[lE[m],pm[m]])
    bm,sm=coef(Bm,y[m]); dA=logit(Bm[:,:-1],y[m]); dB=logit(Bm,y[m])
    print('LS2 %s n %d speed frac %.3f PM coef %.3f se %.3f LR %.2f P %.4f | raw AM %.3f PM %.3f'%(nm,m.sum(),y[m].mean(),bm[-1],sm[-1],dA-dB,chi2.sf(dA-dB,1),y[m&(pm==0)].mean(),y[m&(pm==1)].mean()))
# LS3
def z0(s): return s.split('.')[-1]=='0' if '.' in s else True
alt=np.array([e['alt'] for e in loc],object)
for p_ in [0,1]:
    m=(y==1)&(pm==p_)&np.array([a is not None for a in alt])
    k=sum(z0(a) for a in alt[m]); print('LS3 speed-bearing PM=%d alt listed %d x.0 %d share %.3f'%(p_,m.sum(),k,k/m.sum()))
mA=(y==1)&(pm==0)&np.array([a is not None for a in alt]); mP=(y==1)&(pm==1)&np.array([a is not None for a in alt])
kA=sum(z0(a) for a in alt[mA]); kP=sum(z0(a) for a in alt[mP])
print('   one-sided Fisher P (PM more x.0)',round(fisher_exact([[kP,mP.sum()-kP],[kA,mA.sum()-kA]],alternative='greater')[1],4))
# secondary: flagged records
vel=[r for r in rows if r['vel'] is not None and r['vx'] is not None]
flag=[]
for r in vel:
    v=float(r['vel']); V=np.array([float(r['vx']),float(r['vy']),float(r['vz'])]); n=np.linalg.norm(V)
    if r['lat'] is None: continue
    la=math.radians(float(r['lat'])*(1 if r['lat-dir']=='N' else -1)); lo=math.radians(float(r['lon'])*(1 if r['lon-dir']=='E' else -1))
    up=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
    radel=math.degrees(math.asin(-V@up/n))
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); ltv=(t.hour+t.minute/60+math.degrees(lo)/15)%24
    flag.append((abs(v-n)>0.5 or radel<0, ltv>=12, math.degrees(la), V[2]/n, radel))
fl_=np.array([f[0] for f in flag]); pmf=np.array([f[1] for f in flag])
print('LS3b flagged',fl_.sum(),'PM share flagged %.3f vs all vector events %.3f (n %d)'%(pmf[fl_].mean(),pmf.mean(),len(flag)))
# LS4
Es=[r['energy'] for r in rows if r['lat'] is not None]
sp=np.array([r['vel'] is not None for r in rows if r['lat'] is not None])
e0=np.array([s.endswith('.0') for s in Es])
for s_ in [False,True]: print('LS4 speed=%s n %d energy .0 share %.3f'%(s_,(sp==s_).sum(),e0[sp==s_].mean()))
print('   Fisher P (no-speed more .0)',round(fisher_exact([[e0[~sp].sum(),(~sp).sum()-e0[~sp].sum()],[e0[sp].sum(),sp.sum()-e0[sp].sum()]],alternative='greater')[1],4))
from collections import Counter
print('   last digit no-speed',sorted(Counter(s[-1] for s,q in zip(Es,sp) if not q).items()))
print('   last digit speed',sorted(Counter(s[-1] for s,q in zip(Es,sp) if q).items()))
# LS5 Vz sign vs latitude: observed vs isotropic-entry simulation at the same sites
lat_=np.array([f[2] for f in flag]); vz=np.array([f[3] for f in flag])
obs=(vz[lat_>0]<0).mean()-(vz[lat_<0]<0).mean()
sims=[]
for _ in range(200):
    zz=[]
    for la in np.radians(lat_):
        e=0.5*np.arccos(1-2*rng.random())  # pdf ~ sin(2e) on [0,90]
        az=rng.random()*2*np.pi
        # motion direction: downward with elevation e (from local horizon), heading az; ENU: horizontal unit (sin az, cos az,0), down -U
        dN=math.cos(e)*math.cos(az); dU=-math.sin(e)
        zz.append(dN*math.cos(la)+dU*math.sin(la))
    zz=np.array(zz); sims.append((zz[lat_>0]<0).mean()-(zz[lat_<0]<0).mean())
sims=np.array(sims)
print('LS5 n',len(flag),'N',(lat_>0).sum(),'S',(lat_<0).sum(),'obs diff %.3f | iso sim mean %.3f sd %.3f | obs-sim %.3f'%(obs,sims.mean(),sims.std(),obs-sims.mean()))
print('   P(Vz<0) N %.3f S %.3f; mean radiant elev %.1f'%((vz[lat_>0]<0).mean(),(vz[lat_<0]<0).mean(),np.mean([f[4] for f in flag])))
