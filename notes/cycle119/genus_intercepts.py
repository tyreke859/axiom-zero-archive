"""Descriptive: genus intercepts (at within-genus slope) vs genus mean log mass, BAS snakes and Dupoue adults."""
import numpy as np
exec(open('outlier.py').read().split("sn=[s")[0])
import fu_dupoue as F, fu_dupoue2 as F2
def desc(name,x,y,g):
    g=np.array(g); bw=F.within_multi(x,y,g)[0]
    ug=sorted(set(g)); mx=np.array([x[g==u].mean() for u in ug]); a=np.array([y[g==u].mean()-bw*x[g==u].mean() for u in ug]); n=np.array([(g==u).sum() for u in ug])
    r=np.corrcoef(mx,a)[0,1]
    # weighted by n
    print(f"{name}: within slope {bw:.3f}; corr(genus intercept, genus mean logM) = {r:+.3f} over {len(ug)} genera; slope of intercept on mean logM = {np.polyfit(mx,a,1)[0]:+.3f}")
sn=[s for s in S if s[2]=='S']
desc('BAS snakes',np.array([s[3] for s in sn]),np.array([s[4] for s in sn]),[s[1] for s in sn])
lz=[s for s in S if s[2]=='L']
desc('BAS lizards',np.array([s[3] for s in lz]),np.array([s[4] for s in lz]),[s[1] for s in lz])
A=F2.species_adult(F.D)
desc('Dupoue adults',np.array([s['lm'] for s in A]),np.array([s['lv'] for s in A]),[s['g'] for s in A])
