import json, numpy as np, datetime as dt, math, itertools
D=json.load(open('/workspace/axiom-zero/notes/cycle103/fireball_velcomp.json'))
F=D['fields']; rows=[dict(zip(F,r)) for r in D['data']]
fl=lambda x: None if x is None else float(x)
ev=[]
for r in rows:
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S')
    lat=fl(r['lat']); lon=fl(r['lon'])
    if lat is not None: lat*=(1 if r['lat-dir']=='N' else -1)
    if lon is not None: lon*=(1 if r['lon-dir']=='E' else -1)
    ev.append(dict(t=t,E=fl(r['energy']),lat=lat,lon=lon,alt=fl(r['alt']),v=fl(r['vel']),vx=fl(r['vx']),vy=fl(r['vy']),vz=fl(r['vz'])))
print('n',len(ev))
def lst(e):
    h=e['t'].hour+e['t'].minute/60+e['t'].second/3600; return (h+e['lon']/15)%24
def jd(t): return (t-dt.datetime(2000,1,1,12)).total_seconds()/86400.0
def gmst(t): d=jd(t); return math.radians((280.46061837+360.98564736629*d)%360)
def sunlon(t):
    d=jd(t); L=(280.460+0.9856474*d)%360; g=math.radians((357.528+0.9856003*d)%360)
    return math.radians(L+1.915*math.sin(g)+0.020*math.sin(2*g))
eps=math.radians(23.4393)
def apex_eq(t):
    lam=sunlon(t)-math.pi/2
    x=math.cos(lam); y=math.sin(lam)
    return np.array([x, y*math.cos(eps), y*math.sin(eps)])
def tstat(a):
    a=np.array(a); m=a.mean(); s=a.std(ddof=1)/math.sqrt(len(a)); z=m/s
    return m, z, math.erfc(abs(z)/math.sqrt(2))  # two-sided normal approx
def rayleighA(h,k):
    m=np.mean(np.exp(2j*np.pi*k*np.array(h)/24)); return 2*abs(m),(np.angle(m)*24/(2*np.pi*k))%(24/k),math.exp(-len(h)*abs(m)**2)
loc=[e for e in ev if e['lat'] is not None]
V=[e for e in loc if e['vx'] is not None and e['v'] is not None]
print('loc',len(loc),'V',len(V))
vs=np.array([e['v'] for e in V]); q=np.quantile(vs,[1/3,2/3]); print('cuts',q)
for e in V:
    g=gmst(e['t']); ve=np.array([e['vx'],e['vy'],e['vz']])
    c,s=math.cos(g),math.sin(g)
    vi=np.array([c*ve[0]-s*ve[1], s*ve[0]+c*ve[1], ve[2]])  # ECEF->ECI (rotate by +GMST)
    e['c']=float(vi@apex_eq(e['t'])/np.linalg.norm(vi))
    la,lo=math.radians(e['lat']),math.radians(e['lon'])
    u=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
    e['el']=math.degrees(math.asin(-ve@u/np.linalg.norm(ve)))
groups={'slow':[e for e in V if e['v']<q[0]],'mid':[e for e in V if q[0]<=e['v']<q[1]],'fast':[e for e in V if e['v']>=q[1]]}
print('F1/F2 apex cosine (direction of motion vs Earth apex):')
for k,g in groups.items():
    m,z,p=tstat([e['c'] for e in g]); fr=np.mean([e['c']>0 for e in g])
    print(f'  {k} n={len(g)} mean c {m:+.3f} z {z:+.2f} P {p:.2g} frac c>0 {fr:.2f}')
# finer: speed bins
for lo_,hi_ in [(0,13),(13,16),(16,20),(20,25),(25,80)]:
    g=[e['c'] for e in V if lo_<=e['v']<hi_]
    if g: print(f'  v {lo_}-{hi_}: n={len(g)} mean c {np.mean(g):+.3f}')
# sanity: the sun direction cosine (helion/antihelion)
# F3 selection
bins=[0,6,12,18,24]
hs_all=np.array([lst(e) for e in loc]); hasv=np.array([e['v'] is not None for e in loc])
tot=np.histogram(hs_all,bins)[0]; wv=np.histogram(hs_all[hasv],bins)[0]
fr=wv/tot; f0=hasv.mean()
exp1=tot*f0; chi=sum((wv-exp1)**2/exp1+((tot-wv)-(tot-exp1))**2/(tot-exp1))
print('F3 located',len(loc),'with speed',hasv.sum(),'overall frac',round(f0,3),'by bin',[round(x,3) for x in fr],'chi2(3df)',round(chi,2))
# era split of selection
for nm,sel in [('pre2018',[e['t'].year<2018 for e in loc]),('post',[e['t'].year>=2018 for e in loc])]:
    sel=np.array(sel); t_=np.histogram(hs_all[sel],bins)[0]; w_=np.histogram(hs_all[sel&hasv],bins)[0]
    print('  ',nm,'frac by bin',[round(a/b,3) for a,b in zip(w_,t_)], 'n',t_.tolist())
