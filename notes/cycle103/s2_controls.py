import json, numpy as np, math, datetime as dt, random
exec(open('/workspace/axiom-zero/notes/cycle103/s1.py').read().split("loc=[e for e")[0].split("print('n',len(ev))")[1].replace('','')) if False else None
import importlib.util
src=open('/workspace/axiom-zero/notes/cycle103/s1.py').read()
head=src.split("loc=[e for e")[0]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(head)
loc=[e for e in ev if e['lat'] is not None]
V=[e for e in loc if e['vx'] is not None and e['v'] is not None]
vs=np.array([e['v'] for e in V]); q=np.quantile(vs,[1/3,2/3])
def cval(e,t,sgn=1):
    g=sgn*gmst(t); ve=np.array([e['vx'],e['vy'],e['vz']]); c,s=math.cos(g),math.sin(g)
    vi=np.array([c*ve[0]-s*ve[1], s*ve[0]+c*ve[1], ve[2]]); return float(vi@apex_eq(t)/np.linalg.norm(vi))
def means(fn):
    out=[]
    for lo,hi in [(0,q[0]),(q[0],q[1]),(q[1],99)]:
        out.append(np.mean([fn(e) for e in V if lo<=e['v']<hi]))
    return out
print('real', [round(x,3) for x in means(lambda e:cval(e,e['t']))])
print('wrong rotation sign', [round(x,3) for x in means(lambda e:cval(e,e['t'],-1))])
random.seed(1); ts=[e['t'] for e in V]
sh=[]
for k in range(200):
    random.shuffle(ts); m={id(e):t for e,t in zip(V,ts)}
    sh.append(means(lambda e:cval(e,m[id(e)])))
sh=np.array(sh); print('date-shuffled null mean',sh.mean(0).round(3),'sd',sh.std(0).round(3),'max slow',sh[:,0].max().round(3))
# keep year+UT-time, shuffle only day-of-year? (tests that the signal tracks Earth's orbital direction, not a fixed ECI/ECEF axis)
sh2=[]
for k in range(200):
    out=[]
    for e in V:
        t2=e['t'].replace(year=2001 if e['t'].month==2 and e['t'].day==29 else e['t'].year)+dt.timedelta(days=random.choice([91,182,273]))
        out.append((e,t2))
    m={id(e):t for e,t in out}
    sh2.append(means(lambda e:cval(e,m[id(e)])))
sh2=np.array(sh2); print('season-rotated (+91/182/273 d, same UT time) null mean',sh2.mean(0).round(3),'sd',sh2.std(0).round(3))
