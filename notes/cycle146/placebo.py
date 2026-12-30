import pandas as pd, numpy as np
from scipy import stats
exec(open('red_logit.py').read().split('base=n[')[0])
n=pd.read_csv('night_reports.csv',low_memory=False)
c=pd.read_csv('aurora_cleaned.csv',low_memory=False)[['obs_id','mlt']].drop_duplicates('obs_id')
n=n.merge(c,on='obs_id',how='left')
n['mlu']=n.mlat_y.fillna(n.st_y).abs()
n['tt']=pd.to_datetime(n.t,utc=True); n['year']=n.tt.dt.year
n=n[n.year>=2014]
base=n[n.pos & n.colors.notna() & ~n.storm].copy()
base['red']=base.colors.str.contains('red')
base['ml']=np.where(base.moon_alt>0, base.moon_illum/100*np.sin(np.radians(base.moon_alt.clip(lower=0))),0)
base['ill']=base.moon_illum/100
base['pb']=pd.cut(base.lphase,[0,.125,.25,.375,.5,.625,.75,.875,1.001],include_lowest=True)
print(base.assign(mup=base.moon_alt>0).groupby(['mup','pb'],observed=True).agg(red=('red','mean'),N=('red','size'),ill=('ill','mean')).round(3).unstack(0))
down=base[base.moon_alt<=0].reset_index(drop=True)
print('moon down: alt describe', down.moon_alt.describe().round(1).to_dict())
def fit(p, cols):
    p=p.reset_index(drop=True)
    X=build(p,cols(p))
    b,se=logit(X.values,p.red.astype(float).values,cluster=p.night.values)
    for k in cols(p):
        i=list(X.columns).index(k); print(f'    {k}: beta {b[i]:+.3f} se {se[i]:.3f} z {b[i]/se[i]:+.2f}')
print('moon DOWN, red ~ illumination + controls'); fit(down, lambda p:{'illum':p.ill.values})
print('moon DOWN & alt< -10, red ~ illumination'); dd=down[down.moon_alt<-10]; print('   n',len(dd)); fit(dd, lambda p:{'illum':p.ill.values})
print('moon DOWN, red ~ illumination + phase sin/cos'); fit(down, lambda p:{'illum':p.ill.values,'sinph':np.sin(2*np.pi*p.lphase.values),'cosph':np.cos(2*np.pi*p.lphase.values)})
print('ALL, red ~ moonlight + illumination'); fit(base, lambda p:{'moonlight':p.ml.values,'illum':p.ill.values})
print('moon UP, red ~ moonlight + illumination'); fit(base[base.moon_alt>0], lambda p:{'moonlight':p.ml.values,'illum':p.ill.values})
# sky-brightness hypothesis: moonlight proxy should beat illumination; tidal/phase hypothesis: illumination (phase) matters regardless of altitude
