import json, numpy as np, math, datetime as dt
from scipy.stats import chi2, mannwhitneyu
rng=np.random.default_rng(105)
D=json.load(open('/workspace/axiom-zero/notes/cycle105/fireball_velcomp.json'))
F=D['fields']; rows=[dict(zip(F,r)) for r in D['data']]
fl=lambda x: None if x is None else float(x)
ev=[]
for r in rows:
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); lat=fl(r['lat']); lon=fl(r['lon'])
    if lat is not None: lat*=(1 if r['lat-dir']=='N' else -1)
    if lon is not None: lon*=(1 if r['lon-dir']=='E' else -1)
    ev.append(dict(t=t,E=fl(r['energy']),lat=lat,lon=lon,v=fl(r['vel']),vx=fl(r['vx']),vy=fl(r['vy']),vz=fl(r['vz'])))
def jd(t): return (t-dt.datetime(2000,1,1,12)).total_seconds()/86400.0
def gmst(t): return math.radians((280.46061837+360.98564736629*jd(t))%360)
eps=math.radians(23.4393)
def sunlon(t):
    d=jd(t); L=(280.460+0.9856474*d)%360; g=math.radians((357.528+0.9856003*d)%360)
    return math.radians(L+1.915*math.sin(g)+0.020*math.sin(2*g))
def ecl2eq(lam,beta=0.0):
    x=math.cos(beta)*math.cos(lam); y=math.cos(beta)*math.sin(lam); z=math.sin(beta)
    return np.array([x, y*math.cos(eps)-z*math.sin(eps), y*math.sin(eps)+z*math.cos(eps)])
def eq2ecl(v):
    x,y,z=v; ye=y*math.cos(eps)+z*math.sin(eps); ze=-y*math.sin(eps)+z*math.cos(eps)
    return math.atan2(ye,x), math.asin(max(-1,min(1,ze)))
def zen_eci(t,lat,lon):
    la,lo=math.radians(lat),math.radians(lon)+gmst(t); return np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
def sunalt(t,lat,lon): return math.degrees(math.asin(zen_eci(t,lat,lon)@ecl2eq(sunlon(t))))
def logit(X,y,it=60):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9; b+=np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(y-p))
    p=1/(1+np.exp(-X@b)); return -2*np.sum(y*np.log(p+1e-12)+(1-y)*np.log(1-p+1e-12)), b
