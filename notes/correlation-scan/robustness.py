# Follow-up checks on the unknown pairs that passed correction in any family (run after scan.py)
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from scipy import stats
import load_all, scan
M,A=load_all.load(); rng=np.random.default_rng(1)
def pair(res,a,b,D):
    idx,x,y=scan.prep(res,a,b,D); mo=np.array([p.month for p in idx]) if res=='monthly' else None
    return idx,scan.deseason(scan.detrend(x),mo),scan.deseason(scan.detrend(y),mo)
def r_at(x,y,k):  # corr(x[t],y[t+k])
    n=len(x); return (stats.pearsonr(x[max(0,-k):n-max(0,k)],y[max(0,k):n-max(0,-k)])[0], stats.spearmanr(x[max(0,-k):n-max(0,k)],y[max(0,k):n-max(0,-k)])[0])
def surr_p(x,y,k,S=5000,spear=False):
    obs=r_at(x,y,k)[1 if spear else 0]; Z=scan.phase_surr(x,S,rng)
    if spear: vals=np.array([r_at(z,y,k)[1] for z in Z[:1000]]); S=1000
    else: vals=scan.lagcorr(Z,y,abs(k))[:, (k+abs(k))]
    return obs,(1+(np.abs(vals)>=abs(obs)).sum())/(S+1)
out=[]
P=lambda *a: (print(*a), out.append(' '.join(str(x) for x in a)))

P('## 1. Europe_BEST vs Quakes_M5.5 (monthly), scan lag -11 = quake counts lead European T by 11 months, r<0')
idx,x,y=pair('monthly','Europe_BEST','Quakes_M5.5',M)
P('pearson, spearman at lag -11:',np.round(r_at(x,y,-11),3),' surrogate p (fixed lag, pearson):',np.round(surr_p(x,y,-11),4))
P('spearman fixed-lag surrogate p:',np.round(surr_p(x,y,-11,spear=True),4))
q=pd.Series(M['Quakes_M5.5']); top=q.sort_values(ascending=False).head(8); P('top quake months:',dict(zip([str(i) for i in top.index],top.values.astype(int))))
for drop in [3,8,20]:
    big=set(q.sort_values(ascending=False).head(drop).index); yy=y.copy(); 
    for i,p in enumerate(idx):
        if p in big: yy[i]=np.median(y)
    P(f'  after replacing top {drop} quake months by median: r(lag-11)=',np.round(r_at(x,yy,-11),3),' surrogate p=',np.round(surr_p(x,yy,-11),4))
for t in ['CET','GISTEMP']:
    i2,x2,y2=pair('monthly',t,'Quakes_M5.5',M); P(f'  same lag with {t}: r=',np.round(r_at(x2,y2,-11),3))
i2,x2,y2=pair('monthly','Europe_BEST','Quakes_M7decl',M); P('  Europe vs declustered M7 at lag -11: r=',np.round(r_at(x2,y2,-11),3))
h=len(x)//2; P('  split halves r(lag-11): first',np.round(r_at(x[:h],y[:h],-11),3),' second',np.round(r_at(x[h:],y[h:],-11),3))

P('\n## 2. PDO vs VolcAOD (monthly), scan lag -9 = aerosol leads PDO by 9 months, r>0 (prewhitened)')
idx,x,y=pair('monthly','PDO','VolcAOD',M)
xw,_=scan.ar_resid(x,24); yw,_=scan.ar_resid(y,24); m=min(len(xw),len(yw)); xw,yw=xw[-m:],yw[-m:]; iw=idx[-m:]
P('prewhitened r(lag-9):',np.round(r_at(xw,yw,-9),3),'  detrended r(lag-9):',np.round(r_at(x,y,-9),3))
for name,(s,e) in {'Krakatau 1883':(1883,1887),'Santa Maria 1902':(1902,1905),'Katmai 1912':(1912,1915),'Agung 1963':(1963,1966),'El Chichon 1982':(1982,1985),'Pinatubo 1991':(1991,1994)}.items():
    keep=np.array([not (s<=p.year<=e) for p in iw]); 
    # zero out excluded window in both residual series (keeps alignment)
    a=xw.copy(); b=yw.copy(); a[~keep]=0; b[~keep]=0
    P(f'  without {name}: r(lag-9)=',np.round(r_at(a,b,-9)[0],3))
yr=np.array([p.year for p in iw]); P('  r(lag-9) pre-1950:',np.round(r_at(xw[yr<1950],yw[yr<1950],-9)[0],3),' post-1950:',np.round(r_at(xw[yr>=1950],yw[yr>=1950],-9)[0],3))
P('  ENSO version, Nino34 vs VolcAOD:'); i3,x3,y3=pair('monthly','Nino34','VolcAOD',M); x3w,_=scan.ar_resid(x3,24); y3w,_=scan.ar_resid(y3,24); mm=min(len(x3w),len(y3w))
P('    prewhitened r at lags -12..-6:',[round(r_at(x3w[-mm:],y3w[-mm:],k)[0],3) for k in range(-12,-5)])

P('\n## 3. AMO vs CO2growth (annual r=0.55 lag 0 prewhitened; monthly high-pass r=0.42): is it just ENSO / global temperature?')
d=pd.DataFrame({k:A[k] for k in ['AMO','CO2growth','Nino34','GISTEMP']}).dropna()
def detr(v): return scan.detrend(np.asarray(v,float))
D=d.apply(detr); 
def partial(a,b,ctrl):
    X=np.column_stack([D[c] for c in ctrl]+[np.ones(len(D))]); ra=D[a][email redacted](X,D[a],rcond=None)[0]; rb=D[b][email redacted](X,D[b],rcond=None)[0]; return stats.pearsonr(ra,rb)
P('  n=',len(D),' r(AMO,CO2g)=',np.round(stats.pearsonr(D.AMO,D.CO2growth),3))
for ctrl in (['Nino34'],['GISTEMP'],['Nino34','GISTEMP']): P('  partial controlling',ctrl,':',np.round(partial('AMO','CO2growth',ctrl),3))

P('\n## 4. PDO vs AtlStorms (annual, r=-0.31 lag -1 detrended; MI flagged): ENSO-mediated?')
d=pd.DataFrame({k:A[k] for k in ['PDO','AtlStorms','Nino34','AMO']}).dropna(); D=d.apply(detr)
P('  1950+ n=',len(D),' r(PDO,Storms) lag0=',np.round(stats.pearsonr(D.PDO,D.AtlStorms),3))
for ctrl in (['Nino34'],['AMO'],['Nino34','AMO']): P('  partial',ctrl,np.round(partial('PDO','AtlStorms',ctrl),3))

P('\n## 5. PDO vs SeaIce_Sep (annual, prewhitened r=-0.49, ice leads PDO by 2 yr; detrended r only -0.28)')
idx,x,y=pair('annual','PDO','SeaIce_Sep',A); P('  detrended r at lags -3..3:',[round(r_at(x,y,k)[0],3) for k in range(-3,4)])

P('\n## 6. VolcAOD vs USBirths (monthly detrended r=0.66, q=0.001): artifact check')
idx,x,y=pair('monthly','VolcAOD','USBirths',M); P('  span',idx[0],idx[-1],' AOD at start/end:',round(M['VolcAOD'][idx[0]],4),round(M['VolcAOD'][idx[-1]],4))
P('  first-differenced r lag -2:',np.round(r_at(np.diff(x),np.diff(y),-2),3))
open('robustness_out.txt','w').write('\n'.join(out))
