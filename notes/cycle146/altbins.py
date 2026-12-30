import pandas as pd, numpy as np
from scipy import stats
exec(open('red_logit.py').read().split('base=n[')[0])
n=pd.read_csv('night_reports.csv',low_memory=False)
n['mlu']=n.mlat_y.fillna(n.st_y).abs(); n['mlt']=np.nan
n['tt']=pd.to_datetime(n.t,utc=True); n['year']=n.tt.dt.year; n['month']=n.tt.dt.month
n=n[n.year>=2014]
base=n[n.pos & n.colors.notna() & ~n.storm].copy()
base['red']=base.colors.str.contains('red'); base['ill']=base.moon_illum/100
base['ab']=pd.cut(base.moon_alt,[-90,-30,-20,-10,-5,0,5,10,20,40,90])
print(base.groupby('ab',observed=True).agg(red=('red','mean'),N=('red','size'),ill=('ill','mean')).round(3))
for lo,hi in [(-90,-30),(-30,-20),(-20,-10),(-10,0),(0,10),(10,30),(30,90)]:
    p=base[(base.moon_alt>lo)&(base.moon_alt<=hi)].reset_index(drop=True)
    X=build(p,{'illum':p.ill.values})
    for m in range(2,13): X[f'm{m}']=(p.month.values==m).astype(float)
    b,se=logit(X.values,p.red.astype(float).values,cluster=p.night.values); i=list(X.columns).index('illum')
    print(f'moon alt ({lo},{hi}] n={len(p)} illum beta {b[i]:+.3f} se {se[i]:.3f} z {b[i]/se[i]:+.2f}')
# sky condition 'bright' label vs moon
print(pd.crosstab(base.sky_id.fillna('none'), base.moon_alt>0, normalize='columns').round(3))
