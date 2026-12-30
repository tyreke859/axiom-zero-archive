import pandas as pd, numpy as np
from scipy import stats
exec(open('red_logit.py').read().split('base=n[')[0])
n=pd.read_csv('night_reports.csv',low_memory=False)
n['mlu']=n.mlat_y.fillna(n.st_y).abs(); n['mlt']=np.nan
n['tt']=pd.to_datetime(n.t,utc=True); n['year']=n.tt.dt.year; n['month']=n.tt.dt.month
n=n[n.year>=2014]
b=n[n.pos & n.colors.notna() & ~n.storm].copy()
for c in ['red','pink','whit','gree']:
    b[c]=b.colors.str.contains(c)
b['ncol']=b[['red','pink','whit','gree']].sum(axis=1)
b['ml']=np.where(b.moon_alt>0, b.moon_illum/100*np.sin(np.radians(b.moon_alt.clip(lower=0))),0)
b['mlb']=pd.cut(b.ml,[-0.01,0.001,0.1,0.3,1])
print(b.groupby('mlb',observed=True).agg(ncol=('ncol','mean'),red=('red','mean'),green=('gree','mean'),N=('red','size')).round(3))
# green-only share
b['greenonly']=b.colors.str.strip().eq('gree')
print('green-only share', b.groupby('mlb',observed=True).greenonly.mean().round(3).tolist())
# red conditional on image, and red among reports listing >=2 colors
# logistic red ~ moonlight controlling ncol
p=b.reset_index(drop=True)
X=build(p,{'moonlight':p.ml.values}); X['ncol']=p.ncol.values
for m in range(2,13): X[f'm{m}']=(p.month.values==m).astype(float)
bb,se=logit(X.values,p.red.astype(float).values,cluster=p.night.values); i=list(X.columns).index('moonlight')
print('red ~ moonlight + ncol: beta %+.3f se %.3f z %+.2f'%(bb[i],se[i],bb[i]/se[i]))
# ncol ~ moonlight (OLS not needed) 
# comments
cm=n[n.comment.fillna('').str.lower().str.contains('moon')][['see_aurora','moon_alt','moon_illum','colors','comment']]
print(cm.sample(min(12,len(cm)),random_state=3).to_string(max_colwidth=160))
