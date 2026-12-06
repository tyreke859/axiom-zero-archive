# (A) Is the convex curvature a within-order property, or produced by mixing orders with different slopes?
# (B) Out-of-sample check of the moments formula: slope_OLS = b1 + b2*(2*mu + m3/s2).
import numpy as np, pandas as pd, statsmodels.formula.api as smf, statsmodels.api as sm
m=pd.read_csv('bas_mammals_used.csv'); m['species']=m.species.str.strip()
o=pd.read_csv('gbif_orders.csv'); m=m.merge(o[['Species','order','family']],left_on='species',right_on='Species')
m['x']=np.log10(m.M); m['y']=np.log10(m.W); m['x2']=m.x**2
def show(name,f,data=m,cov=None):
    r=smf.ols(f,data).fit() if cov is None else smf.ols(f,data).fit(cov_type='cluster',cov_kwds={'groups':data[cov]})
    print(f'{name}: x2 coef {r.params.x2:.4f} ± {r.bse.x2:.4f} (t {r.tvalues.x2:.2f}); n={int(r.nobs)}')
    return r
show('pooled quadratic','y~x+x2')
show('pooled quadratic, SE clustered by order','y~x+x2',cov='order')
show('order intercepts','y~x+x2+C(order)')
show('order intercepts+order slopes','y~x+x2+C(order)*x')
show('family intercepts','y~x+x2+C(family)')
big=m.groupby('order').filter(lambda g:len(g)>=20)
show('order intercepts+slopes, orders n>=20 only','y~x+x2+C(order)*x',data=big)
for od,g in m.groupby('order'):
    if len(g)>=20:
        r=smf.ols('y~x+x2',g).fit(); print(f'   within {od:14s} n={len(g):3d} range {g.x.max()-g.x.min():.2f} dec: x2 {r.params.x2:+.4f} ± {r.bse.x2:.4f}')
# (B) moments formula
q=smf.ols('y~x+x2',m).fit(); b1,b2=q.params.x,q.params.x2
def pred(x):
    mu=x.mean(); s2=x.var(); m3=((x-mu)**3).mean(); return b1+b2*(2*mu+m3/s2)
lin=smf.ols('y~x',m).fit().params.x
print(f'\n(B) in-sample: formula {pred(m.x.values):.4f} vs OLS {lin:.4f} (identity should hold exactly up to ddof)')
for lo,hi in [(0,3),(2,5.7),(3,5.7),(0,4)]:
    s=m[(m.x>=lo)&(m.x<=hi)]; print(f'  subrange 10^{lo}-10^{hi}: formula {pred(s.x.values):.3f} vs OLS {smf.ols("y~x",s).fit().params.x:.3f}')
d=pd.read_csv('observations.csv'); d=d[(d['class']=='Mammalia')&(d['metabolic rate - method']=='basal metabolic rate')&(d['metabolic rate']>0)&(d['body mass']>0)]
g=d.assign(x=np.log10(d['body mass']*1000),y=np.log10(d['metabolic rate'])).groupby('species')[['x','y']].mean()
for name,gg in [('AnimalTraits BMR all',g),('AnimalTraits BMR not in BAS',g.drop(index=[i for i in g.index if i in set(m.species)]))]:
    r=smf.ols('y~x',gg).fit(); print(f'  out-of-sample {name} (n={len(gg)}): predicted {pred(gg.x.values):.3f} vs observed {r.params.x:.3f} ± {r.bse.x:.3f}')
