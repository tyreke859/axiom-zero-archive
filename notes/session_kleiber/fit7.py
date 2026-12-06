# Genuine out-of-sample check: the 32 AnimalTraits mammal BMR species NOT in BAS.
# Predict their slope from BAS models (fit on BAS only) with and without order intercepts.
import numpy as np, pandas as pd, statsmodels.formula.api as smf
m=pd.read_csv('bas_mammals_used.csv'); m['species']=m.species.str.strip()
o=pd.read_csv('gbif_orders.csv'); m=m.merge(o[['Species','order']],left_on='species',right_on='Species')
m['x']=np.log10(m.M); m['y']=np.log10(m.W)
d=pd.read_csv('observations.csv'); d=d[(d['class']=='Mammalia')&(d['metabolic rate - method']=='basal metabolic rate')].copy()
print('AnimalTraits order col present:', 'order' in d.columns)
d['x']=np.log10(d['body mass']*1000)   # kg -> g (column doc: body mass in kg)
d['y']=np.log10(d['metabolic rate'])     # W
g=d.groupby('species').agg(x=('x','mean'),y=('y','mean'),order=('order','first')).reset_index()
new=g[~g.species.isin(set(m.species))].copy()
print('n new species',len(new)); print('orders:',new.order.value_counts().to_dict())
r=smf.ols('y~x',new).fit(); print(f'observed slope (new) {r.params.x:.3f} ± {r.bse.x:.3f}')
q0=smf.ols('y~x+I(x**2)',m).fit()
new['p0']=q0.predict(new); print(f'pred, BAS quadratic only: {smf.ols("p0~x",new).fit().params.x:.3f}')
q=smf.ols('y~x+C(order)+I(x**2)',m).fit()
known=new[new.order.isin(set(m.order))].copy()
print('new species whose order is in BAS:',len(known))
known['p']=q.predict(known); known['p0']=q0.predict(known)
print(f'  observed slope on these {smf.ols("y~x",known).fit().params.x:.3f} ± {smf.ols("y~x",known).fit().bse.x:.3f}')
print(f'  pred quadratic only {smf.ols("p0~x",known).fit().params.x:.3f}; pred order intercepts+quadratic {smf.ols("p~x",known).fit().params.x:.3f}')
print(f'  RMSE residual (obs-pred) quad-only {np.sqrt(((known.y-known.p0)**2).mean()):.3f}, with orders {np.sqrt(((known.y-known.p)**2).mean()):.3f}')
