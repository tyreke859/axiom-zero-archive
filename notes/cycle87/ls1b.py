exec(open('ls1.py').read().split("print('places'")[0])
import numpy as np
coreset=set(); 
for c in bym: pass
best={}
for k,cb in place2cbsa.items():
    if cb not in best or tot[k]>tot[best[cb]]: best[cb]=k
cores=set(best.values())
nc=np.array([tot[k] for k in place2cbsa if k not in cores],float)
co=np.array([tot[k] for k in cores],float)
def hill(x,xmin):
    x=x[x>=xmin]; n=len(x); z=(n-1)/np.sum(np.log(x/xmin)); return round(z,3), round(z/np.sqrt(n),3), n
for xmin in (5e4,1e5,2e5): print('xmin',xmin,'non-core',hill(nc,xmin),'core',hill(co,xmin))
for lo,hi in ((1e5,2e5),(2e5,4e5),(4e5,8e5),(8e5,1e7)):
    a=((nc>=lo)&(nc<hi)).sum(); b=((co>=lo)&(co<hi)).sum(); print(f'bin {lo:.0e}-{hi:.0e}: non-core {a}, core {b}, non-core share {a/(a+b):.2f}')
print('largest non-core', sorted([(tot[k],name[k]) for k in place2cbsa if k not in cores],reverse=True)[:6])
