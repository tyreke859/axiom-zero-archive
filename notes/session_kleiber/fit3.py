# Independent compilation check: AnimalTraits (Herberstein et al. 2022) mammals & birds; BAS birds.
import numpy as np, pandas as pd, statsmodels.api as sm
d=pd.read_csv('observations.csv'); d=d[d['metabolic rate'].notna()&d['body mass'].notna()]
d=d[(d['metabolic rate']>0)&(d['body mass']>0)]
def rep(name,x,y):
    X=sm.add_constant(x); r=sm.OLS(y,X).fit(); rr=np.corrcoef(x,y)[0,1]
    q=sm.OLS(y,sm.add_constant(np.column_stack([x,x**2]))).fit()
    print(f'{name}: n={len(x)} range {x.min():.2f}-{x.max():.2f} log10 g | OLS {r.params[1]:.3f}±{r.bse[1]:.3f} RMA {r.params[1]/rr:.3f} | quad coef {q.params[2]:.4f}±{q.bse[2]:.4f}')
for cls in ['Mammalia','Aves']:
    for meth in [['basal metabolic rate'],None]:
        s=d[d['class']==cls]
        if meth: s=s[s['metabolic rate - method'].isin(meth)]
        # species means (geometric) to avoid pseudo-replication
        g=s.assign(lm=np.log10(s['body mass']*1000),lw=np.log10(s['metabolic rate'])).groupby('species')[['lm','lw']].mean()
        rep(f'AnimalTraits {cls} {"BMR only" if meth else "all methods"} (species means)',g.lm.values,g.lw.values)
b=pd.read_csv('bas_metabolic_rates.csv',comment='#',encoding='latin1'); b.columns=['ref','phylum','cls','species','M','Tb','MR','unit','use']
for c in ['M','MR']: b[c]=pd.to_numeric(b[c],errors='coerce')
a=b[(b.cls=='Aves')&(b.use==1)&(b.M>0)&(b.MR>0)]
rep('BAS Aves',np.log10(a.M.values),np.log10(a.MR.values))
# overlap of species between AnimalTraits mammals and BAS mammals; compare values for shared species
mm=pd.read_csv('bas_mammals_used.csv')
s=d[(d['class']=='Mammalia')&(d['metabolic rate - method']=='basal metabolic rate')]
g=s.assign(lm=np.log10(s['body mass']*1000),lw=np.log10(s['metabolic rate'])).groupby('species')[['lm','lw']].mean()
j=g.join(mm.set_index(mm.species.str.strip())[['M','W']],how='inner')
print('shared species',len(j),'of',len(g))
if len(j):
    print(' median |dlog10 M|',np.median(np.abs(j.lm-np.log10(j.M))).round(3),' median |dlog10 W|',np.median(np.abs(j.lw-np.log10(j.W))).round(3))
    nj=g.drop(j.index); rep(' AnimalTraits mammal BMR species NOT in BAS',nj.lm.values,nj.lw.values)
