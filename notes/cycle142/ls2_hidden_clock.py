#!/usr/bin/env python3
"""E180 LS-2 (H47.2) hidden-clock index Λ(m) and LS-3 (H47.3) nonsense-period placebo calibration."""
import json, numpy as np, csv, datetime, gzip
from scipy import stats, special
B='/workspace/axiom-zero/notes/'
rng=np.random.default_rng(142)
def lam(runs, ms):
    allx=np.concatenate(runs); mu=allx.mean(); v=allx.var()
    out={}
    for m in ms:
        sums=[]
        for r in runs:
            k=len(r)//m
            if k: sums.extend(r[:k*m].reshape(k,m).sum(1))
        sums=np.array(sums)
        if len(sums)>=30: out[m]=float(((sums-m*mu)**2).mean()/(m*v))
    return out, float(np.sqrt(v)/mu), len(allx)
res={}
# geysers
def geyser(fn):
    d=json.load(open(B+'cycle140/data/'+fn))
    t=np.array(sorted({int(e['time']) for e in d if e.get('exact')=='1' and e.get('time')}),dtype=float)
    t=t[t>=1451606400]  # 2016-01-01
    return t
G={}
for name,fn in (('Old Faithful','gt_2_Old_Faithful.json'),('Daisy','gt_4_Daisy.json'),('Grand','gt_13_Grand.json'),('Beehive','gt_1_Beehive.json')):
    t=geyser(fn); G[name]=t
    dt=np.diff(t)/60; med=np.median(dt)
    ok=(dt>0.4*med)&(dt<1.8*med)
    runs=[]; cur=[]
    for x,o in zip(dt,ok):
        if o: cur.append(x)
        else:
            if len(cur)>=2: runs.append(np.array(cur))
            cur=[]
    if len(cur)>=2: runs.append(np.array(cur))
    L,cv,n=lam(runs,[1,2,3,4,6,8,12])
    res[name]=(L,cv,n); print(f'{name}: events {len(t)} median IBE {med:.1f} min, runs {len(runs)}, n_int {n}, CV {cv:.3f}, Λ', {k:round(v,3) for k,v in L.items()})
# hearts
for s in ['Y1','Y2','Y3','Y4','Y5','O1','O2','O3','O4','O5']:
    x=np.loadtxt(B+f'cycle141/data/fantasia_{s}.txt'); x=x[(x>0.3)&(x<2.0)]
    L,cv,n=lam([x],[1,4,16,64,256]); res['RR_'+s]=(L,cv,n)
    print(f'RR {s}: n {n} CV {cv:.3f} Λ', {k:round(v,3) for k,v in L.items()})
# riemann zeros
z=np.loadtxt(B+'cycle70/zeros1')
Nz=z/(2*np.pi)*np.log(z/(2*np.pi*np.e))+7/8
L,cv,n=lam([np.diff(Nz)],[1,4,16,64,100,256,1024]); res['Riemann zeros']=(L,cv,n); print('zeros: CV %.3f'%cv, {k:round(v,4) for k,v in L.items()})
# primes to 2e7
N=20_000_000; sv=np.ones(N+1,bool); sv[:2]=False
for i in range(2,int(N**0.5)+1):
    if sv[i]: sv[i*i::i]=False
p=np.nonzero(sv)[0].astype(float); p=p[p>100]
u=special.expi(np.log(p))  # li(p)
L,cv,n=lam([np.diff(u)],[1,4,16,64,100,256,1024]); res['primes (li-unfolded)']=(L,cv,n); print('primes: CV %.3f'%cv,{k:round(v,4) for k,v in L.items()})
# quakes
tq=[]
for r in csv.DictReader(open(B+'cycle57/usgs_m55_1973_2025.csv')):
    tq.append(datetime.datetime.fromisoformat(r['time'].replace('Z','+00:00')).timestamp())
tq=np.array(sorted(tq)); dq=np.diff(tq)/86400; dq=dq[dq>0]
L,cv,n=lam([dq],[1,4,16,64,100,256,1024]); res['M5.5 quakes']=(L,cv,n); print('quakes: CV %.3f'%cv,{k:round(v,3) for k,v in L.items()})
# P2 verdicts
print('\nP2 table (name, CV, m_max, Λ(m_max))')
cvs=[];ls=[]
for k,(L,cv,n) in res.items():
    mm=max(L); print(f'  {k:22s} CV={cv:.3f} m={mm} Λ={L[mm]:.3f}'); cvs.append(cv); ls.append(L[mm])
print('P2d Spearman(CV, Λ_mmax)=',stats.spearmanr(cvs,ls))
json.dump({k:[v[0],v[1],v[2]] for k,v in res.items()},open(B+'cycle142/ls2_results.json','w'),indent=1)
np.save(B+'cycle142/quake_times.npy',tq)
for k,t in G.items(): np.save(B+'cycle142/geyser_%s.npy'%k.replace(' ','_'),t)
