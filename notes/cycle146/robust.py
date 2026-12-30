import pandas as pd, numpy as np
from scipy import stats
exec(open('red_logit.py').read().split('base=n[')[0])
n=pd.read_csv('night_reports.csv',low_memory=False)
n['mlu']=n.mlat_y.fillna(n.st_y).abs(); n['mlt']=np.nan
n['tt']=pd.to_datetime(n.t,utc=True); n['year']=n.tt.dt.year; n['month']=n.tt.dt.month
n=n[n.year>=2014]
print('observer_id coverage', n.observer_id.notna().mean().round(3), 'unique observers', n.observer_id.nunique())
def mlprox(p): return np.where(p.moon_alt.values>0, p.moon_illum.values/100*np.sin(np.radians(np.clip(p.moon_alt.values,0,None))),0)
def fit(p,out,label,cluster='night',month=True):
    p=p.reset_index(drop=True)
    X=build(p,{'moonlight':mlprox(p)})
    if month:
        for m in range(2,13): X[f'm{m}']=(p.month.values==m).astype(float)
    cl=p.night.values if cluster=='night' else p[cluster].fillna(pd.Series(['anon'+str(i) for i in range(len(p))])).astype(str).values
    b,se=logit(X.values,p[out].astype(float).values,cluster=cl); i=list(X.columns).index('moonlight')
    print(f'{label:62s} n={len(p):5d} moonlight beta {b[i]:+.3f} se {se[i]:.3f} z {b[i]/se[i]:+.2f} p {2*stats.norm.sf(abs(b[i]/se[i])):.2g}')
base=n[n.pos & n.colors.notna()].copy()
for c in ['red','pink','gree','whit']:
    base[c if c!='gree' else 'green']=base.colors.str.contains(c)
base['deep_down']=base.moon_alt< -15
fit(base[~base.storm],'red','excl superstorms, cluster night')
fit(base[~base.storm],'red','excl superstorms, cluster observer','observer_id')
fit(base[base.storm],'red','superstorm nights only (May 10-12, Oct 10-11 2024)',month=False)
fit(base,'red','all nights incl superstorms')
# one report per observer per night
b2=base[~base.storm].copy()
b2['obs']=b2.observer_id.astype(object); b2.loc[b2.observer_id.isna(),'obs']=['anon%d'%i for i in range(int(b2.observer_id.isna().sum()))]
b3=b2.drop_duplicates(['obs','night'])
fit(b3,'red','one report per observer per night')
# deep moon down placebo: illumination among moon alt < -15
dd=base[~base.storm & base.deep_down].reset_index(drop=True)
X=build(dd,{'illum':dd.moon_illum.values/100})
for m in range(2,13): X[f'm{m}']=(dd.month.values==m).astype(float)
b,se=logit(X.values,dd.red.astype(float).values,cluster=dd.night.values); i=list(X.columns).index('illum')
print(f'PLACEBO moon alt < -15: red ~ lunar illumination  n={len(dd)} beta {b[i]:+.3f} se {se[i]:.3f} z {b[i]/se[i]:+.2f}')
# comments mentioning moon
cm=n.comment.fillna('').str.lower()
print('comments mentioning moon', cm.str.contains('moon').sum())
