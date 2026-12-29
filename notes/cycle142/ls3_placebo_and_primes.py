#!/usr/bin/env python3
"""E180 LS-3 (H47.3) Moon/tide as universal placebo; LS-2b decisive test: prime-count Fano vs Montgomery-Soundararajan; common-m Λ comparison."""
import numpy as np, json
from scipy import stats
B='/workspace/axiom-zero/notes/cycle142/'
rng=np.random.default_rng(1420)
data={'M5.5 quakes':np.load(B+'quake_times.npy')}
for k in ('Old_Faithful','Daisy','Grand','Beehive'): data[k]=np.load(B+'geyser_%s.npy'%k)
def ray(t_days,P):
    ph=2*np.pi*(t_days/P); N=len(t_days); return (np.cos(ph).sum()**2+np.sin(ph).sum()**2)/N
def nonsense(lo,hi,excl,n=300):
    out=[]
    while len(out)<n:
        P=rng.uniform(lo,hi)
        if all(abs(P-e)>w for e,w in excl): out.append(P)
    return np.array(out)
ann=[(365.2422/k,0.3) for k in range(9,19)]
excl_long=[(27.3217,1.5),(27.5546,1.5),(29.5306,1.5)]+ann
excl_short=[(12.0,0.02),(11.9672,0.02),(12.4206,0.02),(12.6583,0.02),(11.0,0.02),(13.0,0.02),(12.5,0.01),(14.0,0.02)]
PL=nonsense(20,40,excl_long); PS=nonsense(11,14,excl_short)/24
out={}
for name,t in data.items():
    td=t/86400.0
    zl=np.array([ray(td,P) for P in PL]); zs=np.array([ray(td,P) for P in PS])
    zmoon=ray(td,29.530589); zm2=ray(td,12.4206012/24); zs2=ray(td,0.5)
    fprL=np.mean(np.exp(-zl)<0.05); fprS=np.mean(np.exp(-zs)<0.05)
    rL=np.mean(zl>=zmoon); rS=np.mean(zs>=zm2)
    out[name]=dict(N=len(td),fpr_20_40d=float(fprL),fpr_11_14h=float(fprS),Zmoon=float(zmoon),p_naive_moon=float(np.exp(-zmoon)),rank_moon=float(rL),
                   ZM2=float(zm2),p_naive_M2=float(np.exp(-zm2)),rank_M2=float(rS),Z_S2_12h=float(zs2),medZ_long=float(np.median(zl)),medZ_short=float(np.median(zs)))
    print(name,{k:(round(v,4) if isinstance(v,float) else v) for k,v in out[name].items()})
# daily declustering control for quakes: keep first event per 3-day window to suppress aftershocks
tq=np.sort(data['M5.5 quakes']/86400); keep=[tq[0]]
for x in tq[1:]:
    if x-keep[-1]>3: keep.append(x)
keep=np.array(keep); zl=np.array([ray(keep,P) for P in PL]); zmoon=ray(keep,29.530589)
print('quakes 3-day declustered N',len(keep),'FPR20-40d',np.mean(np.exp(-zl)<0.05).round(3),'Zmoon',round(zmoon,3),'rank',np.mean(zl>=zmoon).round(3))
json.dump(out,open(B+'ls3_results.json','w'),indent=1)

# ---- LS-2b: prime-count Fano factor vs Montgomery-Soundararajan (MS) and Cramer
from math import log
C0=0.5772156649; Bms=1-C0-np.log(2*np.pi)
def primes_in(lo,hi):
    small=np.ones(int(hi**0.5)+2,bool); small[:2]=False
    for i in range(2,int(len(small)**0.5)+1):
        if small[i]: small[i*i::i]=False
    sp=np.nonzero(small)[0]
    seg=np.ones(hi-lo,bool)
    for p in sp:
        s=max(p*p,((lo+p-1)//p)*p)
        seg[s-lo::p]=False
    return np.nonzero(seg)[0]+lo
print('\nLS-2b prime-count Fano (Var/mean of counts in disjoint windows of length H=h*log x)')
rows=[]
for lo,hi in ((10**6,3*10**6),(10**7,3*10**7),(10**8,10**8+2*10**7)):
    pr=primes_in(lo,hi); L=log((lo+hi)/2)
    for h in (4,16,64,256,1024):
        H=int(round(h*L)); nw=(hi-lo)//H
        edges=lo+np.arange(nw+1)*H
        cnt=np.histogram(pr,bins=edges)[0].astype(float)
        mid=(edges[:-1]+edges[1:])/2; expct=H/np.log(mid)
        r=cnt-expct; fano=r.var()/expct.mean()
        se=fano*np.sqrt(2/(nw-1))
        x=(lo+hi)/2; ms=(np.log(x/H)+Bms)/np.log(x); cram=1-1/np.log(x)
        rows.append((lo,h,nw,fano,se,ms,cram))
        print(f'  x~{x:.2e} h={h:5d} H={H:6d} windows={nw:6d} Fano={fano:.4f}±{se:.4f}  MS={ms:.4f}  Cramer={cram:.4f}  (F-MS)/se={(fano-ms)/se:+.2f}')
json.dump(rows,open(B+'ls2b_primes.json','w'))

# ---- common-m comparison of Λ
R=json.load(open(B+'ls2_results.json'))
for m in ('4','12','16'):
    pts=[(v[1],v[0][m]) for k,v in R.items() if m in v[0]]
    if len(pts)>4:
        s=stats.spearmanr([a for a,b in pts],[b for a,b in pts]); print(f'Spearman(CV, Λ({m})) n={len(pts)} rho={s.statistic:.3f} p={s.pvalue:.3g}')
pts=[(v[1],v[0]['4']) for k,v in R.items() if not k.startswith('RR_') and '4' in v[0]]
s=stats.spearmanr([a for a,b in pts],[b for a,b in pts]); print('excluding hearts Λ(4): n',len(pts),'rho',round(s.statistic,3),'p',round(s.pvalue,3))
hy=[(v[1],v[0]['64']) for k,v in R.items() if k.startswith('RR_')]
s=stats.spearmanr([a for a,b in hy],[b for a,b in hy]); print('within hearts Λ(64): rho',round(s.statistic,3),'p',round(s.pvalue,3))
