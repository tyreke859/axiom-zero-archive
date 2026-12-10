import numpy as np, pandas as pd, statsmodels.api as sm, collections
from scipy.stats import chi2, pearsonr
N='/workspace/axiom-zero/notes/'
days=pd.read_csv(N+'cycle94/ep_days.csv')
o=pd.read_csv(N+'cycle94/omi.1x.txt',sep=r'\s+',header=None,names=['y','m','d','pc1','pc2','amp'])
o['date']=pd.to_datetime(dict(year=o.y,month=o.m,day=o.d)); o['dn']=(o.date-pd.Timestamp('1900-01-01')).dt.days
o['oc']=np.floor((np.arctan2(o.pc2,o.pc1)+np.pi)/(np.pi/4)).astype(int).clip(0,7)+1
o['st']=np.where(o.amp>=1,o.oc,0)
amp=dict(zip(o.dn,o.amp)); stt=dict(zip(o.dn,o.st)); octd=dict(zip(o.dn,o.oc))
na=pd.read_csv(N+'cycle92/na_gen.csv'); na['dn']=np.floor(na.d).astype(int); na=na[(na.yr>=1991)&(na.yr<=2025)]
# S1b: finer GLM: year + harmonics + octant x amp-class(3) x month(5..11, other)
days['doy']=pd.to_datetime(days.dn,unit='D',origin='1900-01-01').dt.dayofyear
days['oc']=days.dn.map(octd); days['amp']=days.dn.map(amp)
ac=np.digitize(days.amp,[0.8,1.5]); mo=np.where(days.m.between(5,11),days.m,0)
D=pd.DataFrame({f'{f}{k}':fn(2*np.pi*k*days.doy/365.25) for k in (1,2,3) for f,fn in (('c',np.cos),('s',np.sin))})
D=D.join(pd.get_dummies(days.y,prefix='y',drop_first=True).astype(float))
lab=pd.Series([f'm{a}o{b}a{c}' for a,b,c in zip(mo,days.oc,ac)])
dm=pd.get_dummies(lab).astype(float)
for m in set(mo):
    k=f'm{m}o1a0'
    if k in dm: dm=dm.drop(columns=k)
X=sm.add_constant(D.join(dm)); f=sm.GLM(days.n.values,X.values,family=sm.families.Poisson()).fit()
print('fine GLM deviance',round(f.deviance,1),'df',f.df_model)
lf=dict(zip(days.dn,f.mu)); obsd=dict(zip(days.dn,days.n))
def tally(sub,rate):
    a=b=0.0
    for Dn in sub.dn:
        a+=sum(rate.get(Dn+L,0) for L in range(1,8)); b+=sum(rate.get(Dn-L,0) for L in range(1,8))
    return a,b
w=na[na.lon<=-75]
oa,ob=tally(w,obsd); ea,eb=tally(w,lf); print(f'S1b fine-MJO NA W75: after {oa:.0f}/{ea:.1f}={oa/ea:.2f} before {ob:.0f}/{eb:.1f}={ob/eb:.2f}')
# split NA geneses by MJO state on their day (coarse GLM l=lm)
lm=dict(zip(days.dn,days.lm))
for nm,sub in [('NA W75 active MJO (amp>=1)',w[w.dn.map(amp)>=1]),('NA W75 weak MJO',w[w.dn.map(amp)<1])]:
    oa,ob=tally(sub,obsd); ea,eb=tally(sub,lm); print(f'  {nm} n={len(sub)}: after {oa:.0f}/{ea:.1f}={oa/ea:.2f} before {ob:.0f}/{eb:.1f}={ob/eb:.2f}')
# lag profile day by day for W75 under coarse MJO GLM
prof=[]
for L in list(range(-10,0))+list(range(1,15)):
    ob_=sum(obsd.get(Dn+L,0) for Dn in w.dn); ex=sum(lm.get(Dn+L,0) for Dn in w.dn); prof.append(f'{L}:{ob_:.0f}/{ex:.1f}')
print('  lag profile W75 (L=EPday-NAday):',' '.join(prof))
# LS1: declustered M>=7 by OMI state
q=pd.read_csv(N+'cycle83/usgs_m7_1900_2026.csv'); keep=np.load(N+'cycle83/keepAS.npy'); q=q[keep]
q['dn']=(pd.to_datetime(q.time).dt.tz_localize(None).dt.floor('D')-pd.Timestamp('1900-01-01')).dt.days
q=q[(q.dn>=o.dn.min())&(q.dn<=o.dn.max())&(pd.to_datetime(q.time).dt.year<=2025)]
obs=q.dn.map(stt).value_counts().sort_index()
oo=o[(o.y>=1991)&(o.y<=2025)]; frac=oo.st.value_counts(normalize=True).sort_index()
exp=frac*len(q); c2=((obs-exp)**2/exp).sum()
print('LS1 quakes n',len(q),'chi2',round(c2,2),'P',round(chi2.sf(c2,8),3)); r=(obs/exp); print('  ratio by state',r.round(2).to_dict(),' max/min active',round(r[1:].max()/r[1:].min(),2))
# LS2 solar vs annual OMI amplitude
d=collections.defaultdict(list)
for l in open(N+'cycle82/SN_m_tot_V2.0_fetched20261206.csv'):
    p=l.split(';'); d[int(p[0])].append(float(p[3]))
yrs=np.arange(1991,2026); sn=np.array([np.mean(d[y]) for y in yrs])
am=np.array([oo[oo.y==y].amp.mean() for y in yrs])
djf=np.array([o[((o.y==y)&(o.m<=2))|((o.y==y-1)&(o.m==12))].amp.mean() for y in yrs])
rng=np.random.default_rng(9402)
def surr(x):
    F=np.fft.rfft(x-x.mean()); ph=rng.uniform(0,2*np.pi,len(F)); ph[0]=0
    if len(x)%2==0: ph[-1]=0
    return np.fft.irfft(np.abs(F)*np.exp(1j*ph),len(x))+x.mean()
for nm,v in [('annual',am),('DJF',djf)]:
    rr=pearsonr(sn,v)[0]; nul=np.array([pearsonr(surr(sn),v)[0] for _ in range(5000)])
    print(f'LS2 {nm}: r={rr:.3f} P(|null|>=|r|)={np.mean(np.abs(nul)>=abs(rr)):.3f}')
