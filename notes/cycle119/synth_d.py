"""Finite-sample check (E156 adjustment): sampling distribution of d = within-genus - pooled slope
when the true within-genus slope equals the pooled slope, using the real BAS snake design (masses, genus labels),
and the real Dupoue adult design. Genus intercepts drawn iid (no systematic genus-mass relation) + residual noise
calibrated to the observed within-genus residual sd."""
import numpy as np
exec(open('outlier.py').read().split("sn=[s")[0])
import fu_dupoue as F, fu_dupoue2 as F2
rng=np.random.default_rng(11905)
def within_resid_sd(x,y,g):
    g=np.array(g); keep=np.zeros(len(x),bool)
    for u in set(g):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=0.3: keep|=k
    u,ii=np.unique(g[keep],return_inverse=True); n=np.bincount(ii)
    xc=x[keep]-np.bincount(ii,x[keep])[ii]/n[ii]; yc=y[keep]-np.bincount(ii,y[keep])[ii]/n[ii]
    b=(xc*yc).sum()/(xc*xc).sum(); r=yc-b*xc
    dof=keep.sum()-len(u)-1
    return np.sqrt((r*r).sum()/dof)
def sim(x,g,slope,sd,reps=5000,genus_sd=0.15):
    g=np.array(g); ug=sorted(set(g)); ds=[]; bws=[]
    for _ in range(reps):
        a={u:rng.normal(0,genus_sd) for u in ug}
        y=np.array([a[u] for u in g])+slope*x+rng.normal(0,sd,len(x))
        bw=F.within_multi(x,y,g)[0]; bp=F.ols_multi(x,y,None); ds.append(bw-bp); bws.append(bw)
    return np.array(ds),np.array(bws)
sn=[s for s in S if s[2]=='S']
x=np.array([s[3] for s in sn]); y=np.array([s[4] for s in sn]); g=[s[1] for s in sn]
sd=within_resid_sd(x,y,g); print('BAS snakes within-genus residual sd %.4f dex'%sd)
ds,bws=sim(x,g,0.7754,sd)
obs=0.2210
print(f"BAS design: simulated d mean {ds.mean():+.4f}, sd {ds.std():.4f}, 95% [{np.percentile(ds,2.5):+.4f},{np.percentile(ds,97.5):+.4f}]; P(d>=+0.221)={(ds>=obs).mean():.4f}; P(within>=0.996)={(bws>=0.9963).mean():.4f}")
for gsd in (0.05,0.30):
    ds2,_=sim(x,g,0.7754,sd,genus_sd=gsd); print(f"   genus_sd={gsd}: d sd {ds2.std():.4f}, P(d>=0.221)={(ds2>=obs).mean():.4f}")
A=F2.species_adult(F.D)
xa=np.array([s['lm'] for s in A]); ya=np.array([s['lv'] for s in A]); ga=[s['g'] for s in A]
sda=within_resid_sd(xa,ya,ga); print('Dupoue adult within-genus residual sd %.4f dex'%sda)
ds,bws=sim(xa,ga,0.7587,sda)
print(f"Dupoue design: simulated d mean {ds.mean():+.4f}, sd {ds.std():.4f}, 95% [{np.percentile(ds,2.5):+.4f},{np.percentile(ds,97.5):+.4f}]; P(d>=+0.221)={(ds>=0.221).mean():.4f}; observed d=+0.085, P(d>=0.085)={(ds>=0.085).mean():.4f}")
