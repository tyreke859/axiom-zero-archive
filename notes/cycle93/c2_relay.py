import numpy as np, pandas as pd
exec(open('c_relay.py').read().split('rng=np.random')[0])
def cnt2(A,B,years,mp,lonmin=None):
    a0=A if lonmin is None else A[A.lon>=lonmin]
    return cnt(a0,B,years,mp)
rng=np.random.default_rng(9305)
Y=np.arange(1988,2026)
obs=cnt2(na,ep,Y,{y:y for y in Y},-60); sims=np.array([cnt2(na,ep,Y,{y:rng.choice(Y[Y!=y]) for y in Y},-60) for _ in range(2000)]); m=sims.mean(0)
print('C2 NA east of 60W n=',len(na[(na.lon>=-60)&na.yr.between(1988,2025)]))
for i,o in enumerate(['EP after','EP before']):
    print(' ',o,'  '.join(f'{lo}-{hi}d {obs[i,k]:.0f}/{m[i,k]:.1f}={obs[i,k]/m[i,k]:.2f} P<={np.mean(sims[:,i,k]<=obs[i,k]):.3f}' for k,(lo,hi) in enumerate(cells)))
for y0,y1 in [(1988,2006),(2007,2025)]:
    Y=np.arange(y0,y1+1); obs=cnt(na,ep,Y,{y:y for y in Y}); sims=np.array([cnt(na,ep,Y,{y:rng.choice(Y[Y!=y]) for y in Y}) for _ in range(2000)]); m=sims.mean(0)
    o=obs[0,1]+obs[0,2]; s=sims[:,0,1]+sims[:,0,2]
    print('C3',y0,y1,'EP after 1-7d',int(o),'/',round(s.mean(),1),'=',round(o/s.mean(),2),'P<=',round(np.mean(s<=o),3),'| before 1-7d', round((obs[1,1]+obs[1,2])/(m[1,1]+m[1,2]),2))
# descriptive (post hoc): NA genesis longitude bands, EP-after 1-14d ratio
Y=np.arange(1988,2026)
for lo_,hi_ in [(-120,-85),(-85,-75),(-75,-60),(-60,0)]:
    A=na[(na.lon>=lo_)&(na.lon<hi_)]
    obs=cnt(A,ep,Y,{y:y for y in Y}); sims=np.array([cnt(A,ep,Y,{y:rng.choice(Y[Y!=y]) for y in Y}) for _ in range(1000)]); m=sims.mean(0)
    print('band',lo_,hi_,'nNA',len(A[A.yr.between(1988,2025)]),'after 1-3/3-7/7-14:',' '.join(f'{obs[0,k]/m[0,k]:.2f}' for k in (1,2,3)),'before:',' '.join(f'{obs[1,k]/m[1,k]:.2f}' for k in (1,2,3)))