loc=[e for e in ev if e['lat'] is not None]
y=np.array([e['v'] is not None for e in loc],float)
era=np.array([e['t'].year>=2018 for e in loc],float)
lon=np.array([e['lon'] for e in loc]); sec=((lon+180)//45).astype(int)%8
ut=np.array([e['t'].hour+e['t'].minute/60+e['t'].second/3600 for e in loc]); lt=(ut+lon/15)%24
lE=np.log10(np.array([e['E'] for e in loc]))
sa=np.array([sunalt(e['t'],e['lat'],e['lon']) for e in loc])
apx=np.array([zen_eci(e['t'],e['lat'],e['lon'])@ecl2eq(sunlon(e['t'])-math.pi/2) for e in loc])  # sin(apex alt)
print('sanity sun alt>0 share',round((sa>0).mean(),3),'| mean sin(apex alt) by 6h LT',[round(apx[(lt//6)==k].mean(),3) for k in range(4)])
base=np.column_stack([np.ones(len(y)),era]+[(sec==k).astype(float) for k in range(1,8)]+[lE])
d0,_=logit(base,y); d1,b1=logit(np.column_stack([base,apx]),y)
print('F1a apex coef %+.3f LR %.2f P %.2g'%(b1[-1],d0-d1,chi2.sf(d0-d1,1)))
ltb=(lt//6).astype(int); L=np.column_stack([(ltb==k).astype(float) for k in range(1,4)])
d2,_=logit(np.column_stack([base,L]),y); d3,b3=logit(np.column_stack([base,L,apx]),y)
print('F1c apex coef at fixed LT bins %+.3f LR %.2f P %.2g'%(b3[-1],d2-d3,chi2.sf(d2-d3,1)))
# finer LT control (12 two-hour bins) as robustness, post hoc
lt2=(lt//2).astype(int); L2=np.column_stack([(lt2==k).astype(float) for k in range(1,12)])
d4,_=logit(np.column_stack([base,L2]),y); d5,b5=logit(np.column_stack([base,L2,apx]),y)
print('  post hoc 2h LT bins: apex coef %+.3f LR %.2f P %.2g'%(b5[-1],d4-d5,chi2.sf(d4-d5,1)))
bands=[(-91,-30),(-30,0),(0,30),(30,91)]; bi=np.zeros(len(y),int)
for k,(a,b) in enumerate(bands): bi[(sa>=a)&(sa<b)]=k
pm=(lt>=12).astype(float)
B=np.column_stack([base]+[(bi==k).astype(float) for k in range(1,4)])
e0,_=logit(B,y); e1,c1=logit(np.column_stack([B,pm]),y); e2,c2=logit(np.column_stack([B,pm,apx]),y)
print('F1b PM coef without apex %+.3f (LR %.2f) | with apex %+.3f, apex coef %+.3f; LR apex|PM %.2f P %.2g; LR PM|apex %.2f'%(c1[-1],e0-e1,c2[-2],c2[-1],e1-e2,chi2.sf(e1-e2,1), logit(np.column_stack([B,apx]),y)[0]-e2))
# F2
vv=np.array([e['v'] if e['v'] is not None else np.nan for e in loc])
m=(sa>=-30)&(sa<0)&(y==1); am=vv[m&(pm==0)]; pmv=vv[m&(pm==1)]
print('F2 twilight speed: AM n %d median %.2f | PM n %d median %.2f | diff %.2f MW P %.3g'%(len(am),np.median(am),len(pmv),np.median(pmv),np.median(pmv)-np.median(am),mannwhitneyu(pmv,am).pvalue))
# LS-S
SH={'QUA':(283.15,230,49,41,5),'LYR':(32.32,271,34,49,5),'ETA':(45.5,338,-1,66,5),'SDA':(128,340,-16,41,5),'PER':(140.0,48,58,59,5),'ORI':(208,95,16,66,5),'STA':(223,52,15,27,15),'NTA':(230,58,22,29,15),'LEO':(235.27,152,22,71,5),'GEM':(262.2,112,33,35,5)}
V=[e for e in loc if e['vx'] is not None and e['v'] is not None]
rad=[];ls=[];sp=[]
for e in V:
    g=gmst(e['t']); ve=np.array([e['vx'],e['vy'],e['vz']]); c,s=math.cos(g),math.sin(g)
    vi=np.array([c*ve[0]-s*ve[1], s*ve[0]+c*ve[1], ve[2]]); r_=-vi/np.linalg.norm(vi)
    lam,beta=eq2ecl(r_); L_=sunlon(e['t']); rad.append((lam-L_,beta)); ls.append(L_); sp.append(e['v'])
rad=np.array(rad); ls=np.array(ls); sp=np.array(sp)
shv={k:(math.radians(a),ecl2eq_dummy) for k,a in []} if False else None
def matches(lsun):
    out=[]
    for i in range(len(sp)):
        r_=ecl2eq(rad[i,0]+lsun[i],rad[i,1])
        for k,(lm,ra,de,vinf,win) in SH.items():
            dl=(math.degrees(lsun[i])-lm+180)%360-180
            if abs(dl)>win or abs(sp[i]-vinf)>6: continue
            s_=np.array([math.cos(math.radians(de))*math.cos(math.radians(ra)),math.cos(math.radians(de))*math.sin(math.radians(ra)),math.sin(math.radians(de))])
            if math.degrees(math.acos(max(-1,min(1,r_@s_))))<=12: out.append((i,k))
    return out
obs=matches(ls); print('LS-S observed matches',len(obs),[(V[i]['t'].strftime('%Y-%m-%d'),k,V[i]['v']) for i,k in obs])
nul=np.array([len(matches(rng.uniform(0,2*math.pi,len(sp)))) for _ in range(2000)])
print('  null mean %.3f, P(null>=obs) %.4f, n speed-vector events %d'%(nul.mean(),(nul>=len(obs)).mean(),len(sp)))
# LS-D
pairs=[]
for i in range(len(loc)):
    for j in range(i+1,len(loc)):
        dtm=abs((loc[i]['t']-loc[j]['t']).total_seconds())
        if dtm<3600:
            a1,b1_=math.radians(loc[i]['lat']),math.radians(loc[i]['lon']); a2,b2=math.radians(loc[j]['lat']),math.radians(loc[j]['lon'])
            d=6371*math.acos(max(-1,min(1,math.sin(a1)*math.sin(a2)+math.cos(a1)*math.cos(a2)*math.cos(b1_-b2))))
            pairs.append((loc[i]['t'],loc[j]['t'],round(dtm),round(d)))
print('LS-D located pairs dt<1h (any distance):',pairs, '| <1000 km:',sum(p[3]<1000 for p in pairs))
# LS-E
T=np.array(sorted((e['t']-dt.datetime(1988,1,1)).total_seconds()/3600 for e in ev))
def npairs(T,w):
    T=np.sort(T); return int(sum(np.searchsorted(T,T[k]+w,side='left')-k-1 for k in range(len(T))))
for w in [24,6]:
    o=npairs(T,w); nl=np.array([npairs(T+rng.uniform(-360,360,len(T)),w) for _ in range(500)])
    print('LS-E |dt|<%dh: obs %d null mean %.1f ratio %.2f P(null<=obs) %.3f'%(w,o,nl.mean(),o/nl.mean(),(nl<=o).mean()))
