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
noncoremax=np.array([sorted(bym[c])[-2] if len(bym[c])>1 else np.nan for c in cb],float)
for lo in (1e6,5e5,2.5e5):
    m=(PM>=lo)&np.isfinite(noncoremax)
    b,se=ols(np.log(PM[m]),np.log(noncoremax[m]))
    bc,sec=ols(np.log(PM[m]),np.log(core[m]))
    print(f'MSAs >= {lo:.0e} (n {m.sum()}): largest non-core vs MSA slope {b[1]:.3f} +/- {se[1]:.3f} (95% {b[1]-1.96*se[1]:.2f}..{b[1]+1.96*se[1]:.2f}); core slope {bc[1]:.3f} +/- {sec[1]:.3f}')
m=(PM>=1e6)
o=np.argsort(-PM[m])[:10]
print('top MSAs largest non-core (k):', [(msaname[np.array(cb)[m][i]][:12], int(noncoremax[m][i]/1e3)) for i in o])
print('ratio largest non-core / core, median by MSA size class:')
for lo,hi in ((2.5e5,1e6),(1e6,3e6),(3e6,3e7)):
    mm=(PM>=lo)&(PM<hi)&np.isfinite(noncoremax); print(f'  {lo:.0e}-{hi:.0e} n {mm.sum()} median ratio {np.median(noncoremax[mm]/core[mm]):.3f} median noncore {np.median(noncoremax[mm])/1e3:.0f}k')
