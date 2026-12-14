import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('s6_comcat.py').read())
from scipy.stats import binomtest
pm=(lt>=12)
d=[]
for Y in range(2000,2026):
    m=yr==Y; d.append(y[m&pm].mean()-y[m&~pm].mean())
d=np.array(d); print('post hoc per-year PM-AM mw share: mean %+.4f, positive %d/26, sign P %.3f'%(d.mean(),(d>0).sum(),binomtest(int((d>0).sum()),26).pvalue))
# crude declustering: drop events with an earlier event of >= magnitude within 7 d and 2 deg (computed on the full us M4.5-5.5 + ignoring bigger events outside this file subset)
lat=None
import csv,glob,datetime as dt
allev=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle100/glob_*.csv')):
    for r in csv.DictReader(open(f)):
        if r['type']!='earthquake' or not r['mag']: continue
        allev.append((dt.datetime.strptime(r['time'][:19],'%Y-%m-%dT%H:%M:%S').timestamp(),float(r['latitude']),float(r['longitude']),float(r['mag'])))
A=np.array(allev); A=A[np.argsort(A[:,0])]
tt=np.array([x.timestamp() for x in t]); la_=[]
# need latitudes for rows: re-read
rows2=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle100/glob_*.csv')):
    for r in csv.DictReader(open(f)):
        if r['type']!='earthquake' or r['net']!='us' or not r['mag']: continue
        m_=float(r['mag'])
        if 4.5<=m_<5.5: rows2.append(float(r['latitude']))
la=np.array(rows2)
idx=np.searchsorted(A[:,0],tt)
keep=np.ones(len(tt),bool)
for i in range(len(tt)):
    j0=np.searchsorted(A[:,0],tt[i]-7*86400)
    S=A[j0:idx[i]]
    if len(S) and np.any((np.abs(S[:,1]-la[i])<2)&(np.abs(((S[:,2]-lon[i]+180)%360)-180)<2)&(S[:,3]>=mag[i])): keep[i]=False
print('declustered keep %d of %d'%(keep.sum(),len(keep)))
k=keep; b0=base[k]; yk=y[k]
d0=logit(b0,yk); dU=logit(np.column_stack([b0,H(ut[k])]),yk); dL=logit(np.column_stack([b0,H(lt[k])]),yk); dUL=logit(np.column_stack([b0,H(ut[k]),H(lt[k])]),yk)
print('declustered: UT|LT LR %.1f P %.3g | LT|UT LR %.1f P %.3g'%(dL-dUL,chi2.sf(dL-dUL,4),dU-dUL,chi2.sf(dU-dUL,4)))
print('declustered mw share LT AM %.4f PM %.4f'%(yk[~pm[k]].mean(),yk[pm[k]].mean()))