# LS-A
bad=[e for e in V if e['el']<0]; good=[e for e in V if e['el']>=0]
print('LS-A bad',len(bad))
def elev(e,vec):
    la,lo=math.radians(e['lat']),math.radians(e['lon'])
    u=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
    return math.degrees(math.asin(-vec@u/np.linalg.norm(vec)))
ops={}
for i in range(3):
    ops[f'flip{"xyz"[i]}']=lambda v,i=i: v*np.array([-1 if j==i else 1 for j in range(3)])
for p in itertools.permutations(range(3)):
    if p!=(0,1,2): ops[f'perm{p}']=lambda v,p=p: v[list(p)]
ops['flipall']=lambda v:-v
ops['lon_sign']=None
for nm,op in ops.items():
    if op is None: continue
    eb=[elev(e,op(np.array([e['vx'],e['vy'],e['vz']]))) for e in bad]
    eg=[elev(e,op(np.array([e['vx'],e['vy'],e['vz']]))) for e in good]
    nfix=sum(10<=x<=80 for x in eb)
    print(f'  {nm}: bad->{[round(x,1) for x in eb]} fixed(10-80) {nfix}/5; good below horizon {np.mean(np.array(eg)<0):.2f}')
# alternative: location errors — lat sign or lon sign flipped
for nm,f in [('latflip',lambda e:(-e['lat'],e['lon'])),('lonflip',lambda e:(e['lat'],-e['lon']))]:
    out=[]
    for e in bad:
        la,lo=f(e); la,lo=math.radians(la),math.radians(lo)
        u=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]); ve=np.array([e['vx'],e['vy'],e['vz']])
        out.append(round(math.degrees(math.asin(-ve@u/np.linalg.norm(ve))),1))
    print('  ',nm,out)
for e in bad: print('   bad',e['t'],e['lat'],e['lon'],e['alt'],e['v'],e['vx'],e['vy'],e['vz'],'c',round(e['c'],2))
# LS-B
L=[e for e in loc if e['E'] is not None]; Es=np.array([e['E'] for e in L]); med=np.median(Es)
for nm,g in [('low',[e for e in L if e['E']<med]),('high',[e for e in L if e['E']>=med])]:
    a2,t2,p2=rayleighA([lst(e) for e in g],2); print(f'LS-B {nm} n={len(g)} A2 {a2:.2f} t2 {t2:.1f} P {p2:.2g}')
noon=[e['E'] for e in L if 9<=lst(e)<15]; mid=[e['E'] for e in L if lst(e)>=21 or lst(e)<3]
print('  noon n',len(noon),'min',min(noon),'p10',np.quantile(noon,.1),'median',np.median(noon),'| midnight n',len(mid),'min',min(mid),'p10',np.quantile(mid,.1),'median',np.median(mid))
# LS-C
def mw(a,b):
    a=np.array(a);b=np.array(b); allv=np.concatenate([a,b]); r=allv.argsort().argsort()+1.0
    # ties: average ranks
    from collections import defaultdict
    d=defaultdict(list)
    for i,x in enumerate(allv): d[x].append(r[i])
    r=np.array([np.mean(d[x]) for x in allv])
    U=r[:len(a)].sum()-len(a)*(len(a)+1)/2; mu=len(a)*len(b)/2; sd=math.sqrt(len(a)*len(b)*(len(a)+len(b)+1)/12)
    z=(U-mu)/sd; return z, math.erfc(abs(z)/math.sqrt(2))
sa=[e['alt'] for e in groups['slow'] if e['alt'] is not None]; fa=[e['alt'] for e in groups['fast'] if e['alt'] is not None]; ma=[e['alt'] for e in groups['mid'] if e['alt'] is not None]
z,p=mw(fa,sa); print(f'LS-C alt median slow {np.median(sa):.1f} (n{len(sa)}) mid {np.median(ma):.1f} fast {np.median(fa):.1f} (n{len(fa)}) diff {np.median(fa)-np.median(sa):.1f} z {z:.2f} P {p:.2g}')
json.dump([dict(t=str(e['t']),v=e['v'],c=e['c'],el=e['el'],lat=e['lat'],lon=e['lon'],alt=e['alt'],E=e['E']) for e in V],open('/workspace/axiom-zero/notes/cycle103/derived.json','w'))
