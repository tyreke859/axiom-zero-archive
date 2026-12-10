import numpy as np, pandas as pd, statsmodels.api as sm, sys
N='/workspace/axiom-zero/notes/'
o=pd.read_csv(N+'cycle95/omi.era5.1x.txt',sep=r'\s+',header=None,names=['y','m','d','pc1','pc2','ph','amp'])
o['date']=pd.to_datetime(dict(year=o.y,month=o.m,day=o.d))
o['dn']=(o.date-pd.Timestamp('1900-01-01')).dt.days
oct_=np.floor((np.arctan2(o.pc2,o.pc1)+np.pi)/(np.pi/4)).astype(int).clip(0,7)+1
o['st']=np.where(o.amp>=1,oct_,0)
na0=pd.read_csv(N+'cycle92/na_gen.csv'); ep0=pd.read_csv(N+'cycle92/ep_gen.csv'); ep0=ep0[ep0.lon>-140]
# d = days since 1900-01-01 ? check
for df in (na0,ep0): df['dn']=np.floor(df.d).astype(int)
chk=pd.to_datetime(ep0.t.iloc[0]); print('d check', ep0.dn.iloc[0], (chk-pd.Timestamp('1900-01-01')).days)
def design(days,extra=None):
    D=pd.DataFrame(index=days.index)
    for k in range(1,4):
        D[f'c{k}']=np.cos(2*np.pi*k*days.doy/365.25); D[f's{k}']=np.sin(2*np.pi*k*days.doy/365.25)
    D=D.join(pd.get_dummies(days.y,prefix='y',drop_first=True).astype(float))
    for col in (extra or []):
        third=np.where(days.m.between(5,7),'e',np.where(days.m.between(8,11),'l','o'))
        lab=pd.Series([f'{col}{h}{s}' for h,s in zip(third,days[col])],index=days.index)
        dm=pd.get_dummies(lab).astype(float)
        dm=dm.drop(columns=[c for c in dm if c.endswith('e0') or c.endswith('l0') or c.endswith('o0')])
        D=D.join(dm)
    return sm.add_constant(D)
def run(Y0,Y1,extra_cols=('st',),days_extra=None,label='',lags_after=range(1,8),seed=9501,trig_filter=None,nsim=4000,quiet=False):
    days=o[(o.y>=Y0)&(o.y<=Y1)].copy()
    if days_extra is not None: days=days.merge(days_extra,on='dn',how='inner')
    days['doy']=days.date.dt.dayofyear
    ep=ep0[(ep0.yr>=Y0)&(ep0.yr<=Y1)]; na=na0[(na0.yr>=Y0)&(na0.yr<=Y1)]
    cnt=ep.groupby('dn').size(); days['n']=days.dn.map(cnt).fillna(0).values
    res={}
    fits={}
    for nm,ex in (('noMJO',None),('MJO',list(extra_cols))):
        X=design(days,ex); f=sm.GLM(days.n.values,X.values,family=sm.families.Poisson()).fit(); fits[nm]=f.mu
    idx={d:i for i,d in enumerate(days.dn.values)}
    rng=np.random.default_rng(seed)
    out=[]
    trig=na[na.lon<=-75] if trig_filter is None else trig_filter(na,days)
    def wvec(lags):
        w=np.zeros(len(days))
        for D in trig.dn:
            for L in lags:
                i=idx.get(D+L)
                if i is not None: w[i]+=1
        return w
    wa=wvec(lags_after); wb=wvec(range(-7,0))
    n=days.n.values
    for nm,mu in fits.items():
        sims=rng.poisson(mu,(nsim,len(mu)))
        oa,ea=n@wa,mu@wa; ob,eb=n@wb,mu@wb
        sa=sims@wa; sb=sims@wb
        res[nm]=(oa,ea,ob,eb)
        out.append(f'{label} {Y0}-{Y1} trig n={len(trig)} EP n={int(n.sum())} {nm}: after {oa:.0f}/{ea:.1f}={oa/ea:.2f} P<= {np.mean(sa<=oa):.4f} | before {ob:.0f}/{eb:.1f}={ob/eb:.2f} P>= {np.mean(sb>=ob):.3f}')
    if not quiet: print('\n'.join(out),flush=True)
    return res,days,fits,trig
if __name__=='__main__':
    print('== index check 1991-2023 (OMI-ERA5)'); run(1991,2023,label='W75')
    print('== S1 held-out 1966-1987'); r,days,fits,trig=run(1966,1987,label='W75')
    run(1971,1987,label='W75 (satellite-era subset, not registered)')
    run(1966,1987,label='allNA',trig_filter=lambda na,d: na)
    run(1966,1987,label='E75',trig_filter=lambda na,d: na[na.lon>-75])
    print('== S2 weak vs active (1966-1987)')
    st=dict(zip(o.dn,o.amp))
    run(1966,1987,label='W75 weak',trig_filter=lambda na,d: na[(na.lon<=-75)&(na.dn.map(st)<1)])
    run(1966,1987,label='W75 active',trig_filter=lambda na,d: na[(na.lon<=-75)&(na.dn.map(st)>=1)])
    print('== S4 removal vs delay 1966-2023')
    for lab,lags in (('L1-7',range(1,8)),('L8-21',range(8,22)),('L22-35 (extra)',range(22,36))):
        res,_,_,_=run(1966,2023,label='W75 '+lab,lags_after=lags,nsim=1000)
