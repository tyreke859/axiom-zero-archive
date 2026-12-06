
import numpy as np, json
from scipy import stats
A=np.array(json.load(open('storms.json')))
def santer(y,x):
    b,a=np.polyfit(x,y,1); r=y-(a+b*x); n=len(y)
    r1=np.corrcoef(r[:-1],r[1:])[0,1]; ne=n*(1-r1)/(1+r1)
    se=np.sqrt(np.sum(r**2)/(ne-2))/np.sqrt(np.sum((x-x.mean())**2))
    p=2*stats.t.sf(abs(b/se),ne-2); return b*100,p,r1
def mpws(y,x):
    s=[(y[j]-y[i])/(x[j]-x[i]) for i in range(len(x)) for j in range(i+1,len(x))]
    rho,p=stats.spearmanr(x,y); return np.median(s)*100,p
for mode,col in (('fix',1),('span',2)):
  for thr in (2.0,):
    for lo,hi in ((1878,2008),(1900,2008),(1903,1994),(1878,2025),(1900,2025),(1903,2025)):
        yrs=np.arange(lo,hi+1)
        sh=np.array([np.sum((A[:,0]==y)&(A[:,col]<=thr)) for y in yrs],float)
        lg=np.array([np.sum((A[:,0]==y)&(A[:,col]>thr)) for y in yrs],float)
        tot=sh+lg
        out=[]
        for nm,y in (('all',tot),('short',sh),('long',lg)):
            b,p,r1=santer(y,yrs); m,pm=mpws(y,yrs)
            out.append(f"{nm} OLS {b:+.2f} (p {p:.3f}) MPWS {m:+.2f} (p {pm:.3f})")
        print(mode,lo,hi,' | '.join(out))
