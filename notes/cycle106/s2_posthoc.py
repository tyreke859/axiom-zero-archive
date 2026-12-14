import io,contextlib,numpy as np,math
with contextlib.redirect_stdout(io.StringIO()): exec(open('s1.py').read())
from scipy.stats import binomtest, fisher_exact
print('post hoc LS3b binomial P(>=10/13 PM | p=%.3f) = %.4f'%(pmf.mean(),binomtest(int(pmf[fl_].sum()),len(pmf[fl_]),pmf.mean(),alternative='greater').pvalue))
# LS5 azimuth-null with actual radiant elevations
elev=np.radians(np.array([max(f[4],0.5) for f in flag])); la_=np.radians(lat_)
sims=[]
for _ in range(500):
    az=rng.random(len(elev))*2*np.pi
    zz=np.cos(elev)*np.cos(az)*np.cos(la_)-np.sin(elev)*np.sin(la_)
    sims.append((zz[lat_>0]<0).mean()-(zz[lat_<0]<0).mean())
sims=np.array(sims); print('post hoc LS5 actual-elevation azimuth null: mean %.3f sd %.3f; obs %.3f; z %.2f'%(sims.mean(),sims.std(),obs,(obs-sims.mean())/sims.std()))
# northward/southward component: mean of local north component of motion by hemisphere
ns=[]
for f,la in zip(flag,la_):
    pass
# LS4 follow-ups: by era, by year block, overlap with altitude heaping
locrows=[r for r in rows if r['lat'] is not None]
yr=np.array([int(r['date'][:4]) for r in locrows])
for a,b in [(1988,2005),(2005,2012),(2012,2018),(2018,2027)]:
    for s_ in [False,True]:
        m=(yr>=a)&(yr<b)&(sp==s_)
        if m.sum(): print('LS4 %d-%d speed=%s n %d .0 share %.3f'%(a,b-1,s_,m.sum(),e0[m].mean()))
A=np.array([r['alt'] for r in locrows],object); ha=np.array([a is not None for a in A])
az0=np.array([(a.split('.')[-1]=='0') if a is not None else False for a in A])
m=(~sp)&ha
print('no-speed with alt: n %d; P(E.0 | alt x.0) %.3f (n %d) vs P(E.0 | alt not x.0) %.3f (n %d); Fisher P %.3f'%(m.sum(),e0[m&az0].mean(),(m&az0).sum(),e0[m&~az0].mean(),(m&~az0).sum(),fisher_exact([[e0[m&az0].sum(),(m&az0).sum()-e0[m&az0].sum()],[e0[m&~az0].sum(),(m&~az0).sum()-e0[m&~az0].sum()]])[1]))
m2=(~sp)&~ha; print('no-speed without alt: n %d E.0 share %.3f'%(m2.sum(),e0[m2].mean()))
# impact-e consistency: does integer radiated energy correspond to round impact energy?
Ev=np.array([float(r['energy']) for r in locrows])
print('E.0 events energy median %.1f vs others %.1f (no-speed)'%(np.median(Ev[e0&~sp]),np.median(Ev[~e0&~sp])))
print('E>=10 share among no-speed .0: %.3f, among no-speed not .0: %.3f'%((Ev[e0&~sp]>=10).mean(),(Ev[~e0&~sp]>=10).mean()))
# expected .0 if values rounded to 2 significant figures: E>=10 shows one decimal but... list some .0 examples
print('examples no-speed .0:',[r['energy'] for r in locrows if r['vel'] is None and r['energy'].endswith('.0')][:30])
