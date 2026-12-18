"""Cycle 119 F1: BAS snake data audit — reproduce E156 Serpentes numbers, leave-one-row-out, Tb covariate."""
import numpy as np
exec(open('outlier.py').read().split("sn=[s")[0])
rng=np.random.default_rng(11901)
def ols(x,y,cov=None):
    X=np.column_stack([np.ones(len(x)),x]+([cov] if cov is not None else []))
    return np.linalg.lstsq(X,y,rcond=None)[0]
def within(x,y,g,cov=None,minrange=0.3):
    g=np.array(g); keep=np.zeros(len(x),bool)
    for u in set(g):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=minrange: keep|=k
    if keep.sum()<4: return np.nan,0,0
    u,ii=np.unique(g[keep],return_inverse=True); n=np.bincount(ii)
    xc=x[keep]-(np.bincount(ii,x[keep])/n)[ii]; yc=y[keep]-(np.bincount(ii,y[keep])/n)[ii]
    if cov is None: return float((xc*yc).sum()/(xc*xc).sum()),int(keep.sum()),len(u)
    zc=cov[keep]-(np.bincount(ii,cov[keep])/n)[ii]
    return float(np.linalg.lstsq(np.column_stack([xc,zc]),yc,rcond=None)[0][0]),int(keep.sum()),len(u)
def boot_d(x,y,g,cov=None,B=4000):
    gs=sorted(set(g)); by={u:np.where(np.array(g)==u)[0] for u in gs}; ds=[]
    g=np.array(g)
    for _ in range(B):
        pick=rng.choice(gs,len(gs))
        idx=np.concatenate([by[u] for u in pick]); lab=np.concatenate([[i]*len(by[u]) for i,u in enumerate(pick)])
        bp=ols(x[idx],y[idx],None if cov is None else cov[idx])[1]
        bw,_,_=within(x[idx],y[idx],lab,None if cov is None else cov[idx])
        if not np.isnan(bw): ds.append(bw-bp)
    return np.percentile(ds,[2.5,97.5])
def summ(name,sub,cov=False):
    x=np.array([s[3] for s in sub]); y=np.array([s[4] for s in sub]); g=[s[1] for s in sub]
    c=np.array([s[5] for s in sub]) if cov else None
    bp=ols(x,y,c)[1]; bw,nk,ng=within(x,y,g,c); lo,hi=boot_d(x,y,g,c)
    print(f"{name:48s} n={len(sub):3d} nk={nk:3d} ng={ng:2d} pooled={bp:.4f} within={bw:.4f} d={bw-bp:+.4f} [{lo:+.4f},{hi:+.4f}]")
    return bp,bw
if __name__=='__main__':
    sn=[s for s in S if s[2]=='S']; lz=[s for s in S if s[2]=='L']
    summ('BAS snakes (E156 reproduction)',sn)
    summ('BAS snakes +Tb',sn,True)
    summ('BAS lizards',lz)
    x=np.array([s[3] for s in sn]); y=np.array([s[4] for s in sn]); g=np.array([s[1] for s in sn])
    bp0=ols(x,y)[1]; bw0=within(x,y,g)[0]
    print('\nLeave-one-row-out (snakes):')
    res=[]
    for i in range(len(sn)):
        m=np.arange(len(sn))!=i
        bp=ols(x[m],y[m])[1]; bw=within(x[m],y[m],g[m])[0]
        res.append((bw-bw0,(bw-bp)-(bw0-bp0),sn[i][0],bp,bw))
    for r in sorted(res,key=lambda r:-abs(r[0]))[:8]:
        print(f"  drop {r[2]:28s} within {r[3+1]:.4f} (Δ{r[0]:+.4f})  pooled {r[3]:.4f}  d change {r[1]:+.4f}")
    # qualifying snake genera detail
    print('\nQualifying snake genera:')
    for u in sorted(set(g)):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=0.3:
            b=ols(x[k],y[k])[1]
            print(f"  {u:15s} n={k.sum()} range={np.ptp(x[k]):.2f} slope={b:.3f} :: "+'; '.join(f"{sn[j][0]} {10**x[j]:.0f}g Tb{sn[j][5]:.0f}" for j in np.where(k)[0]))
    # Tb vs mass
    tb=np.array([s[5] for s in sn]); print('\ncorr(Tb, logM) snakes all %.3f'%np.corrcoef(tb,x)[0,1])
    qual=np.zeros(len(sn),bool)
    for u in set(g):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=0.3: qual|=k
    print('corr(Tb, logM) snakes qualifying rows %.3f'%np.corrcoef(tb[qual],x[qual])[0,1])
