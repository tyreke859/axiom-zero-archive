# post hoc LS3 follow-up: does altitude predict speed availability when altitude is not whole-km heaped, and within the 2012.56+ era? cycle108
import json, numpy as np, datetime as dt
from scipy.stats import chi2
D=json.load(open('fireball_velcomp.json')); F=D['fields']; ev=[]
for r in D['data']:
    r=dict(zip(F,r))
    if r['lat'] is None or r['alt'] is None: continue
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); lon=float(r['lon'])*(1 if r['lon-dir']=='E' else -1)
    a=r['alt']; heap=('.' not in a) or a.split('.')[-1].strip('0')==''
    ev.append((t.year+(t.timetuple().tm_yday-1)/365.25,float(r['energy']),lon,float(a),heap,r['vel'] is not None,t.hour+t.minute/60))
A=np.array(ev,float); yr,E,lon,alt,heap,y,ut=A.T; x=(((ut+lon/15)%24)>=12).astype(float)
def logit(X,yv,it=60):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9; b+=np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(yv-p))
    p=1/(1+np.exp(-X@b)); W=p*(1-p); se=np.sqrt(np.diag(np.linalg.inv(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1])))); return b,se
for nm,m in [('2012.56+ all',yr>=2012.56),('2012.56+ non-heaped alt',(yr>=2012.56)&(heap==0)),('2012.56+ heaped alt',(yr>=2012.56)&(heap==1)),('2005-2012.56',(yr>=2005)&(yr<2012.56))]:
    X=np.column_stack([np.ones(m.sum()),np.log10(E[m]),x[m],alt[m]]); b,se=logit(X,y[m])
    print(f'{nm:26s} n {m.sum():4d} speed frac {y[m].mean():.3f} alt coef {b[3]:+.4f}±{se[3]:.4f}/km  PM coef {b[2]:+.3f}±{se[2]:.3f}')
