"""Cycle 119 F2: independent snake compilation (Dupoue et al. 2017 Table S1) — within-genus vs pooled slopes."""
import csv, numpy as np, collections
from fu_bas_audit import ols, within, boot_d
rng=np.random.default_rng(11902)
rows=list(csv.DictReader(open('dupoue_S1.csv')))
D=[]
for x in rows:
    D.append(dict(sp=x['Species'].strip(), g=x['Species'].split()[0], state=x['Metabolic state'], fm=x['F-M'],
                  m=float(x['Mass (g)']), T=float(x['Ttrial (°C)']), vo2=float(x['VO2 (ml.h-1)']), study=x['Study']))
print('rows',len(D),'species',len(set(d['sp'] for d in D)),'genera',len(set(d['g'] for d in D)))

def species_reduce(data, T0=30, window=(25,35), prefer_smr=True):
    by=collections.defaultdict(list)
    for d in data: by[d['sp']].append(d)
    out=[]
    for sp,L in by.items():
        cand=[d for d in L if window[0]<=d['T']<=window[1]]
        if not cand: continue
        if prefer_smr and any(d['state']=='SMR' for d in cand): cand=[d for d in cand if d['state']=='SMR']
        tbest=min(abs(d['T']-T0) for d in cand); cand=[d for d in cand if abs(abs(d['T']-T0)-tbest)<1e-9]
        # average replicates at that temperature in log space; mass geometric mean
        lm=np.mean([np.log10(d['m']) for d in cand]); lv=np.mean([np.log10(d['vo2']) for d in cand])
        out.append(dict(sp=sp,g=sp.split()[0],lm=lm,lv=lv,T=cand[0]['T'],state=cand[0]['state'],n=len(cand)))
    return out

def report(name,S,extra=None):
    x=np.array([s['lm'] for s in S]); y=np.array([s['lv'] for s in S]); g=[s['g'] for s in S]
    cov=None
    if extra: cov=np.column_stack([np.array([s[e] for s in S],float) for e in extra])
    if cov is not None and cov.shape[1]>1:
        # multiple covariates: extend within manually
        pass
    bp=ols_multi(x,y,cov); bw,nk,ng=within_multi(x,y,g,cov)
    lo,hi=boot_multi(x,y,g,cov)
    print(f"{name:60s} n={len(S):3d} nk={nk:3d} ng={ng:2d} pooled={bp:.4f} within={bw:.4f} d={bw-bp:+.4f} [{lo:+.4f},{hi:+.4f}]")
    return bp,bw,bw-bp,(lo,hi)

def ols_multi(x,y,cov):
    cols=[np.ones(len(x)),x]
    if cov is not None:
        cov=np.atleast_2d(cov.T).T
        cols+= [cov[:,j] for j in range(cov.shape[1])]
    return float(np.linalg.lstsq(np.column_stack(cols),y,rcond=None)[0][1])
def within_multi(x,y,g,cov=None,minrange=0.3):
    g=np.array(g); keep=np.zeros(len(x),bool)
    for u in set(g):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=minrange: keep|=k
    if keep.sum()<4: return np.nan,0,0
    u,ii=np.unique(g[keep],return_inverse=True); n=np.bincount(ii)
    dm=lambda v: v-(np.bincount(ii,v)/n)[ii]
    cols=[dm(x[keep])]
    if cov is not None:
        cov=np.atleast_2d(cov.T).T
        cols+=[dm(cov[keep,j]) for j in range(cov.shape[1])]
    b=np.linalg.lstsq(np.column_stack(cols),dm(y[keep]),rcond=None)[0]
    return float(b[0]),int(keep.sum()),len(u)
def boot_multi(x,y,g,cov=None,B=4000):
    g=np.array(g); gs=sorted(set(g)); by={u:np.where(g==u)[0] for u in gs}; ds=[]
    for _ in range(B):
        pick=rng.choice(gs,len(gs))
        idx=np.concatenate([by[u] for u in pick]); lab=np.concatenate([[i]*len(by[u]) for i,u in enumerate(pick)])
        c=None if cov is None else cov[idx]
        bw,_,_=within_multi(x[idx],y[idx],lab,c)
        if not np.isnan(bw): ds.append(bw-ols_multi(x[idx],y[idx],c))
    return np.percentile(ds,[2.5,97.5])

if __name__=='__main__':
    S=species_reduce(D)
    print('species retained',len(S),'T distribution',collections.Counter(s['T'] for s in S),'state',collections.Counter(s['state'] for s in S))
    report('F2 Dupoue species means, nearest 30C (25-35), SMR preferred',S)
    report('F2 + trial T covariate',S,['T'])
    S2=species_reduce(D,prefer_smr=False)
    report('F2 variant: no SMR preference',S2)
    S3=species_reduce(D,T0=25,window=(20,30))
    report('F2 variant: nearest 25C (20-30)',S3)
    # overlap with BAS qualifying genera
    x=np.array([s['lm'] for s in S]); y=np.array([s['lv'] for s in S]); g=np.array([s['g'] for s in S])
    print('\nQualifying genera in Dupoue:')
    for u in sorted(set(g)):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=0.3:
            print(f"  {u:15s} nsp={k.sum()} range={np.ptp(x[k]):.2f} slope={ols(x[k],y[k])[1]:.3f} :: "+'; '.join(f"{S[j]['sp']} {10**S[j]['lm']:.0f}g {S[j]['T']:.0f}C {S[j]['state']}" for j in np.where(k)[0]))
    # BAS-overlap genera only
    basq={'Boa','Eunectes','Liasis','Liophis','Natrix','Philodryas','Python'}
    keep=[s for s in S if s['g'] in basq or True]
