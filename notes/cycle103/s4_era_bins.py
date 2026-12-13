import numpy as np, math, random, io, contextlib
src=open('/workspace/axiom-zero/notes/cycle103/s3_aznull.py').read().split("random.seed(7)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
random.seed(11)
def null_c(e):
    up,east,north=frame(e); se=e['d']; ce=math.sqrt(max(0,1-se*se)); az=random.uniform(0,2*math.pi)
    n=-se*up+ce*(math.cos(az)*north+math.sin(az)*east); return float(toeci(n,e['t'])@apex_eq(e['t']))
def excess(sub,N=500):
    real=np.mean([e['c'] for e in sub]); r=np.array([np.mean([null_c(e) for e in sub]) for _ in range(N)])
    return real, r.mean(), r.std(), len(sub)
for nm,f in [('LS-D <2018 v<19.6',lambda e:e['t'].year<2018 and e['v']<q[1]),('LS-D 2018+ v<19.6',lambda e:e['t'].year>=2018 and e['v']<q[1]),
             ('<2018 fast',lambda e:e['t'].year<2018 and e['v']>=q[1]),('2018+ fast',lambda e:e['t'].year>=2018 and e['v']>=q[1])]:
    r,m,s,n=excess([e for e in V if f(e)]); print(f'{nm}: n {n} real {r:+.3f} null {m:+.3f} sd {s:.3f} excess {r-m:+.3f} z {(r-m)/s:+.1f}')
for lo,hi in [(0,13),(13,16),(16,20),(20,25),(25,80)]:
    r,m,s,n=excess([e for e in V if lo<=e['v']<hi],300); print(f'posthoc v {lo}-{hi}: n {n} real {r:+.3f} null {m:+.3f} excess {r-m:+.3f} z {(r-m)/s:+.1f}')
