"""Species-level bootstrap CI for the within-genus slope itself (BAS snakes; Dupoue adults), complementing genus-cluster bootstrap of d."""
import numpy as np
exec(open('outlier.py').read().split("sn=[s")[0])
import fu_dupoue as F, fu_dupoue2 as F2
rng=np.random.default_rng(11906)
def boot(x,y,g,B=4000):
    n=len(x); out=[]
    for _ in range(B):
        i=rng.integers(0,n,n)
        lab=np.array(g)[i]
        # relabel duplicates? resampling rows keeps genus labels; fine
        bw=F.within_multi(x[i],y[i],lab)[0]
        if not np.isnan(bw): out.append(bw)
    return np.percentile(out,[2.5,97.5]), len(out)
sn=[s for s in S if s[2]=='S']
x=np.array([s[3] for s in sn]); y=np.array([s[4] for s in sn]); g=[s[1] for s in sn]
print('BAS snakes within-genus slope %.4f, row-bootstrap 95%% CI %s'% (F.within_multi(x,y,g)[0], np.round(boot(x,y,g)[0],4)))
A=F2.species_adult(F.D)
xa=np.array([s['lm'] for s in A]); ya=np.array([s['lv'] for s in A]); ga=[s['g'] for s in A]
print('Dupoue adults within-genus slope %.4f, row-bootstrap 95%% CI %s'% (F.within_multi(xa,ya,ga)[0], np.round(boot(xa,ya,ga)[0],4)))
