
import numpy as np
exec(open('phase.py').read().split('# Gardner')[0].replace("for lab,s,exp","for lab,s,exp in []:#"))
rng=np.random.default_rng(7)
# GK forward declustering again, recording cluster id = mainshock index
o=np.argsort(-M,kind='stable'); cid=-np.ones(len(M),int)
ts=np.argsort(J); Js=J[ts]
def dist(i,idx):
    c=np.sin(LA[i])*np.sin(LA[idx])+np.cos(LA[i])*np.cos(LA[idx])*np.cos(LO[idx]-LO[i])
    return 6371*np.arccos(np.clip(c,-1,1))
for i in o:
    if cid[i]>=0: continue
    cid[i]=i; m=M[i]; L=10**(0.1238*m+0.983); T=10**(0.032*m+2.7389) if m>=6.5 else 10**(0.5409*m-0.547)
    a=np.searchsorted(Js,J[i]); b=np.searchsorted(Js,J[i]+T)
    idx=ts[a:b]; idx=idx[(idx!=i)&(M[idx]<=m)&(cid[idx]<0)]
    if len(idx): cid[idx[dist(i,idx)<=L]]=i
main=(cid==np.arange(len(M)))
print('mainshocks',main.sum(),'(should match 15718)')
# residual clustering among mainshocks: single-linkage within 7 days and 300 km
mi=np.where(main)[0]; mi=mi[np.argsort(J[mi])]
rc=np.arange(len(M))
def find(x):
    while rc[x]!=x: rc[x]=rc[rc[x]]; x=rc[x]
    return x
for a_,i in enumerate(mi):
    k=a_+1
    while k<len(mi) and J[mi[k]]-J[i]<=7:
        if dist(i,np.array([mi[k]]))[0]<=300: rc[find(mi[k])]=find(i)
        k+=1
rcid=np.array([find(x) for x in range(len(M))])
print('mainshock groups after 7d/300km linkage:',len(set(rcid[main])))
def D2(th): return np.cos(th).sum()**2+np.sin(th).sum()**2
def cluster_null(sel,groups,k,n=2000):
    g=groups[sel]; th=k*E[sel]; u,inv=np.unique(g,return_inverse=True)
    obs=D2(th); out=np.empty(n)
    for r in range(n):
        rot=rng.uniform(0,2*np.pi,len(u))[inv]; out[r]=D2(th+rot)
    N=sel.sum(); return obs/N, out.mean()/N, ((out>=obs).sum()+1)/(n+1), len(u)
for lab,sel,grp in [('all (GK clusters)',np.ones(len(M),bool),cid),('decl (7d/300km groups)',main,rcid),('decl M>=7',main&(M>=7),rcid),('decl shallow',main&(Z<70),rcid),('decl deep',main&(Z>=70),rcid)]:
    for k in (1,2):
        r,mn,p,ng=cluster_null(sel,grp,k)
        print(f'{lab:24s} k={k}: N={sel.sum()} groups={ng} D2/N={r:.2f} cluster-null mean D2/N={mn:.2f} iid-Schuster p={np.exp(-r):.3g} cluster-p={p:.3f}')
# amplitude upper bound for decl fortnightly & monthly: a=2|mean e^{ik th}|, 95% upper from cluster bootstrap
for k in (1,2):
    sel=main; th=k*E[sel]; g=rcid[sel]; u,inv=np.unique(g,return_inverse=True)
    zc=np.zeros(len(u),complex); np.add.at(zc,inv,np.exp(1j*th)); 
    bs=[2*abs(zc[rng.integers(0,len(u),len(u))].sum())/sel.sum() for _ in range(2000)]
    print(f'decl k={k}: amp={2*abs(zc.sum())/sel.sum():.4f}, cluster-bootstrap 95th pct {np.percentile(bs,95):.4f}')
