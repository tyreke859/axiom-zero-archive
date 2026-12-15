import numpy as np
exec(open('/workspace/axiom-zero/notes/cycle109/ls1_cluster_sim.py').read().split('rows=[]')[0])
rng=np.random.default_rng(1091)
for NS in [20,500]:
  for cap in [50,2000]:
    rows=[]
    for w in range(120):
        sizes=[];tot=0
        while tot<20000:
            s=min(int(np.floor(rng.pareto(1.3)))+1,cap); sizes.append(s); tot+=s
        sizes=np.array(sizes); C=len(sizes); cid=np.repeat(np.arange(C),sizes)[:20000]
        stc=rng.integers(0,NS,C); ac=rng.normal(0,1,C); bc=rng.normal(0,1,C); fine=stc[cid]; base=rng.normal(0,0.5,NS)
        x=(rng.random(20000)<sig(ac[cid])).astype(float); y=(rng.random(20000)<sig(-1+base[fine]+bc[cid])).astype(float)
        d=marg(y,x); zf=zstat(y,x,fine); zi=zinj(y,x,fine,d,reps=8)
        o=rng.permutation(20000); _,k=np.unique(cid[o],return_index=True); k=o[k]; zd=zstat(y[k],x[k],fine[k])
        rows.append([zf,zf/zi if zi!=0 else np.nan,zd])
    R=np.array(rows); fp=np.abs(R[:,0])>1.96
    print(f'strata {NS} cap {cap}: FPR within {fp.mean():.3f} sd z {R[:,0].std():.2f}; FP n {fp.sum()} r median {np.nanmedian(R[fp,1]) if fp.any() else np.nan:.2f} frac r>=0.7 {(R[fp,1]>=0.7).mean() if fp.any() else np.nan:.2f}; decl FPR {(np.abs(R[:,2])>1.96).mean():.3f}',flush=True)
