
import numpy as np, pandas as pd
exec(open('records.py').read().split('rng=')[0])
rng=np.random.default_rng(2)
clim=X.mean(0); A=X-clim
def recs(X,sign=1):
    Z=sign*X; cm=np.maximum.accumulate(Z,axis=0)
    r=np.zeros_like(Z,dtype=bool); r[1:]=Z[1:]>cm[:-1]; r[0]=True
    return r.sum(1)
def jit(X): return X+rng.uniform(-0.05,0.05,X.shape)
def ma(s,w=31):
    h=w//2; return np.array([s[max(0,i-h):i+h+1].mean() for i in range(len(s))])
# seasons by column index (DJF etc) via month of column label
mon=np.array([int(c[:2]) for c in M.columns])
seas={'DJF':[12,1,2],'MAM':[3,4,5],'JJA':[6,7,8],'SON':[9,10,11]}
def trend_common(w): t=ma(A.mean(1),w); return np.repeat(t[:,None],365,1)
def trend_seas(w):
    T=np.zeros_like(A)
    for s,ms in seas.items():
        c=np.isin(mon,ms); T[:,c]=ma(A[:,c].mean(1),w)[:,None]
    return T
def hinge():
    yr=Y.astype(float); a=A.mean(1)
    best=None
    for k in range(1900,2001,5):
        B=np.column_stack([np.ones(N),yr-1772,np.maximum(0,yr-k)])
        c,res,*_=np.linalg.lstsq(B,a,rcond=None); r=((a-B@c)**2).sum()
        if best is None or r<best[0]: best=(r,k,B@c)
    print('hinge knot',best[1]); return np.repeat(best[2][:,None],365,1)
m=(Y>=1990); m2=(Y>=2016)
obs_h=np.mean([recs(jit(X),1) for _ in range(20)],0); obs_l=np.mean([recs(jit(X),-1) for _ in range(20)],0)
print('obs 1990-2025 hi %.1f lo %.1f; 2016-25 hi %.1f lo %.1f'%(obs_h[m].sum(),obs_l[m].sum(),obs_h[m2].sum(),obs_l[m2].sum()))
print('trend rise (annual mean anomaly) 1772->2025 by MA31 end:', ma(A.mean(1))[[0,-1]], ' last-decade mean anomaly', A.mean(1)[-10:].mean())
for name,T in [('common MA31',trend_common(31)),('common MA21',trend_common(21)),('seasonal MA31',trend_seas(31)),('hinge',hinge())]:
    R=A-T; H=[];L=[];H2=[];L2=[]
    for k in range(300):
        Xs=clim+T+R[rng.permutation(N)]; Xs=jit(Xs)
        h=recs(Xs,1); l=recs(Xs,-1)
        H.append(h[m].sum());L.append(l[m].sum());H2.append(h[m2].sum());L2.append(l[m2].sum())
    H,L,H2,L2=map(np.array,(H,L,H2,L2))
    print('%-14s 1990-25 hi null %.1f±%.1f (P>=obs %.3f) lo %.1f±%.1f | 2016-25 hi %.1f±%.1f (P>=obs %.3f) lo %.1f±%.1f'%(name,H.mean(),H.std(),(H>=obs_h[m].sum()).mean(),L.mean(),L.std(),H2.mean(),H2.std(),(H2>=obs_h[m2].sum()).mean(),L2.mean(),L2.std()))
# residual variance change check
R=A-trend_seas(31)
for a,b in [(1772,1849),(1850,1949),(1950,1989),(1990,2025)]:
    mm=(Y>=a)&(Y<=b); print(a,b,'resid sd %.3f'%R[mm].std())

