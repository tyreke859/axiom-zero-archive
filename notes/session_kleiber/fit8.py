# H6.3: are within-order slopes explained by a common curved relation evaluated over each order's own mass sample?
# For each order (n>=10): observed OLS slope vs the slope a common quadratic would imply for that order's masses
# (= OLS slope of the common-model fitted values on x within the order). Common model = pooled quadratic, and
# alternatively order intercepts + common quadratic (curvature net of level differences).
import numpy as np, pandas as pd, statsmodels.formula.api as smf
m=pd.read_csv('bas_mammals_used.csv'); m['species']=m.species.str.strip()
o=pd.read_csv('gbif_orders.csv'); m=m.merge(o[['Species','order']],left_on='species',right_on='Species')
m['x']=np.log10(m.M); m['y']=np.log10(m.W)
models={'pooled quad':smf.ols('y~x+I(x**2)',m).fit(),'order-int quad':smf.ols('y~x+I(x**2)+C(order)',m).fit()}
for k,r in models.items(): m['p_'+k]=r.predict(m)
rows=[]
for g,d in m.groupby('order'):
    if len(d)<10: continue
    r=smf.ols('y~x',d).fit(); row=dict(order=g,n=len(d),meanx=d.x.mean(),sdx=d.x.std(),obs=r.params.x,se=r.bse.x)
    for k in models: row[k]=smf.ols(f'Q("p_{k}")~x',d).fit().params.x
    rows.append(row)
t=pd.DataFrame(rows).sort_values('obs'); print(t.round(3).to_string(index=False))
w=1/t.se**2
for k in models:
    res=t.obs-t[k]
    print(f'\n{k}: corr(obs,pred)={np.corrcoef(t.obs,t[k])[0,1]:.2f}; weighted var obs-around-mean {np.average((t.obs-np.average(t.obs,weights=w))**2,weights=w):.4f} vs residual {np.average(res**2,weights=w):.4f}')
    chi_obs=(((t.obs-np.average(t.obs,weights=w))/t.se)**2).sum(); chi_res=((res/t.se)**2).sum()
    print(f'   chi2 heterogeneity around common mean {chi_obs:.1f} (df {len(t)-1}) vs around model prediction {chi_res:.1f} (df {len(t)})')
print('\ncorr(meanx, obs) =',round(np.corrcoef(t.meanx,t.obs)[0,1],2))
