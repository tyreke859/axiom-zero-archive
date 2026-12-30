import pandas as pd, numpy as np
from scipy import stats
exec(open('red_logit.py').read().split('base=n[')[0])
n=pd.read_csv('night_reports.csv',low_memory=False)
c=pd.read_csv('aurora_cleaned.csv',low_memory=False)[['obs_id','mlt']].drop_duplicates('obs_id')
n=n.merge(c,on='obs_id',how='left')
n['mlu']=n.mlat_y.fillna(n.st_y).abs()
n['tt']=pd.to_datetime(n.t,utc=True); n['year']=n.tt.dt.year; n['month']=n.tt.dt.month
n=n[n.year>=2014]
base=n[n.pos & n.colors.notna() & ~n.storm].copy()
base['red']=base.colors.str.contains('red'); base['ill']=base.moon_illum/100
base['ml']=np.where(base.moon_alt>0, base.moon_illum/100*np.sin(np.radians(base.moon_alt.clip(lower=0))),0)
def fit(p, cols, label, month=False):
    p=p.reset_index(drop=True); cv=cols(p)
    X=build(p,cv)
    if month:
        for m in range(2,13): X[f'm{m}']=(p.month.values==m).astype(float)
    b,se=logit(X.values,p.red.astype(float).values,cluster=p.night.values)
    s=[]
    for k in cv:
        i=list(X.columns).index(k); s.append(f'{k} {b[i]:+.3f}±{se[i]:.3f} z{b[i]/se[i]:+.2f}')
    print(f'{label:55s} n={len(p):5d} '+' | '.join(s))
I=lambda p:{'illum':p.ill.values}
M=lambda p:{'moonlight':p.ml.values}
B=lambda p:{'moonlight':p.ml.values,'illum':p.ill.values}
for lab,s in [('moon down',base[base.moon_alt<=0]),('moon down alt<-20',base[base.moon_alt<-20]),('moon up',base[base.moon_alt>0]),('all',base)]:
    fit(s,I,lab+' : illum')
    fit(s,I,lab+' : illum + month FE',month=True)
fit(base,B,'all: moonlight + illum')
fit(base,B,'all: moonlight + illum + month FE',month=True)
# horizon-split interaction: is illum slope same up vs down?
base['down']=(base.moon_alt<=0).astype(float)
fit(base, lambda p:{'illum':p.ill.values,'illum_x_down':p.ill.values*p.down.values,'down':p.down.values}, 'all: illum + illum*down + down')
# night-level aggregation to avoid report clustering: per night red fraction vs illum (weighted)
g=base.groupby('night').agg(red=('red','mean'),N=('red','size'),ill=('ill','mean'),up=('moon_alt',lambda x:(x>0).mean()),kp=('kpmax','mean')).reset_index()
print('nights',len(g))
for lab,s in [('night-level all',g),('night-level moon mostly down',g[g.up<0.5]),('night-level moon mostly up',g[g.up>=0.5])]:
    s=s[s.N>=3]
    r,pv=stats.spearmanr(s.ill,s.red)
    # weighted linear
    w=s.N.values; X=np.column_stack([np.ones(len(s)),s.ill.values,s.kp.values]); W=np.sqrt(w)
    beta=np.linalg.lstsq(X*W[:,None],s.red.values*W,rcond=None)[0]
    resid=s.red.values-X@beta; dof=len(s)-3; s2=(w*resid**2).sum()/dof/w.mean()
    cov=s2*np.linalg.inv((X*w[:,None]).T@X); 
    print(f'{lab}: nights={len(s)} spearman(illum, red frac)={r:+.3f} p={pv:.2g}; weighted slope illum {beta[1]:+.3f} se {np.sqrt(cov[1,1]):.3f}')
# top nights influence
top=base.night.value_counts().head(8)
print('top nights', top.to_dict())
