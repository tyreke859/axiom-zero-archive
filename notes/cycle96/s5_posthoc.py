import numpy as np
from s1 import *
rng=np.random.default_rng(9605)
a=arr(gen(EP,'G0')); a=a[(a[:,3]>-140)&(a[:,0]>=1966)&(a[:,0]<=2025)]
doy=np.array([a[i,1]-(np.datetime64(f'{int(a[i,0])}-01-01')-np.datetime64('1900-01-01')).astype(int) for i in range(len(a))])
bins=[0,1,2,3,4,5,6,8,10,14,20,40,400]
def h(sub):
    Ys=np.unique(a[sub,0]); out=[]
    def g(groups):
        G=[]
        for v in groups:
            v=np.sort(v); G.extend(np.diff(v))
        return np.histogram(G,bins)[0]
    o=g([doy[sub&(a[:,0]==y)] for y in Ys])
    pool=lambda y: doy[sub&(a[:,0]!=y)]
    S=np.array([g([rng.choice(pool(y),np.sum(sub&(a[:,0]==y)),replace=False) for y in Ys]) for _ in range(1000)])
    return o,S.mean(0),np.mean(S<=o,0)
for lab,sub in (('all EP',np.ones(len(a),bool)),('genesis E of 105W',a[:,3]>-105),('genesis W of 105W',a[:,3]<=-105)):
    o,m,p=h(sub); print(lab,'n',sub.sum()); print('  '.join(f'{bins[k]}-{bins[k+1]}d {o[k]}/{m[k]:.1f}={o[k]/m[k]:.2f}' for k in range(len(o))),flush=True)
