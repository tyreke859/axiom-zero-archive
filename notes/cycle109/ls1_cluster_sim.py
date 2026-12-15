# LS1 / H41.1: is the T41 strata diagnostic blind to clustering? (cycle109)
import numpy as np, sys
sys.argv=['x']
src=open('/workspace/axiom-zero/notes/cycle108/s1_sim.py').read().split('res={}')[0]
exec(src)
rng=np.random.default_rng(109)
def cworld(N=20000,sa=1.0,sb=1.0):
    sizes=[]; tot=0
    while tot<N:
        s=int(np.floor(rng.pareto(1.3)))+1; s=min(s,2000); sizes.append(s); tot+=s
    sizes=np.array(sizes); C=len(sizes); cid=np.repeat(np.arange(C),sizes)[:N]
    stc=rng.integers(0,500,C); ac=rng.normal(0,sa,C); bc=rng.normal(0,sb,C)
    fine=stc[cid]; base=rng.normal(0,0.5,500)
    x=(rng.random(N)<sig(ac[cid])).astype(float); y=(rng.random(N)<sig(-1+base[fine]+bc[cid])).astype(float)
    return y,x,fine,cid
rows=[]
for w in range(200):
    y,x,fine,cid=cworld(); d=marg(y,x)
    zn=zstat(y,x,np.zeros(len(y),int)); zf=zstat(y,x,fine); zi=zinj(y,x,fine,d,reps=10)
    # decluster: one random event per cluster
    o=rng.permutation(len(y)); _,k=np.unique(cid[o],return_index=True); k=o[k]
    zd=zstat(y[k],x[k],fine[k])
    rows.append([d,zn,zf,zi,zf/zi if zi!=0 else np.nan,zd,len(k)])
R=np.array(rows)
fp_n=np.abs(R[:,1])>1.96; fp_f=np.abs(R[:,2])>1.96; fp_d=np.abs(R[:,5])>1.96
print('worlds',len(R),'median clusters',np.median(R[:,6]))
print(f'FPR marginal {fp_n.mean():.3f}  within-fine event-level {fp_f.mean():.3f}  declustered {fp_d.mean():.3f}')
sel=fp_f
print(f'among within-fine false positives (n={sel.sum()}): r median {np.nanmedian(R[sel,4]):.2f} IQR {np.nanpercentile(R[sel,4],25):.2f}..{np.nanpercentile(R[sel,4],75):.2f}; frac r>=0.7 {(R[sel,4]>=0.7).mean():.2f}')
sel=fp_n
print(f'among marginal false positives (n={sel.sum()}): r median {np.nanmedian(R[sel,4]):.2f}; frac r>=0.7 {(R[sel,4]>=0.7).mean():.2f}')
print('sd of z: marginal',R[:,1].std().round(2),'fine',R[:,2].std().round(2),'decl',R[:,5].std().round(2))
