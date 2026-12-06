# Within-order slopes, order fixed effects, mixed model; does pooling across orders inflate the exponent?
import numpy as np, pandas as pd, statsmodels.api as sm, statsmodels.formula.api as smf
m=pd.read_csv('bas_mammals_used.csv'); m['species']=m.species.str.strip()
o=pd.read_csv('gbif_orders.csv')
m=m.merge(o[['Species','order','family','matchType']],left_on='species',right_on='Species',how='left')
print('order matched',m.order.notna().sum(),'of',len(m),'; matchType counts',m.matchType.value_counts().to_dict())
m=m[m.order.notna()].copy(); m['x']=np.log10(m.M); m['y']=np.log10(m.W)
pooled=smf.ols('y~x',m).fit(); print(f'pooled (matched rows) slope {pooled.params.x:.4f}±{pooled.bse.x:.4f}')
fe=smf.ols('y~x+C(order)',m).fit(); print(f'order fixed effects (common slope) {fe.params.x:.4f}±{fe.bse.x:.4f}')
fef=smf.ols('y~x+C(family)',m).fit(); print(f'family fixed effects (common slope) {fef.params.x:.4f}±{fef.bse.x:.4f}  n families {m.family.nunique()}')
mx=smf.mixedlm('y~x',m,groups=m['order'],re_formula='~x').fit()
print(f'mixed model (random intercept+slope by order): fixed slope {mx.params.x:.4f}±{mx.bse.x:.4f}; slope SD across orders {np.sqrt(mx.cov_re.loc["x","x"]):.3f}')
rows=[]
for od,g in m.groupby('order'):
    if len(g)>=10:
        r=smf.ols('y~x',g).fit(); rows.append((od,len(g),g.x.min(),g.x.max(),r.params.x,r.bse.x,g.x.mean()))
t=pd.DataFrame(rows,columns=['order','n','lo','hi','slope','se','meanx']).sort_values('meanx'); print(t.round(3).to_string(index=False))
print('unweighted mean within-order slope',t.slope.mean().round(3),'; inverse-variance weighted',np.average(t.slope,weights=1/t.se**2).round(3))
print('corr(order mean log mass, order slope)',np.corrcoef(t.meanx,t.slope)[0,1].round(3), 'n orders',len(t))
# between-order slope on order means
gm=m.groupby('order')[['x','y']].mean(); cnt=m.groupby('order').size(); gm=gm[cnt>=3]
r=sm.OLS(gm.y,sm.add_constant(gm.x)).fit(); print(f'between-order slope (order means, n>=3, {len(gm)} orders) {r.params.x:.3f}±{r.bse.x:.3f}')
