
import numpy as np, pandas as pd
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
rng=np.random.default_rng(635)
m=(Y>=1990); m2=(Y>=2016)
obs_h=np.mean([recs(jit(X),1) for _ in range(20)],0); obs_l=np.mean([recs(jit(X),-1) for _ in range(20)],0)
nh=pd.read_csv('hadcrut_nh.csv').set_index('Time').iloc[:,0]
a=pd.Series(A.mean(1),index=Y)
fit=(Y>=1850)&(Y<=1989)
x=nh.reindex(Y).values
for smooth,fy in [(1,1989),(11,1989),(11,2025)]:
    fit=(Y>=1850)&(Y<=fy)
    xs=pd.Series(x,index=Y).rolling(smooth,center=True,min_periods=1).mean().values if smooth>1 else x.copy()
    xs=np.array(xs,dtype=float)
    b,c=np.polyfit(xs[fit],a.values[fit],1)
    pre=Y<1850; xs[pre]=np.nanmean(xs[(Y>=1850)&(Y<=1879)])
    t=c+b*xs
    pred=t[m].mean()-t[(Y>=1961)&(Y<=1990)].mean(); act=a.values[m].mean()-a.values[(Y>=1961)&(Y<=1990)].mean()
    print('fit to %d; NH smooth %d: beta %.2f (fit 1850-1989, r %.2f); 1990-2025 mean anomaly vs 1961-90: predicted %.2f, actual %.2f'%(fy,smooth,b,np.corrcoef(xs[fit],a.values[fit])[0,1],pred,act))
    T=np.repeat(t[:,None],365,1); R=A-T
    H=[];L=[];H2=[];L2=[]
    for k in range(300):
        Xs=jit(clim+T+R[rng.permutation(N)]); h=recs(Xs,1); l=recs(Xs,-1)
        H.append(h[m].sum());L.append(l[m].sum());H2.append(h[m2].sum());L2.append(l[m2].sum())
    H,L,H2,L2=map(np.array,(H,L,H2,L2))
    print('   null 1990-25 hi %.1f±%.1f (obs %.1f, P>= %.2f) lo %.1f±%.1f (obs %.1f, P<= %.2f) | 2016-25 hi %.1f±%.1f (obs %.1f, P>= %.2f) lo %.1f±%.1f (obs %.1f)'%(H.mean(),H.std(),obs_h[m].sum(),(H>=obs_h[m].sum()).mean(),L.mean(),L.std(),obs_l[m].sum(),(L<=obs_l[m].sum()).mean(),H2.mean(),H2.std(),obs_h[m2].sum(),(H2>=obs_h[m2].sum()).mean(),L2.mean(),L2.std(),obs_l[m2].sum()))

