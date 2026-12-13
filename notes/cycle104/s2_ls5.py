import io,contextlib,numpy as np
src=open('/workspace/axiom-zero/notes/cycle104/s1.py').read().split("# LS4")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
from scipy.stats import chi2
ha=(lt-12)  # hours from local noon; PM = lt in [12,24)
pm=(lt>=12).astype(float)
bands=[(-91,-30),(-30,0),(0,30),(30,91)]
bi=np.zeros(len(y),int)
for k,(a,b) in enumerate(bands):
    m=(sa>=a)&(sa<b); bi[m]=k
    print(f'band {a}..{b}: AM n {int((m&(pm==0)).sum())} frac {y[m&(pm==0)].mean():.3f} | PM n {int((m&(pm==1)).sum())} frac {y[m&(pm==1)].mean():.3f} | diff {y[m&(pm==1)].mean()-y[m&(pm==0)].mean():+.3f}')
lE=np.log10(En)
B=np.column_stack([base]+[(bi==k).astype(float) for k in range(1,4)]+[lE])
d1=logit(B,y); d2=logit(np.column_stack([B,pm]),y)
# coefficient sign
def coef(X,y,it=50):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9; b+=np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(y-p))
    return b
bb=coef(np.column_stack([B,pm]),y)
print('LS5 PM coef',round(bb[-1],3),'LR',round(d1-d2,2),'P',round(chi2.sf(d1-d2,1),4),'| logE coef',round(bb[-2],3))
dnoE=logit(np.column_stack([base]+[(bi==k).astype(float) for k in range(1,4)]),y); print('post hoc: logE LR given base+band',round(dnoE-d1,2),'P',round(chi2.sf(dnoE-d1,1),5))
# energy by speed presence AM/PM
for s in [0,1]:
    m=y==s; print(' median E speed=%d: AM %.2f PM %.2f'%(s,np.median(En[m&(pm==0)]),np.median(En[m&(pm==1)])))
# altitude digit distribution
from collections import Counter
A=[e for e in loc if e['alt'] is not None]
dig=Counter(e['alt'].split('.')[-1] for e in A); print('alt decimal digits',sorted(dig.items()))
yr=Counter((e['t'].year//5)*5 for e in A); y37=Counter((e['t'].year//5)*5 for e in A if e['alt']=='37.0')
print('37.0 share by 5-yr',[(k,y37[k],yr[k]) for k in sorted(yr)])
noalt=Counter((e['t'].year//5)*5 for e in loc if e['alt'] is None); print('located, no alt by 5-yr',sorted(noalt.items()))
vdig=Counter(str(e['v']).split('.')[-1] for e in loc if e['v'] is not None); print('speed decimal digits',sorted(vdig.items()))
