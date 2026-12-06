# Why does the AnimalTraits BMR subset give 0.64 when the moments formula predicts 0.70? Composition check using BAS values.
import numpy as np, pandas as pd, statsmodels.formula.api as smf
m=pd.read_csv('bas_mammals_used.csv'); m['species']=m.species.str.strip()
o=pd.read_csv('gbif_orders.csv'); m=m.merge(o[['Species','order']],left_on='species',right_on='Species')
m['x']=np.log10(m.M); m['y']=np.log10(m.W)
d=pd.read_csv('observations.csv'); d=d[(d['class']=='Mammalia')&(d['metabolic rate - method']=='basal metabolic rate')]
sh=m[m.species.isin(set(d.species))]
r=smf.ols('y~x',sh).fit(); print(f'BAS values for the {len(sh)} shared species: slope {r.params.x:.3f} ± {r.bse.x:.3f}')
print('order composition shared:',sh.order.value_counts().to_dict())
print('order composition BAS all (top):',m.order.value_counts().head(8).to_dict())
rf=smf.ols('y~x+C(order)',sh).fit(); print(f' shared species with order intercepts: slope {rf.params.x:.3f} ± {rf.bse.x:.3f}')
q=smf.ols('y~x+C(order)+I(x**2)',m).fit()
# prediction including order intercepts (BAS fit), evaluated on shared set via OLS on predicted values
sh=sh.assign(yhat=q.predict(sh)); print(f' slope of BAS-model predictions (order intercepts + quadratic) on shared set: {smf.ols("yhat~x",sh).fit().params.x:.3f}')
# random subsamples of BAS with same mass distribution? quick: 2000 random subsets of size 73 -> slope spread
rng=np.random.default_rng(5); s=[]
for i in range(2000):
    k=rng.choice(len(m),73,replace=False); s.append(smf.ols('y~x',m.iloc[k]).fit().params.x)
print(' random 73-species subsets of BAS: slope 2.5/50/97.5 pct',np.percentile(s,[2.5,50,97.5]).round(3))
