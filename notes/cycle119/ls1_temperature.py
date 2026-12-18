"""Cycle 119 LS-1: is the within-genus vs pooled slope gap driven by temperature heterogeneity?
(a) Dupoue 2017: all rows, species x temperature cells (log-mean of replicates), genus FE; covariates T, state.
(b) White 2006 reptiles (from f3_white).
(c) finite-sample synthetic check at real n: genera with random intercepts, true slope 0.8, temperature independent of mass."""
import numpy as np, collections
import fu_dupoue as F, fu_dupoue2 as F2
rng=np.random.default_rng(11903)

def cells(data):
    by=collections.defaultdict(list)
    for d in data: by[(d['sp'],d['T'])].append(d)
    out=[]
    for (sp,T),L in by.items():
        out.append(dict(sp=sp,g=sp.split()[0],lm=np.mean([np.log10(d['m']) for d in L]),lv=np.mean([np.log10(d['vo2']) for d in L]),
                        T=T,state=np.mean([d['state']=='RMR' for d in L])))
    return out

C=cells(F.D)
print('Dupoue species x temperature cells:',len(C))
F.report('LS1a Dupoue cells, no covariate',C)
F.report('LS1a Dupoue cells + T',C,['T'])
F.report('LS1a Dupoue cells + T + RMR share',C,['T','state'])
# within-species alternative grouping (species FE) on cells
for s in C: s['g_save']=s['g']
Cs=[dict(c,g=c['sp']) for c in C]
F.report('LS1a Dupoue cells, within-SPECIES (no cov)',Cs)
F.report('LS1a Dupoue cells, within-SPECIES + T',Cs,['T'])

# common temperature: Dupoue species values at exactly 30C where available (adult rule), SMR preferred
S30=[]
by=collections.defaultdict(list)
for d in F.D:
    if d['T']==30: by[d['sp']].append(d)
for sp,L in by.items():
    if any(d['state']=='SMR' for d in L): L=[d for d in L if d['state']=='SMR']
    mx=max(d['m'] for d in L); L2=[d for d in L if d['m']==mx]
    S30.append(dict(sp=sp,g=sp.split()[0],lm=np.log10(mx),lv=np.mean([np.log10(d['vo2']) for d in L2]),T=30,state=L2[0]['state']))
print('species with a 30C row:',len(S30))
F.report('LS1a Dupoue species at exactly 30C (adult, SMR pref)',S30)

# (c) synthetic finite-sample check at real sample size
def synth(S, slope=0.8, temp_sd=5.0, q10=2.5, reps=2000, n_groups_key='g'):
    x=np.array([s['lm'] for s in S]); g=np.array([s['g'] for s in S])
    ug=sorted(set(g)); gi={u:i for i,u in enumerate(ug)}
    ds_raw=[]; ds_adj=[]
    for _ in range(reps):
        a=rng.normal(0,0.15,len(ug))
        T=rng.normal(30,temp_sd,len(x))
        y=a[[gi[u] for u in g]]+slope*x+np.log10(q10)*(T-30)/10+rng.normal(0,0.1,len(x))
        bw=F.within_multi(x,y,g)[0]; bp=F.ols_multi(x,y,None)
        bwa=F.within_multi(x,y,g,T)[0]; bpa=F.ols_multi(x,y,T)
        ds_raw.append(bw-bp); ds_adj.append(bwa-bpa)
    ds_raw=np.array(ds_raw); ds_adj=np.array(ds_adj)
    return ds_raw, ds_adj
A=F2.species_adult(F.D)
dr,da=synth(A)
print(f"synthetic Dupoue adult species (n={len(A)}), T independent of mass: d raw mean {dr.mean():+.4f} sd {dr.std():.4f}; d after T-adjust mean {da.mean():+.4f} sd {da.std():.4f}")
# scenario where genus intercept correlates with genus mean mass (Simpson), temperature independent
def synth_simpson(S, slope=0.8, beta_between=0.3, reps=2000):
    x=np.array([s['lm'] for s in S]); g=np.array([s['g'] for s in S])
    ug=sorted(set(g)); gm={u:x[g==u].mean() for u in ug}
    ds=[]
    for _ in range(reps):
        a={u:beta_between*gm[u]+rng.normal(0,0.1) for u in ug}
        y=np.array([a[u] for u in g])+slope*x+rng.normal(0,0.1,len(x))
        ds.append(F.within_multi(x,y,g)[0]-F.ols_multi(x,y,None))
    return np.array(ds)
ds=synth_simpson(A)
print(f"synthetic Simpson (genus intercept rises with genus mean mass, beta 0.3): d mean {ds.mean():+.4f} sd {ds.std():.4f}")
