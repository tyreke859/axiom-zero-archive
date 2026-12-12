import json, numpy as np, datetime as dt
D=json.load(open('/workspace/axiom-zero/notes/cycle102/fireball_velcomp.json'))
F=D['fields']; rows=[dict(zip(F,r)) for r in D['data']]
def fl(x): return None if x is None else float(x)
ev=[]
for r in rows:
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S')
    lat=fl(r['lat']); lon=fl(r['lon'])
    if lat is not None: lat*= (1 if r['lat-dir']=='N' else -1)
    if lon is not None: lon*= (1 if r['lon-dir']=='E' else -1)
    ev.append(dict(t=t,E=fl(r['energy']),I=fl(r['impact-e']),Es=r['energy'],Is=r['impact-e'],lat=lat,lon=lon,alt=fl(r['alt']),v=fl(r['vel']),vx=fl(r['vx']),vy=fl(r['vy']),vz=fl(r['vz'])))
print('n',len(ev),'loc',sum(e['lat'] is not None for e in ev),'vel',sum(e['v'] is not None for e in ev),'vcomp',sum(e['vx'] is not None for e in ev))
def lst(e): 
    h=e['t'].hour+e['t'].minute/60+e['t'].second/3600
    return (h+e['lon']/15)%24
def harm(h,k=1):
    m=np.mean(np.exp(2j*np.pi*k*np.array(h)/24)); return 2*abs(m), (np.angle(m)*24/(2*np.pi*k))%(24/k), np.exp(-len(h)*abs(m)**2)
# LS1
V=[e for e in ev if e['v'] is not None and e['lat'] is not None]
vs=np.array([e['v'] for e in V]); q=np.quantile(vs,[1/3,2/3]); print('LS1 n',len(V),'tertile cuts',q)
for name,sel in [('slow',vs<q[0]),('mid',(vs>=q[0])&(vs<q[1])),('fast',vs>=q[1])]:
    h=[lst(e) for e,s in zip(V,sel) if s]
    a1,t1,p1=harm(h,1); a2,t2,p2=harm(h,2)
    print(f'  {name} n={len(h)} v {vs[sel].min():.1f}-{vs[sel].max():.1f}  A1 {a1:.2f} t1 {t1:.1f} p1 {p1:.2g} | A2 {a2:.2f} t2 {t2:.1f} p2 {p2:.2g}')
    print('    6-h bins 0-6,6-12,12-18,18-24:', np.histogram(h,[0,6,12,18,24])[0].tolist())
# LS2
C=[e for e in ev if e['vx'] is not None and e['lat'] is not None]
el=[]
for e in C:
    la,lo=np.radians(e['lat']),np.radians(e['lon'])
    u=np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
    v=np.array([e['vx'],e['vy'],e['vz']]); vn=np.linalg.norm(v)
    el.append(np.degrees(np.arcsin(-v@u/vn))); e['el']=el[-1]; e['vn']=vn
el=np.array(el); print('LS2 n',len(el),'el<0',(el<0).sum(), f'{(el<0).mean():.3f}','median',np.median(el), 'quartiles',np.quantile(el,[.25,.75]))
print('  |v|-vel max diff',max(abs(e['vn']-e['v']) for e in C))
print('  el<0 cases:',[(e['t'].date().isoformat(),round(e['el'],1),e['lat'],e['lon']) for e in C if e['el']<0][:15])
# isotropic expectation for el in bins of 10 deg: P ∝ sin^2 boundaries
b=np.arange(0,91,10); exp=np.diff(np.sin(np.radians(b))**2)*len(el[el>0]); obs=np.histogram(el[el>0],b)[0]
print('  obs',obs.tolist()); print('  exp',np.round(exp,1).tolist())
# LS3
P=[e for e in ev if e['E'] and e['I']]
x=np.log10([e['E'] for e in P]); y=np.log10([e['I'] for e in P])
b1,a1=np.polyfit(x,y,1); print('LS3 n',len(P),'fit log I = %.4f + %.4f log E'%(a1,b1))
def halfunit(s):
    return 0.5*10**(-len(s.split('.')[1])) if '.' in s else 0.5
dev=[]
for e,xi,yi in zip(P,x,y):
    pred=a1+b1*xi
    tol=np.log10(1+halfunit(e['Is'])/e['I'])+b1*np.log10(1+halfunit(e['Es'])/e['E'])+1e-9
    dev.append((abs(yi-pred)>tol, yi-pred, e))
nd=sum(d[0] for d in dev); print('  deviants',nd, f'{nd/len(P):.3f}')
# Brown 2002 formula: I = 8.2508 * Ekt^0.885, Ekt = E*1e10/4.184e12
dB=[(np.log10(e['I'])-np.log10(8.2508*(e['E']*1e10/4.184e12)**0.885)) for e in P]
print('  Brown2002 residual dex: median %.4f, 5-95%% %s'%(np.median(dB),np.round(np.quantile(dB,[.05,.95]),4)))
devs=[d for d in dev if d[0]]
yrs=[d[2]['t'].year for d in devs]
print('  deviant years', sorted(yrs)[:60])
print('  largest residuals', sorted([(round(d[1],3),d[2]['t'].date().isoformat(),d[2]['Es'],d[2]['Is']) for d in devs], key=lambda z:-abs(z[0]))[:12])
