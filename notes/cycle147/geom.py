
import pandas as pd, numpy as np, ephem, math
from scipy import stats
import os
os.chdir('/workspace/axiom-zero/notes/cycle146')
exec(open('red_logit.py').read().split('base=n[')[0])
n=pd.read_csv('night_reports.csv',low_memory=False)
n['tt']=pd.to_datetime(n.t,utc=True); n['year']=n.tt.dt.year; n['month']=n.tt.dt.month
n=n[n.year>=2014]
c=pd.read_csv('aurora_cleaned.csv',low_memory=False)[['obs_id','mlt']].drop_duplicates('obs_id')
n=n.merge(c,on='obs_id',how='left')
n['mlu']=n.mlat_y.fillna(n.st_y).abs()
base=n[n.pos & n.colors.notna() & ~n.storm].copy().reset_index(drop=True)
base['red']=base.colors.str.contains('red')
base['green']=base.colors.str.contains('gree')
base['ml']=np.where(base.moon_alt>0, base.moon_illum/100*np.sin(np.radians(base.moon_alt.clip(lower=0))),0)
# moon azimuth
obs=ephem.Observer(); obs.pressure=0
az=[];alt=[]
for lat,lon,t in zip(base.st_y,base.st_x,base.tt):
    obs.lat=str(lat); obs.lon=str(lon); obs.date=t.strftime('%Y/%m/%d %H:%M:%S')
    m=ephem.Moon(obs); az.append(math.degrees(m.az)); alt.append(math.degrees(m.alt))
base['maz']=az; base['malt2']=alt
print('alt check corr', np.corrcoef(base.malt2,base.moon_alt)[0,1])
pole_az=np.where(base.st_y>=0,0.0,180.0)
def sep(alt1,az1,alt2,az2):
    a1,a2=np.radians(alt1),np.radians(alt2); d=np.radians(az1-az2)
    return np.degrees(np.arccos(np.clip(np.sin(a1)*np.sin(a2)+np.cos(a1)*np.cos(a2)*np.cos(d),-1,1)))
k=0.2
alpha=np.degrees(np.arccos(np.clip(2*base.moon_illum/100-1,-1,1)))
Istar=10**(-0.4*(3.84+0.026*alpha+4e-9*alpha**4))
Zm=90-base.malt2
X=lambda Z:(1-0.96*np.sin(np.radians(Z))**2)**-0.5
def KS(talt,taz):
    rho=np.maximum(sep(base.malt2,base.maz,talt,taz),1.0)
    f=10**5.36*(1.06+np.cos(np.radians(rho))**2)+10**(6.15-rho/40)
    Z=90-talt
    B=f*Istar*10**(-0.4*k*X(np.minimum(Zm,89.9)))*(1-10**(-0.4*k*X(Z)))
    B=np.where(base.malt2>0,B,0.0)
    return np.log10(1+B/79.0)
base['S_pole']=KS(15,pole_az); base['S_eq']=KS(15,(pole_az+180)%360); base['S_zen']=KS(89.9,0*pole_az)
base['moon_pole_side']=np.cos(np.radians(base.maz-pole_az))>0
base['D']=base.S_pole-base.S_eq
print(base[['ml','S_pole','S_eq','S_zen','D']].corr().round(3))
def fit(p,vars_,out='red',month=True):
    p=p.reset_index(drop=True)
    Xd=build(p,{v:p[v].values.astype(float) for v in vars_})
    if month:
        for m in range(2,13): Xd[f'm{m}']=(p.month.values==m).astype(float)
    b,se=logit(Xd.values,p[out].astype(float).values,cluster=p.night.values)
    # loglik
    xb=Xd.values@b; ll=np.sum(p[out].astype(float).values*xb-np.log1p(np.exp(xb)))
    res={v:(b[list(Xd.columns).index(v)],b[list(Xd.columns).index(v)]/se[list(Xd.columns).index(v)]) for v in vars_}
    return res,ll,len(p)
for vs in [['ml'],['S_pole'],['S_eq'],['S_zen'],['S_pole','S_eq'],['ml','S_pole'],['S_pole','S_zen'],['ml','D'],['S_zen','D']]:
    r,ll,N=fit(base,vs); print(vs,'n',N,'ll %.1f'%ll,{k:('%+.3f'%v[0],'z%+.2f'%v[1]) for k,v in r.items()})
up=base[base.malt2>0]
for side in [True,False]:
    s=up[up.moon_pole_side==side]
    r,ll,N=fit(s,['ml']); print('moon up, pole side' if side else 'moon up, equator side','n',N,{k:('%+.3f'%v[0],'z%+.2f'%v[1]) for k,v in r.items()})
# interaction on full sample
base['ml_pole']=base.ml*base.moon_pole_side
r,ll,N=fit(base,['ml','ml_pole']); print('interaction',{k:('%+.3f'%v[0],'z%+.2f'%v[1]) for k,v in r.items()})
# green outcome with S_pole
r,ll,N=fit(base,['S_pole','S_eq'],out='green'); print('green',{k:('%+.3f'%v[0],'z%+.2f'%v[1]) for k,v in r.items()})
base.to_csv('/workspace/axiom-zero/notes/cycle147/base_az.csv',index=False)
