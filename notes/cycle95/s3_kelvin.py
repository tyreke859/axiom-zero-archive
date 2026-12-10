import numpy as np, pandas as pd, h5py, warnings, sys
warnings.filterwarnings('ignore')
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle95')
f=h5py.File('/workspace/axiom-zero/notes/cycle95/olr.day.mean.nc','r')
print(list(f.keys()))
lat=f['lat'][:]; lon=f['lon'][:]; tm=f['time'][:]
v=f['olr']; print(v.shape, dict(v.attrs).get('units'), {k:v.attrs[k] for k in v.attrs if k in ('scale_factor','add_offset','missing_value','_FillValue')})
print('time units', f['time'].attrs.get('units'), tm[:2])
units=f['time'].attrs['units'].decode() if isinstance(f['time'].attrs['units'],bytes) else f['time'].attrs['units']
base=pd.Timestamp(units.split('since')[1].strip()[:19])
mult={'hours':'h','days':'D'}[units.split()[0]]
dates=base+pd.to_timedelta(tm,unit=mult)
sel=(dates>=pd.Timestamp('1979-01-01'))&(dates<=pd.Timestamp('2023-12-31'))
li=np.where(np.abs(lat)<=15.01)[0]
raw=v[np.where(sel)[0][0]:np.where(sel)[0][-1]+1, li.min():li.max()+1, :].astype(float)
sf=float(v.attrs.get('scale_factor',1)); ao=float(v.attrs.get('add_offset',0)); raw=raw*sf+ao
mv=v.attrs.get('missing_value',None)
L=lat[li.min():li.max()+1]; D=dates[sel]
print('subset',raw.shape,'lat',L[0],L[-1],'dates',D[0].date(),D[-1].date(),'range',raw.min(),raw.max())
assert np.all(np.diff(D.values).astype('timedelta64[D]').astype(int)==1)
# symmetric component
sym=np.empty_like(raw)
for j,la in enumerate(L):
    jj=int(np.argmin(np.abs(L+la))); sym[:,j,:]=0.5*(raw[:,j,:]+raw[:,jj,:])
sym=sym-sym.mean(axis=0)
nt,nl=sym.shape[0],sym.shape[2]
fr=np.fft.fftfreq(nt,d=1.0)          # cycles/day
kk=np.fft.fftfreq(nl,d=1.0/nl)       # planetary zonal wavenumber
F,K=np.meshgrid(fr,kk,indexing='ij')
a=6.371e6; g=9.81
cmin,cmax=np.sqrt(g*8),np.sqrt(g*90)
fK=lambda c: c*np.abs(K)/(2*np.pi*a)*86400
east=(np.sign(F)*np.sign(K)<0)
mask=east&(np.abs(K)>=1)&(np.abs(K)<=14)&(np.abs(F)>=1/20)&(np.abs(F)<=1/2.5)&(np.abs(F)>=fK(cmin))&(np.abs(F)<=fK(cmax))
filt=np.empty_like(sym)
for j in range(sym.shape[1]):
    filt[:,j,:]=np.real(np.fft.ifft2(np.fft.fft2(sym[:,j,:])*mask))
lj=np.where((L>=-0.01)&(L<=10.01))[0]; lo=np.where((lon>=259.9)&(lon<=270.1))[0]
print('box lats',L[lj],'lons',lon[lo])
s=filt[:,lj,:][:,:,lo].mean(axis=(1,2))
sd=s.std(); print('kelvin series sd (W/m2)',round(sd,2))
kw=np.where(s<-sd,1,np.where(s>sd,2,0))
out=pd.DataFrame({'dn':(D-pd.Timestamp('1900-01-01')).days,'kw':kw,'kv':s})
out.to_csv('/workspace/axiom-zero/notes/cycle95/kelvin_100W.csv',index=False)
# propagation sanity: lag correlation between 120W and 90W filtered series (eastward => 120W leads)
l1=np.where(np.abs(lon-240)<0.1)[0][0]; l2=np.where(np.abs(lon-270)<0.1)[0][0]
a1=filt[:,lj,l1].mean(1); a2=filt[:,lj,l2].mean(1)
cc={lag:np.corrcoef(a1[:-lag or None] if lag>0 else a1, a2[lag:] if lag>0 else a2)[0,1] for lag in range(0,5)}
print('corr(120W at t, 90W at t+lag):',{k:round(v,2) for k,v in cc.items()})
import s1
o=s1.o
res,days,fits,trig=s1.run(1979,2023,extra_cols=('st','kw'),days_extra=out[['dn','kw']],label='S3 W75 MJO+Kelvin')
# what does the 'noMJO'/'MJO' labelling mean here: noMJO = year+harmonics only; MJO = MJO+Kelvin
res2,days2,fits2,_=s1.run(1979,2023,extra_cols=('st',),days_extra=out[['dn','kw']],label='S3 ref W75 MJO only',quiet=False)
d=days; d['mu0']=fits['noMJO']
pk=d[d.m.between(6,10)]
print('Kelvin sanity (Jun-Oct obs/exp under year+season model) by state 0 neutral 1 active 2 suppressed:')
print(pk.groupby('kw').apply(lambda q: pd.Series(dict(obs=q.n.sum(),exp=q.mu0.sum(),r=q.n.sum()/q.mu0.sum(),days=len(q)))).round(2).to_string())
import statsmodels.api as sm
from scipy.stats import chi2
X1=s1.design(d,['st']); X2=s1.design(d,['st','kw'])
f1=sm.GLM(d.n.values,X1.values,family=sm.families.Poisson()).fit(); f2=sm.GLM(d.n.values,X2.values,family=sm.families.Poisson()).fit()
print('LR Kelvin given MJO',round(f1.deviance-f2.deviance,1),'df',f2.df_model-f1.df_model,'P',chi2.sf(f1.deviance-f2.deviance,f2.df_model-f1.df_model))
# Kelvin state composite on lag days after W75 NA geneses
kwd=dict(zip(out.dn,out.kw)); kvd=dict(zip(out.dn,out.kv))
for Ls,lab in ((range(1,8),'after 1-7'),(range(-7,0),'before 1-7'),(range(0,1),'day 0')):
    vals=[kvd[D+Lg] for D in trig.dn for Lg in Ls if D+Lg in kvd]
    print('mean Kelvin OLR anomaly at 100-90W',lab,round(np.mean(vals),2),'n',len(vals))
