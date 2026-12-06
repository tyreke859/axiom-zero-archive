
import numpy as np, pandas as pd
d=pd.read_csv('cet_daily.txt',sep=r'\s+',skiprows=1,names=['date','v'])
d['v']=pd.to_numeric(d.v,errors='coerce'); d['date']=pd.to_datetime(d.date,errors='coerce',format='%Y-%m-%d'); d=d.dropna(); d=d[d.v>-90]
d=d[~((d.date.dt.month==2)&(d.date.dt.day==29))]
d['y']=d.date.dt.year; d['doy']=d.date.dt.strftime('%m-%d')
M=d.pivot(index='y',columns='doy',values='v').loc[1772:2025]
print(M.shape, int(M.isna().sum().sum()))
X=M.values; Y=M.index.values; N=len(Y)
rng=np.random.default_rng(1)
def recs(X,sign=1):
    Z=sign*X
    cm=np.maximum.accumulate(Z,axis=0)
    r=np.zeros_like(Z,dtype=bool); r[1:]=Z[1:]>cm[:-1]; r[0]=True
    return r.sum(1)
def jit(X): return X+rng.uniform(-0.05,0.05,X.shape)
J=20
hi=np.mean([recs(jit(X),1) for _ in range(J)],0); lo=np.mean([recs(jit(X),-1) for _ in range(J)],0)
n=np.arange(1,N+1); exp=365/n
np.save('hilo.npy',np.vstack([Y,hi,lo,exp]))
# year-permutation null: per-period totals
periods=[(1800,1849),(1850,1899),(1900,1949),(1950,1989),(1990,2025),(2016,2025)]
def tot(arr,a,b): m=(Y>=a)&(Y<=b); return arr[m].sum()
P=400; nullh={p:[] for p in periods}
for k in range(P):
    perm=rng.permutation(N); Xp=jit(X[perm])
    h=recs(Xp,1)
    for p in periods: nullh[p].append(tot(h,*p))
for p in periods:
    nh=np.array(nullh[p])
    print(p,'hi obs %.1f lo obs %.1f iid exp %.1f | null hi mean %.1f sd %.1f | hi/exp %.2f lo/exp %.2f  z_hi %.1f'%(tot(hi,*p),tot(lo,*p),tot(exp,*p),nh.mean(),nh.std(),tot(hi,*p)/tot(exp,*p),tot(lo,*p)/tot(exp,*p),(tot(hi,*p)-nh.mean())/nh.std()))
print('total hi',hi.sum(),'lo',lo.sum(),'exp',exp.sum())
for yy in range(2014,2026): i=list(Y).index(yy); print(yy,round(hi[i],1),round(lo[i],1),round(exp[i],2))

