# Follow-up on the only unknown MI hit that survived the shift null: SunspotArea vs declustered M7 counts (MI lag 23 mo)
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, load_all, scan
M,A=load_all.load(); c=scan.CFG['monthly']; rng=np.random.default_rng(3)
idx,x,y=scan.prep('monthly','SunspotArea','Quakes_M7decl',M); mo=np.array([p.month for p in idx])
xd,yd=scan.deseason(scan.detrend(x),mo),scan.deseason(scan.detrend(y),mo)
u,pa=scan.ar_resid(xd,24); v,pb=scan.ar_resid(yd,24); m=min(len(u),len(v)); u,v=u[-m:],v[-m:]; iw=idx[-m:]
print('AR orders',pa,pb,' distinct quake residual values:',len(np.unique(np.round(v,6))))
k=23; uu=u[:m-k]; vv=v[k:]; raw=y[-m:][k:]
print('mean |sunspot-area residual| 23 months before months with >=1 quake vs none:',np.abs(uu[raw>0]).mean().round(1),np.abs(uu[raw==0]).mean().round(1))
print('mean sunspot-area residual (signed) same split:',uu[raw>0].mean().round(1),uu[raw==0].mean().round(1))
yr=np.array([p.year for p in iw])[k:]
for lo,hi in [(1900,1962),(1963,2026)]:
    s=(yr>=lo)&(yr<hi); print(f' {lo}-{hi-1}: |res| quake vs none',np.abs(uu[s][raw[s]>0]).mean().round(1),np.abs(uu[s][raw[s]==0]).mean().round(1),' quake months',int((raw[s]>0).sum()))
B=int(max(3,round(m**(1/3))))
for lo,hi in [(1900,1962),(1963,2026)]:
    s=np.array([lo<=p.year<hi for p in iw]); a,b=u[s],v[s]; n=len(a)
    obs=scan.lagmi(scan.qbins(a,B),scan.qbins(b,B),B,24)[0]
    U=np.array([np.roll(a,j) for j in range(60,n-60)]); nul=scan.lagmi(scan.qbins(U,B),scan.qbins(b,B),B,24)
    print(f' {lo}-{hi-1} MI max over lags: obs {obs.max():.4f} at lag {np.argmax(obs)-24}; shift-null p={(1+(nul.max(1)>=obs.max()).sum())/(len(U)+1):.3f}; lag23 pointwise p={(1+(nul[:,47]>=obs[47]).sum())/(len(U)+1):.3f}')
# Check for the binning artifact: quake residual = count - smooth trend - month mean, so among zero-count months the rank
# (hence the MI bin) is set by time position. Re-bin the quake side on raw counts with random tie-breaking.
yr_counts=y[-m:].astype(float)
for name,yy in [('residual-binned (as in scan)',v),('raw-count-binned, random ties',yr_counts)]:
    by=scan.qbins(yy,B); obs=scan.lagmi(scan.qbins(u,B),by,B,24)[0]
    Z=scan.phase_surr(u,2000,rng); nul=scan.lagmi(scan.qbins(Z,B),by,B,24); ex=obs-nul.mean(0); exs=nul-nul.mean(0); kk=np.argmax(ex)
    print(f'{name}: best lag {kk-24}, excess MI {ex[kk]:.4f}, phase-surrogate p(max over lags)={(1+(exs.max(1)>=ex[kk]).sum())/2001:.4f}')
