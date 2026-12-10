import numpy as np, pandas as pd, statsmodels.api as sm, datetime as dt
N='/workspace/axiom-zero/notes/'
o=pd.read_csv(N+'cycle94/omi.1x.txt',sep=r'\s+',header=None,names=['y','m','d','pc1','pc2','amp'])
o['date']=pd.to_datetime(dict(year=o.y,month=o.m,day=o.d))
o['dn']=(o.date-pd.Timestamp('1900-01-01')).dt.days
oct_=np.floor((np.arctan2(o.pc2,o.pc1)+np.pi)/(np.pi/4)).astype(int).clip(0,7)+1
o['st']=np.where(o.amp>=1,oct_,0)
st=dict(zip(o.dn,o.st))
na=pd.read_csv(N+'cycle92/na_gen.csv'); ep=pd.read_csv(N+'cycle92/ep_gen.csv'); ep=ep[ep.lon>-140]
na['dn']=np.floor(na.d).astype(int); ep['dn']=np.floor(ep.d).astype(int)
Y0,Y1=1991,2025
na=na[(na.yr>=Y0)&(na.yr<=Y1)]; ep=ep[(ep.yr>=Y0)&(ep.yr<=Y1)]
days=o[(o.y>=Y0)&(o.y<=Y1)].copy()
days['doy']=days.date.dt.dayofyear
cnt=ep.groupby('dn').size(); days['n']=days.dn.map(cnt).fillna(0)
print('EP geneses',int(days.n.sum()),'of',len(ep),'NA',len(na))
def X(mjo):
    D=pd.DataFrame(index=days.index)
    for k in range(1,4):
        D[f'c{k}']=np.cos(2*np.pi*k*days.doy/365.25); D[f's{k}']=np.sin(2*np.pi*k*days.doy/365.25)
    D=D.join(pd.get_dummies(days.y,prefix='y',drop_first=True).astype(float))
    if mjo:
        half=np.where(days.m.between(5,7),'e',np.where(days.m.between(8,11),'l','o'))
        lab=pd.Series([f'{h}{s}' for h,s in zip(half,days.st)],index=days.index)
        dm=pd.get_dummies(lab).astype(float)
        for h in 'elo':
            if h+'0' in dm: dm=dm.drop(columns=h+'0')
        D=D.join(dm)
    return sm.add_constant(D)
fits={}
for mj in (False,True):
    f=sm.GLM(days.n.values,X(mj).values,family=sm.families.Poisson()).fit()
    fits[mj]=f; print('MJO' if mj else 'noMJO','deviance',round(f.deviance,1),'df',f.df_model)
lr=fits[False].deviance-fits[True].deviance; from scipy.stats import chi2
print('LR',round(lr,1),'df',fits[True].df_model-fits[False].df_model,'P',chi2.sf(lr,fits[True].df_model-fits[False].df_model))
# state multipliers in peak season (Aug-Nov) : mean fitted / mean noMJO fitted by state
days['lm']=fits[True].fittedvalues if hasattr(fits[True].fittedvalues,'values') else fits[True].mu
days['lm']=fits[True].mu; days['l0']=fits[False].mu
pk=days[days.m.between(6,10)]
g=pk.groupby('st').apply(lambda q: pd.Series(dict(obs=q.n.sum(),exp0=q.l0.sum(),ndays=len(q))))
g['ratio']=g.obs/g.exp0; print(g.round(2).to_string())
lm=dict(zip(days.dn,days.lm)); l0=dict(zip(days.dn,days.l0)); obsd=dict(zip(days.dn,days.n))
def tally(sub,rate):
    a=b=0.0
    for D in sub.dn:
        a+=sum(rate.get(D+L,0) for L in range(1,8)); b+=sum(rate.get(D-L,0) for L in range(1,8))
    return a,b
rng=np.random.default_rng(9401)
dnarr=days.dn.values
for lab,sub in [('NA west of 75W',na[na.lon<=-75]),('all NA',na),('NA east of 75W',na[na.lon>-75])]:
    oa,ob=tally(sub,obsd)
    out=[f'{lab} n={len(sub)} obs after {oa:.0f} before {ob:.0f}']
    for nm,rate,mu in [('noMJO',l0,days.l0.values),('MJO',lm,days.lm.values)]:
        ea,eb=tally(sub,rate)
        sims=[]
        for _ in range(4000):
            sim=dict(zip(dnarr,rng.poisson(mu))); sims.append(tally(sub,sim))
        sims=np.array(sims)
        out.append(f'  {nm}: after {oa:.0f}/{ea:.1f}={oa/ea:.2f} P<= {np.mean(sims[:,0]<=oa):.4f} | before {ob:.0f}/{eb:.1f}={ob/eb:.2f} P<= {np.mean(sims[:,1]<=ob):.3f} P>= {np.mean(sims[:,1]>=ob):.3f}')
    print('\n'.join(out),flush=True)
days[['dn','y','m','st','n','lm','l0']].to_csv(N+'cycle94/ep_days.csv',index=False)
