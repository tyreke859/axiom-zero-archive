# POST HOC (not registered): dependence between ComCat Mw and GCMT match; magSource of Mw
import csv,glob,numpy as np,collections
from scipy.stats import chi2
D=np.load('arrays.npz',allow_pickle=True); hit=np.load('gcmt_hit.npy')
TS,LAT,LON,MAG,Y,NET,MAIN,UT,LT,YR=[D[k] for k in ['TS','LAT','LON','MAG','Y','NET','MAIN','UT','LT','YR']]
src=collections.Counter()
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle100/glob_*.csv')):
    for r in csv.DictReader(open(f)):
        if r['type']=='earthquake' and r['net']=='us' and r['mag'] and 5.0<=float(r['mag'])<5.5 and r['magType'].lower().startswith('mw'):
            src[(r['magType'].lower(),r['magSource'].lower())]+=1
print('Mw magType/magSource M5.0-5.5 us (2000-2025):',src.most_common(8))
s=(NET=='us')&(MAG>=5.0-1e-9)&(MAG<5.5-1e-9)&(YR<=2020)
print('Mw share | GCMT matched %.3f  unmatched %.3f'%(Y[s&(hit==1)].mean(),Y[s&(hit==0)].mean()))
for lab,ss in [('matched',s&(hit==1)),('unmatched',s&(hit==0))]:
    pm=LT[ss]>=12; print(f'  {lab}: n {ss.sum()} Mw PM {Y[ss][pm].mean():.4f} AM {Y[ss][~pm].mean():.4f}')
# morning (3-9h) vs rest, combined across the two outcomes, by era
for a,b in [(2000,2006),(2007,2013),(2014,2020),(2021,2025)]:
    ss=(NET=='us')&(MAG>=5.0-1e-9)&(MAG<5.5-1e-9)&(YR>=a)&(YR<=b)
    mo=(LT[ss]>=3)&(LT[ss]<9)
    g='' if b>2020 else f' gcmt morning {hit[ss][mo].mean():.3f} rest {hit[ss][~mo].mean():.3f}'
    print(f'  {a}-{b}: n {ss.sum()} Mw morning(3-9) {Y[ss][mo].mean():.3f} rest {Y[ss][~mo].mean():.3f}'+g)
