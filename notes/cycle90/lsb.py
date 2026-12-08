# LS-B global M>=7 trigger shell; also LS-C undeclustered core (prereg.md)
import numpy as np, pandas as pd
def hav(a1,o1,a2,o2):
    a1,o1,a2,o2=map(np.radians,(a1,o1,a2,o2))
    return 2*6371*np.arcsin(np.sqrt(np.sin((a2-a1)/2)**2+np.cos(a1)*np.cos(a2)*np.sin((o2-o1)/2)**2))
q=pd.read_csv('/workspace/axiom-zero/notes/cycle83/usgs_m7_1900_2026.csv')
q['tt']=pd.to_datetime(q.time,utc=True,format='ISO8601'); q=q[(q.tt>='1973-01-01')&(q.tt<'2026-01-01')&(q.mag>=7)].sort_values('tt').reset_index(drop=True)
t=((q.tt-pd.Timestamp('1973-01-01',tz='UTC')).dt.total_seconds()/86400).values; la=q.latitude.values; lo=q.longitude.values; m=q.mag.values
n=len(q); print('M>=7 1973-2025:',n)
D=hav(la[:,None],lo[:,None],la[None,:],lo[None,:]); DT=t[None,:]-t[:,None]  # DT[i,j]=t_j-t_i
keep=np.ones(n,bool)
for j in range(n):
    after=(D[:,j]<1000)&(DT[:,j]>0)&(DT[:,j]<365)&(m>=m[j])     # earlier event i with m_i>=m_j within 1 yr
    fore=(D[:,j]<1000)&(DT[:,j]<0)&(DT[:,j]>-30)&(m>m[j])      # later larger event within 30 d
    if after.any() or fore.any(): keep[j]=False
print('declustered kept',keep.sum())
def run(idx,R0,R1,T,B=5000,seed=9003,lab=''):
    rng=np.random.default_rng(seed); tt=t[idx]; Dd=D[np.ix_(idx,idx)]; iu=np.triu_indices(len(idx),1); dd=Dd[iu]; sel=(dd>=R0)&(dd<R1)
    def c(tp): return np.sum(sel&(np.abs(tp[iu[1]]-tp[iu[0]])<T))
    obs=c(tt); sims=np.array([c(rng.permutation(tt)) for _ in range(B)])
    print(f'{lab} {R0}-{R1} km |dt|<{T} d: obs {obs} perm {sims.mean():.2f} ratio {obs/sims.mean():.2f} P(>=) {np.mean(sims>=obs):.4f} P(<=) {np.mean(sims<=obs):.4f}',flush=True)
K=np.where(keep)[0]; A=np.arange(n)
run(K,1000,3000,30,lab='LS-B declustered')
run(K,0,1000,30,lab='declustered')
run(K,3000,1e9,30,lab='declustered')
run(K,1000,3000,7,lab='declustered')
run(A,0,1000,30,lab='LS-C undeclustered')
run(A,1000,3000,30,lab='undeclustered')
