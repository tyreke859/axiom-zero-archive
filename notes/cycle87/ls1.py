import csv, numpy as np, collections
D='/workspace/axiom-zero/notes/cycle74/'
rng=np.random.default_rng(87)
cty2cbsa={}; msa={}; msaname={}
for r in csv.DictReader(open(D+'cbsa.csv',encoding='latin-1')):
    if r['LSAD']=='Metropolitan Statistical Area': msa[r['CBSA']]=int(r['ESTIMATESBASE2020']); msaname[r['CBSA']]=r['NAME']
    elif r['LSAD']=='County or equivalent': cty2cbsa[r['STCOU'].zfill(5)]=r['CBSA']
tot={}; name={}; parts=collections.defaultdict(lambda: collections.defaultdict(int))
for r in csv.DictReader(open(D+'sub-est2023.csv',encoding='latin-1')):
    k=r['STATE']+r['PLACE']
    if r['SUMLEV']=='162': tot[k]=int(r['ESTIMATESBASE2020']); name[k]=r['NAME']+', '+r['STNAME']
    elif r['SUMLEV']=='157': parts[k][r['STATE']+r['COUNTY']]+=int(r['ESTIMATESBASE2020'])
place2cbsa={}
for k in tot:
    if k in parts:
        c=max(parts[k].items(),key=lambda kv:kv[1])[0]; cb=cty2cbsa.get(c)
        if cb in msa: place2cbsa[k]=cb
bym=collections.defaultdict(list)
for k,cb in place2cbsa.items(): bym[cb].append(tot[k])
print('places', len(tot), 'in metro MSAs', len(place2cbsa), 'MSAs', len(msa), 'MSAs with >=1 place', len(bym))
cb=[c for c in msa if c in bym]
PM=np.array([msa[c] for c in cb],float); core=np.array([max(bym[c]) for c in cb],float); share=core/PM
n50=np.array([sum(1 for v in bym[c] if v>=50000) for c in cb])
def ols(x,y):
    X=np.vstack([np.ones_like(x),x]).T; b,res,*_=np.linalg.lstsq(X,y,rcond=None); e=y-X@b
    s2=e@e/(len(y)-2); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X))); return b,se
b,se=ols(np.log(PM),np.log(share)); beta=-b[1]
print(f'P1a log share vs log P_MSA (all {len(cb)} metros): slope {b[1]:.3f} +/- {se[1]:.3f} -> beta {beta:.3f} (95% {beta-1.96*se[1]:.3f}..{beta+1.96*se[1]:.3f})')
for lo in (2.5e5,1e6):
    m=PM>=lo; bb,ss=ols(np.log(PM[m]),np.log(share[m])); print(f'   MSAs >= {lo:.0e} (n {m.sum()}): slope {bb[1]:.3f} +/- {ss[1]:.3f}')
# bootstrap beta
bs=[]
for _ in range(2000):
    i=rng.integers(0,len(PM),len(PM)); bs.append(-ols(np.log(PM[i]),np.log(share[i]))[0][1])
print('   bootstrap beta 95%', np.percentile(bs,[2.5,97.5]).round(3))
def hill(x,xmin):
    x=np.asarray(x,float); x=x[x>=xmin]; n=len(x); z=(n-1)/np.sum(np.log(x/xmin)); return z, z/np.sqrt(n), n
def hillboot(x,xmin,B=2000):
    x=np.asarray(x,float); return np.array([hill(rng.choice(x,len(x)),xmin)[0] for _ in range(B)])
allp=np.array(list(tot.values()),float)
for xmin in (5e4,1e5,2e5):
    zc=hill(core,xmin); za=hill(allp,xmin)
    nmin=zc[2]; xm=np.sort(PM)[::-1][nmin-1]; zm=hill(PM,xm)
    zm_top=hill(PM,xmin)
    print(f'xmin {xmin:.0e}: cores zeta {zc[0]:.3f}+/-{zc[1]:.3f} (n {zc[2]}); all places {za[0]:.3f}+/-{za[1]:.3f} (n {za[2]}); MSA same-rank (top {nmin}, xmin {xm:.0f}) {zm[0]:.3f}+/-{zm[1]:.3f}; MSA xmin {xmin:.0e} {zm_top[0]:.3f} (n {zm_top[2]})')
    print(f'    predicted cores zeta_M/(1-beta) = {zm[0]/(1-beta):.3f};  all - cores = {za[0]-zc[0]:+.3f}')
    # bootstrap difference all vs cores
    d=hillboot(allp,xmin,1000)-hillboot(core,xmin,1000); print('    all-cores bootstrap 90%', np.percentile(d,[5,95]).round(3))
# non-core places >=1e5: how many, what share
noncore=[v for c in cb for v in sorted(bym[c])[:-1]]
print('places >=100k:', (allp>=1e5).sum(), 'cores >=100k:', (core>=1e5).sum(), 'non-core in metro >=100k:', sum(v>=1e5 for v in noncore))
o=np.argsort(-PM)[:12]
for i in o: print(f'   {msaname[cb[i]][:38]:38s} MSA {PM[i]/1e6:.2f}M core share {share[i]:.3f} n>=50k {n50[i]}')
b2,se2=ols(np.log(PM[n50>0]),np.log(n50[n50>0])); print(f'log n(>=50k places) vs log P_MSA (MSAs with >=1): slope {b2[1]:.3f}+/-{se2[1]:.3f}')
