# H30.3 threshold-crossing test: duration distribution by era
import json, numpy as np
S=json.load(open('../cycle77/storms2.json'))
rng=np.random.default_rng(1)
eras=((1966,1998),(1999,2025),(1966,2004),(2005,2025))
bins=[0,1,2,3,4,6,10,100]
def counts(lo,hi,key='dur'):
    yrs=np.arange(lo,hi+1)
    M=np.zeros((len(yrs),len(bins)-1))
    for s in S:
        if lo<=s['yr']<=hi:
            d=s[key]; j=np.searchsorted(bins,d,side='left')-1  # bin (a,b]
            M[s['yr']-lo,j]+=1
    return M
labs=[f'({bins[i]},{bins[i+1]}]' for i in range(len(bins)-1)]
for key in ('dur','tropdur'):
  print('==',key)
  for (a,b),(c,d) in (((1966,1998),(1999,2025)),((1966,2004),(2005,2025))):
    A=counts(a,b,key);B=counts(c,d,key)
    ma,mb=A.mean(0),B.mean(0)
    # bootstrap years for ratio CI
    R=[]
    for _ in range(4000):
        ia=rng.integers(0,len(A),len(A)); ib=rng.integers(0,len(B),len(B))
        R.append((B[ib].mean(0)+1e-9)/(A[ia].mean(0)+1e-9))
    R=np.array(R)
    print(f'{a}-{b} vs {c}-{d}')
    for i,l in enumerate(labs):
        lo,hi=np.percentile(R[:,i],[2.5,97.5])
        print(f'  {l:9s} {ma[i]:5.2f} -> {mb[i]:5.2f}  ratio {mb[i]/ma[i]:4.2f} [{lo:.2f},{hi:.2f}]')
    for th in (2,3,4,6):
        ga=(A[:,np.array(bins[:-1])>=th]).sum(1); gb=(B[:,np.array(bins[:-1])>=th]).sum(1)
        print(f'  >{th}d: {ga.mean():.2f} -> {gb.mean():.2f} ratio {gb.mean()/ga.mean():.2f}')
# shift test: does 2005-25 survival curve look like 1966-2004 shifted by delta days, times k?
def surv(lo,hi,grid,key='dur'):
    n=hi-lo+1; d=np.array([s[key] for s in S if lo<=s['yr']<=hi])
    return np.array([(d>g).sum()/n for g in grid]), d
grid=np.arange(0.25,10.01,0.25)
sa,da=surv(1966,2004,grid); sb,db=surv(2005,2025,grid)
print('\nmedian dur 1966-2004 %.2f (n %d), 2005-25 %.2f (n %d)'%(np.median(da),len(da),np.median(db),len(db)))
print('mean dur %.2f vs %.2f'%(da.mean(),db.mean()))
best=None
for dl in np.arange(-1,1.51,0.25):
    sh=np.array([(da+dl>g).sum()/39 for g in grid])
    for k in np.arange(0.8,1.61,0.01):
        e=np.sum((np.sqrt(k*sh)-np.sqrt(sb))**2)
        if best is None or e<best[0]: best=(e,dl,k)
print('best fit shift delta %.2f d, scale k %.2f, err %.4f'%(best[1],best[2],best[0]))
for dl in (0,0.25,0.5,0.75):
    sh=np.array([(da+dl>g).sum()/39 for g in grid]); k=np.arange(0.8,1.61,0.01)
    e=[np.sum((np.sqrt(kk*sh)-np.sqrt(sb))**2) for kk in k]; j=int(np.argmin(e))
    print(f'  delta {dl}: best k {k[j]:.2f} err {e[j]:.4f}')
# survival ratio at thresholds
for g in (0.5,1,1.5,2,2.5,3,4,5,6,8):
    i=int(round(g/0.25))-1
    print(f'  P>{g}: {sa[i]:.2f} -> {sb[i]:.2f} ratio {sb[i]/sa[i]:.2f}')
