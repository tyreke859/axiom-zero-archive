import json, numpy as np, math, random, io, contextlib
src=open('/workspace/axiom-zero/notes/cycle103/s1.py').read(); head=src.split("loc=[e for e")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(head)
loc=[e for e in ev if e['lat'] is not None]
V=[e for e in loc if e['vx'] is not None and e['v'] is not None]
vs=np.array([e['v'] for e in V]); q=np.quantile(vs,[1/3,2/3])
def frame(e):
    la,lo=math.radians(e['lat']),math.radians(e['lon'])
    up=np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
    east=np.array([-math.sin(lo),math.cos(lo),0.]); north=np.cross(up,east); return up,east,north
def toeci(vec,t):
    g=gmst(t); c,s=math.cos(g),math.sin(g); return np.array([c*vec[0]-s*vec[1], s*vec[0]+c*vec[1], vec[2]])
for e in V:
    up,east,north=frame(e); ve=np.array([e['vx'],e['vy'],e['vz']]); n=ve/np.linalg.norm(ve)
    e['d']=-(n@up)  # sin elevation of radiant (motion downward)
    e['c']=float(toeci(n,e['t'])@apex_eq(e['t']))
    # apex direction expressed in local frame -> its downward component
    a=apex_eq(e['t']); g=gmst(e['t']); c,s=math.cos(g),math.sin(g); aE=np.array([c*a[0]+s*a[1], -s*a[0]+c*a[1], a[2]])
    e['apex_down']=-(aE@up)
random.seed(7)
def null_c(e):
    up,east,north=frame(e); se=e['d']; ce=math.sqrt(max(0,1-se*se)); az=random.uniform(0,2*math.pi)
    n=-se*up+ce*(math.cos(az)*north+math.sin(az)*east)
    return float(toeci(n,e['t'])@apex_eq(e['t']))
grp=[('slow',0,q[0]),('mid',q[0],q[1]),('fast',q[1],99)]
N=500; res={g:[] for g,_,_ in grp}
for k in range(N):
    for g,lo,hi in grp: res[g].append(np.mean([null_c(e) for e in V if lo<=e['v']<hi]))
for g,lo,hi in grp:
    real=np.mean([e['c'] for e in V if lo<=e['v']<hi]); r=np.array(res[g])
    print(f'{g}: real {real:+.3f} | azimuth-randomized null (same place, time, elevation) mean {r.mean():+.3f} sd {r.std():.3f} | excess {real-r.mean():+.3f} z {(real-r.mean())/r.std():+.1f}')
    print(f'    mean apex downward component at event sites {np.mean([e["apex_down"] for e in V if lo<=e["v"]<hi]):+.3f}')
