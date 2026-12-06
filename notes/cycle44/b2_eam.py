
import numpy as np, glob
from datetime import date
def load(pat):
    rows=[]
    for f in sorted(glob.glob(pat)):
        for ln in open(f):
            p=ln.split()
            if len(p)>=11 and p[0].isdigit() and len(p[0])==4:
                try: rows.append([float(p[4]),float(p[7]),float(p[10])])
                except: pass
    a=np.array(rows); 
    day=np.floor(a[:,0]+1e-9)
    u=np.unique(day)
    # daily mean centred on day (0..21h) -> assign to day+0.5; C04 at 0h; small offset ignored (note)
    m=np.array([a[day==d,1:].mean(0) for d in u])
    return u,m
T=np.load('tide.npz'); mjd=T['mjd']; lodr=T['lodr']; lod=T['lod']
out={}
for c,pat in [('AAM','eam/ESMGFZ_AAM*_20??.asc'),('OAM','eam/ESMGFZ_OAM*_20??.asc'),('HAM','eam/ESMGFZ_HAM*_20??.asc')]:
    u,m=load(pat); out[c]=(u,m); print(c,len(u),u.min(),u.max())
common=sorted(set(out['AAM'][0])&set(out['OAM'][0])&set(out['HAM'][0])&set(mjd))
common=np.array(common)
def get(c,part):  # part 0 mass,1 motion
    u,m=out[c]; idx=np.searchsorted(u,common); return m[idx,part]*86400e3  # ms
comp={f'{c}_{n}':get(c,k) for c in out for k,n in [(0,'mass'),(1,'mot')]}
eam=sum(comp.values())
ix=np.searchsorted(mjd,common); L=lodr[ix]; L0=lod[ix]
# sign check: correlation of detrended (60-d running-mean removed? use raw anomalies) 
def hp(x,w=91): 
    k=np.ones(w)/w; s=np.convolve(x,k,'same'); return (x-s)[w:-w]
r=np.corrcoef(hp(L),hp(eam))[0,1]; b=np.polyfit(hp(eam),hp(L),1)[0]
r2=np.corrcoef(L-L.mean(),eam-eam.mean())[0,1]; b2=np.polyfit(eam,L,1)[0]
print(f'sign check: highpass r={r:.3f} slope={b:.2f}; raw r={r2:.3f} slope={b2:.2f}; n={len(common)} span {common[0]}-{common[-1]}')
def m365(x): return np.convolve(x,np.ones(365)/365,'valid')
mm=common[364:]
def M(y,mo,dd): return (date(y,mo,dd)-date(1858,11,17)).days
def at(c,m): 
    k=np.argmin(abs(mm-m)); return c[k], mm[k]
print('365-d means ending at:   2021-10-21   2022-08-15   2025-10-21   2026-10-21   d(25->26)')
for name,x in [('LOD(total)',L0),('LOD-tide',L),('EAM sum',eam),('LOD-tide-EAM',L-eam)]+list(comp.items()):
    c=m365(x); v=[at(c,M(*d))[0] for d in [(2021,10,21),(2022,8,15),(2025,10,21),(2026,10,21)]]
    print(f'{name:13s}'+''.join(f'{q:+11.3f}' for q in v)+f'{v[3]-v[2]:+11.3f}')
print('last common day', common[-1])
np.savez('eam_daily.npz',mjd=common,eam=eam,lodr=L,**comp)
