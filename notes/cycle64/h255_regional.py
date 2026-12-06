
import numpy as np, pandas as pd, sys
import os; os.chdir('../cycle63'); exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
rng=np.random.default_rng(645)
m=(Y>=1990)&(Y<=2020); m2=(Y>=2011)&(Y<=2020); base=(Y>=1961)&(Y<=1990)
obs_h=np.mean([recs(jit(X),1) for _ in range(20)],0); obs_l=np.mean([recs(jit(X),-1) for _ in range(20)],0)
def be(fn):
    rows=[l.split() for l in open(fn) if l.strip() and not l.startswith('%')]
    df=pd.DataFrame([(int(r[0]),int(r[1]),float(r[2])) for r in rows],columns=['y','m','a'])
    g=df.groupby('y').a; ann=g.mean()[g.count()==12]
    return ann
a=pd.Series(A.mean(1),index=Y)
preds={'France':be('../cycle64/france-TAVG-Trend.txt'),'Germany':be('../cycle64/germany-TAVG-Trend.txt'),'Europe(incl UK)':be('../cycle64/europe-TAVG-Trend.txt'),
       'NH HadCRUT5':pd.read_csv('hadcrut_nh.csv').set_index('Time').iloc[:,0]}
NP=int(sys.argv[1]) if len(sys.argv)>1 else 200
print('WINDOW 1990-2020 / 2011-2020; obs 1990-25 hi %.1f lo %.1f | 2016-25 hi %.1f lo %.1f'%(obs_h[m].sum(),obs_l[m].sum(),obs_h[m2].sum(),obs_l[m2].sum()))
for name,s in preds.items():
    x=s.reindex(Y).values.astype(float)
    print(name,'coverage %d-%d'%(s.index.min(),s.index.max()))
    for smooth,f0,f1,pre in [(11,1850,1989,'flat'),(11,1850,1989,'pred'),(11,1900,1989,'pred'),(1,1850,1989,'pred')]:
        xs=pd.Series(x,index=Y).rolling(smooth,center=True,min_periods=max(1,smooth//2)).mean().values
        fit=(Y>=f0)&(Y<=f1)&np.isfinite(xs)
        b,c=np.polyfit(xs[fit],a.values[fit],1); r=np.corrcoef(xs[fit],a.values[fit])[0,1]
        xs=xs.copy()
        if pre=='flat' or not np.isfinite(xs[Y<1850]).all():  # gaps filled with 1850-79 mean
            fillmask=(Y<1850) if pre=='flat' else ~np.isfinite(xs)
            xs[fillmask]=np.nanmean(xs[(Y>=1850)&(Y<=1879)]); pre_used='flat' if pre=='flat' else 'pred(gaps flat)'
        else: pre_used='pred'
        xs[Y>2020]=xs[Y==2020][0] if np.isfinite(xs[Y==2020][0]) else np.nanmean(xs[(Y>=2010)&(Y<=2020)])
        t=c+b*xs
        pred=t[m].mean()-t[base].mean(); act=a.values[m].mean()-a.values[base].mean()
        T=np.repeat(t[:,None],365,1); R=A-T
        H=[];L=[];H2=[]
        for k in range(NP):
            Xs=jit(clim+T+R[rng.permutation(N)]); h=recs(Xs,1); l=recs(Xs,-1)
            H.append(h[m].sum());L.append(l[m].sum());H2.append(h[m2].sum())
        H,L,H2=map(np.array,(H,L,H2))
        print('  ma%-2d fit %d-%d pre1850 %-15s beta %.2f r %.2f | 1990-25 shift pred %.2f act %.2f | hi %.1f±%.1f P>=%.3f lo %.1f±%.1f P<=%.3f | 16-25 hi %.1f P>=%.2f'%(
            smooth,f0,f1,pre_used,b,r,pred,act,H.mean(),H.std(),(H>=obs_h[m].sum()).mean(),L.mean(),L.std(),(L<=obs_l[m].sum()).mean(),H2.mean(),(H2>=obs_h[m2].sum()).mean()))
