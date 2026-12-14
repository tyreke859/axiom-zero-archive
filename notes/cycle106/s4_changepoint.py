import json,numpy as np,datetime as dt
D=json.load(open('fireball_velcomp.json')); F=D['fields']; R=[dict(zip(F,r)) for r in D['data']]
def sig(s): return len(s.replace('.','').lstrip('0').rstrip('0')) if '.' not in s else len(s.replace('.','').lstrip('0'))
t=np.array([(dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S')-dt.datetime(2000,1,1)).days/365.25+2000 for r in R]); o=np.argsort(t); t=t[o]
series={'E>=3sig':np.array([sig(r['energy'])>=3 for r in R],float)[o],
        'alt listed':np.array([r['alt'] is not None for r in R],float)[o],
        'speed listed':np.array([r['vel'] is not None for r in R],float)[o]}
def ll(x):
    p=x.mean(); 
    return 0 if p in (0,1) else len(x)*(p*np.log(p)+(1-p)*np.log(1-p))
for k,x in series.items():
    best=None
    for i in range(30,len(x)-30):
        L=ll(x[:i])+ll(x[i:])
        if best is None or L>best[0]: best=(L,i)
    L,i=best; gain=2*(L-ll(x))
    # second-best location outside ±1 yr of best
    alt=max((ll(x[:j])+ll(x[j:]),j) for j in range(30,len(x)-30) if abs(t[j]-t[i])>1)
    print('%-13s change-point %.2f  before %.3f (n %d) after %.3f (n %d) 2ΔlogL %.1f | best outside ±1y: %.2f (2ΔlogL %.1f)'%(k,t[i],x[:i].mean(),i,x[i:].mean(),len(x)-i,gain,t[alt[1]],2*(alt[0]-ll(x))))
