
import numpy as np, pandas as pd, sys, time
rng=np.random.default_rng(35)
d=pd.read_stata('../cycle34/gilovichshooters.dta')
players=[]
for sid,g in d.sort_values(['sid','sid_panel','period']).groupby('sid'):
    players.append((int(sid),g.make.values.astype(int)))
def Dk(M,k):
    R,n=M.shape
    H=np.ones((R,n-k),bool); Mi=np.ones((R,n-k),bool)
    for j in range(k):
        H&=M[:,j:n-k+j]==1; Mi&=M[:,j:n-k+j]==0
    nxt=M[:,k:]
    with np.errstate(invalid='ignore',divide='ignore'):
        return (H*nxt).sum(1)/H.sum(1)-(Mi*nxt).sum(1)/Mi.sum(1)
def analyse(seqs,R,ks=(2,3,4)):
    out={}
    for k in ks:
        obs=np.array([Dk(s[None,:],k)[0] for s in seqs])
        nulls=np.array([Dk(rng.permuted(np.tile(s,(R,1)),axis=1),k) for s in seqs])  # P x R
        mu=np.nanmean(nulls,1); sd=np.nanstd(nulls,1)
        # per-draw averaging over players defined in that draw AND observed-defined
        dfn=~np.isnan(obs)
        Nn=nulls[dfn]
        avg_null=np.nanmean(Nn,0)          # per-draw mean over defined players
        avg_obs=np.nanmean(obs[dfn])
        # alternative centred statistic: mean of (D_i - mu_i), null: mean over defined of (N_i - mu_i)
        cen_obs=np.mean(obs[dfn]-mu[dfn]); cen_null=np.nanmean(Nn-mu[dfn,None],0)
        p_cen=np.mean(cen_null>=cen_obs)
        # overdispersion: sum z^2 over players, null by same draws
        z_obs=(obs[dfn]-mu[dfn])/sd[dfn]; Z=(Nn-mu[dfn,None])/sd[dfn,None]
        S_obs=np.sum(z_obs**2); S_null=np.nansum(Z**2,0)*(dfn.sum()/np.maximum((~np.isnan(Z)).sum(0),1))
        p_S=np.mean(S_null>=S_obs)
        out[k]=dict(cen=cen_obs,p=p_cen,sd=np.std(cen_null),S=S_obs,Snull=np.mean(S_null),pS=p_S,npl=int(dfn.sum()),z=z_obs)
    return out
if __name__=='__main__':
    seqs=[s for _,s in players]
    t=time.time(); o=analyse(seqs,20000)
    for k,v in o.items():
        print(f"k={k} n_players={v['npl']} corrected(centred)={v['cen']:+.4f} p={v['p']:.4f} null sd={v['sd']:.4f} | sum z^2={v['S']:.1f} null mean={v['Snull']:.1f} p_overdisp={v['pS']:.4f}")
    z=o[3]['z']; print('k=3 z: mean %.3f var %.3f; sorted'%(z.mean(),z.var(ddof=1)),np.round(np.sort(z),2))
    print('time',time.time()-t)
