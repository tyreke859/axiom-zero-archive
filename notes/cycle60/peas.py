
import numpy as np, pandas as pd, sys
rng=np.random.default_rng(60)
d=pd.read_csv('koi.csv')
d=d[(d.koi_disposition!='FALSE POSITIVE')&d.koi_prad.notna()&d.koi_model_snr.notna()&d.koi_period.notna()]
RMAX=float(sys.argv[1]) if len(sys.argv)>1 else 10.0
d=d[(d.koi_prad>0.3)&(d.koi_prad<=RMAX)&(d.koi_model_snr>=7.1)].copy()
d['lr']=np.log10(d.koi_prad)
d['kk']=d.koi_model_snr/(d.koi_prad**2*d.koi_period**(-1/3))
g=d.groupby('kepid')
mult=d[g.kepid.transform('size')>=2].sort_values(['kepid','koi_period'])
print('planets',len(d),'in multis',len(mult),'systems',mult.kepid.nunique())
systems=[(np.log10(s.koi_period.values), s.lr.values, np.median(s.kk.values)) for _,s in mult.groupby('kepid')]
def stats(sys_list):
    a=[];b=[];c=[];e=[];disp=[]
    for lp,lr,k in sys_list:
        n=len(lr)
        for j in range(n-1): a.append(lr[j]);b.append(lr[j+1])
        for j in range(n-2): c.append(lr[j]);e.append(lr[j+2])
    r1=np.corrcoef(a,b)[0,1]; r2=np.corrcoef(c,e)[0,1]
    frac_outer_larger=np.mean(np.array(b)>np.array(a))
    return r1,r2,len(a),len(c),frac_outer_larger
obs=stats(systems); print('observed r_adj %.3f r_skip %.3f nadj %d nskip %d P(outer>inner) %.3f'%obs)
# pools
poolR=d.koi_prad.values; poolP=d.koi_period.values
# detectability weight for pool B: fraction of multi-system stars where a planet of (R,P) would be detected
K=np.array([s[2] for s in systems])
det_frac=np.array([np.mean(K*R**2*P**(-1/3)>=7.1) for R,P in zip(poolR,poolP)])
wB=1/np.clip(det_frac,0.02,None); wB/=wB.sum()
def null(weights,nsim=300):
    out=[]
    for _ in range(nsim):
        new=[]
        for lp,lr,k in systems:
            P=10**lp; rr=[]
            for p in P:
                while True:
                    R=poolR[rng.choice(len(poolR),p=weights)] if weights is not None else poolR[rng.integers(len(poolR))]
                    if k*R**2*p**(-1/3)>=7.1: break
                rr.append(np.log10(R))
            new.append((lp,np.array(rr),k))
        out.append(stats(new))
    return np.array(out)
for name,w in [('A observed pool',None),('B 1/detectability pool',wB)]:
    o=null(w)
    print(name,'null r_adj mean %.3f sd %.3f max %.3f | r_skip mean %.3f sd %.3f | P(outer>inner) %.3f'%(o[:,0].mean(),o[:,0].std(),o[:,0].max(),o[:,1].mean(),o[:,1].std(),o[:,4].mean()))
# within-system permutation (exchangeability test): shuffle order within each system, keep set
perm=[]
for _ in range(2000):
    new=[(lp,rng.permutation(lr),k) for lp,lr,k in systems]
    perm.append(stats(new)[:2])
perm=np.array(perm)
print('within-system shuffle: r_adj mean %.3f sd %.3f, P(>=obs) %.4f; r_skip mean %.3f'%(perm[:,0].mean(),perm[:,0].std(),np.mean(perm[:,0]>=obs[0]),perm[:,1].mean()))
