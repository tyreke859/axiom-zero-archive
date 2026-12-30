import pandas as pd, numpy as np
from scipy import stats
exec(open('red_logit.py').read().split('base=n[')[0])  # reuse logit/build
n=pd.read_csv('night_reports.csv',low_memory=False)
c=pd.read_csv('aurora_cleaned.csv',low_memory=False)[['obs_id','mlt']].drop_duplicates('obs_id')
n=n.merge(c,on='obs_id',how='left')
n['mlu']=n.mlat_y.fillna(n.st_y).abs()
n['tt']=pd.to_datetime(n.t,utc=True); n['year']=n.tt.dt.year; n['month']=n.tt.dt.month
n=n[n.year>=2014]
base=n[n.pos & n.colors.notna() & ~n.storm].copy()
base['red']=base.colors.str.contains('red'); base['pink']=base.colors.str.contains('pink'); base['green']=base.colors.str.contains('gree'); base['white']=base.colors.str.contains('whit')
base['ncol']=base.colors.str.count(',')+1
base['redonly']=base.colors.str.strip().eq('red')
base['ml']=np.where(base.moon_alt>0, base.moon_illum/100*np.sin(np.radians(base.moon_alt.clip(lower=0))),0)
def fit(p, out, extra=None, month=False, mlt=True):
    p=p.reset_index(drop=True)
    mv={'moonlight':p.ml.values}
    if extra: mv.update(extra(p))
    X=build(p,mv)
    if not mlt: X=X.drop(columns=[c for c in ['mlt_sin','mlt_cos'] if c in X])
    if month:
        for m in range(2,13):
            X[f'm{m}']=(p.month.values==m).astype(float)
    b,se=logit(X.values,p[out].astype(float).values,cluster=p.night.values)
    i=list(X.columns).index('moonlight'); z=b[i]/se[i]
    return b[i],se[i],z,len(p)
def show(lab,res):
    b,se,z,N=res; print(f'{lab:60s} n={N:6d} beta={b:+.3f} se={se:.3f} z={z:+.2f} p={2*stats.norm.sf(abs(z)):.2g}')
print('== splits, outcome red, excl superstorm nights, controls kp, mlat, mlat2, image, sunalt, year FE, mlt (where available)')
show('all', fit(base,'red',mlt=False))
show('all + month FE', fit(base,'red',mlt=False,month=True))
show('with mlt', fit(base[base.mlt.notna()],'red'))
show('with mlt + month FE', fit(base[base.mlt.notna()],'red',month=True))
show('image=True (photo attached)', fit(base[base.image==True],'red',mlt=False))
show('image=False', fit(base[base.image==False],'red',mlt=False))
show('2014-2020', fit(base[base.year<=2020],'red',mlt=False))
show('2021-2023', fit(base[(base.year>=2021)&(base.year<=2023)],'red',mlt=False))
show('2024-2025', fit(base[base.year>=2024],'red',mlt=False))
show('|mlat|<55', fit(base[base.mlu<55],'red',mlt=False))
show('|mlat|>=55', fit(base[base.mlu>=55],'red',mlt=False))
show('northern hemisphere', fit(base[base.st_y>0],'red',mlt=False))
show('southern hemisphere', fit(base[base.st_y<0],'red',mlt=False))
show('sun_alt < -18 (astronomical dark)', fit(base[base.sun_alt<-18],'red',mlt=False))
show('kpmax<=4', fit(base[base.kpmax<=4],'red',mlt=False))
show('kpmax>4', fit(base[base.kpmax>4],'red',mlt=False))
show('sky not cloudy (exclude sky_id=clou)', fit(base[base.sky_id!='clou'],'red',mlt=False))
for o in ['pink','green','white','redonly']:
    show('outcome '+o, fit(base,o,mlt=False))
# moon below horizon: illumination placebo? compare moon-down reports by illumination (should be null if effect is sky brightness)
down=base[base.moon_alt<=0].copy()
def illum_only(p): return {'illum':p.moon_illum.values/100}
X=build(down.reset_index(drop=True),{'illum':down.moon_illum.values/100})
b,se=logit(X.values,down.red.astype(float).values,cluster=down.night.values); i=list(X.columns).index('illum')
print(f'PLACEBO moon below horizon: red ~ illumination  n={len(down)} beta={b[i]:+.3f} z={b[i]/se[i]:+.2f}')
up=base[base.moon_alt>0]
print('raw red share by moonlight proxy bins:')
base['mlb']=pd.cut(base.ml,[-0.01,0.001,0.05,0.15,0.3,0.5,1])
print(base.groupby('mlb',observed=True).agg(red=('red','mean'),pink=('pink','mean'),green=('green','mean'),white=('white','mean'),N=('red','size'),img=('image','mean')).round(3))
