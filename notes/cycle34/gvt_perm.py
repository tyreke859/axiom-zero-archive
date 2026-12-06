
import numpy as np, pandas as pd, sys
rng=np.random.default_rng(34)
d=pd.read_stata('gilovichshooters.dta')
print('players',d.sid.nunique(),'sessions',d.sid_panel.nunique(),'exp',d.exp.unique())
print(d.groupby('sid').agg(n=('make','size'),p=('make','mean'),ns=('sid_panel','nunique'),exp=('exp','first')).to_string())
def counts(M,k=3):
    # M: (R, n) 0/1 array. returns hits/attempts after k hits and after k misses
    R,n=M.shape
    H=np.ones((R,n-k),bool); Mi=np.ones((R,n-k),bool)
    for j in range(k):
        H&=M[:,j:n-k+j]==1; Mi&=M[:,j:n-k+j]==0
    nxt=M[:,k:]
    return (H*nxt).sum(1),H.sum(1),(Mi*nxt).sum(1),Mi.sum(1)
def stat(seqs,R=None,k=3,perm=False):
    # seqs: list of session arrays for one player; streaks don't cross sessions
    tot=None
    for s in seqs:
        s=np.asarray(s,int)
        if perm: M=rng.permuted(np.tile(s,(R,1)),axis=1)
        else: M=s[None,:]
        c=np.array(counts(M,k))
        tot=c if tot is None else tot+c
    hh,nh,hm,nm=tot
    with np.errstate(invalid='ignore',divide='ignore'):
        return hh/nh - hm/nm, hh,nh,hm,nm
R=int(sys.argv[1]) if len(sys.argv)>1 else 20000
k=int(sys.argv[2]) if len(sys.argv)>2 else 3
rows=[];nulls=[]
for sid,g in d.sort_values(['sid','sid_panel','period']).groupby('sid'):
    seqs=[gg.make.values for _,gg in g.groupby('sid_panel')]
    # note: permutation within session (preserves per-session hit counts)
    obs,hh,nh,hm,nm=stat(seqs,k=k)
    nd,_,_,_,_=stat(seqs,R=R,k=k,perm=True)
    rows.append(dict(sid=sid,n=len(g),p=g.make.mean(),phh=float(hh[0]/nh[0]),nh=int(nh[0]),pmm=float(hm[0]/nm[0]),nm=int(nm[0]),D=float(obs[0]),nullmean=np.nanmean(nd),p_perm=np.mean(nd[~np.isnan(nd)]>=obs[0]),nanfrac=np.isnan(nd).mean()))
    nulls.append(nd)
T=pd.DataFrame(rows); print(T.round(3).to_string())
ok=~np.isnan(np.array(nulls)).any(0)
print('perm draws with all players defined',ok.sum())
N=np.array(nulls)[:,ok]
avgobs=T.D.mean(); avgnull=N.mean(0)
print(f'k={k}: mean D obs={avgobs:.4f}; null mean of avg={avgnull.mean():.4f}; corrected={avgobs-avgnull.mean():.4f}; p(avg null>=obs)={np.mean(avgnull>=avgobs):.4f}; null sd={avgnull.std():.4f}')
print('players D>nullmean:',(T.D>T.nullmean).sum(),'/',len(T),' individually p<.05:',(T.p_perm<.05).sum())
# pooled-by-shots version

# sensitivity: leave-one-out on the averaged corrected statistic
defined=T.D.notna().values
Nd=N[defined]; Dd=T.D.values[defined]; sids=T.sid.values[defined]
loo=[]
for i in range(len(Dd)):
    m=np.ones(len(Dd),bool); m[i]=False
    a=Dd[m].mean(); nl=Nd[m].mean(0)
    loo.append((sids[i],a-nl.mean(),np.mean(nl>=a)))
loo=sorted(loo,key=lambda x:-x[2])
print('LOO worst 3 (sid, corrected, p):',[(int(s),round(c,4),round(p,4)) for s,c,p in loo[:3]])
# drop the 5 individually significant players
m=~np.isin(sids,[106,107,109,207,210]); a=Dd[m].mean(); nl=Nd[m].mean(0)
print('drop 5 sig players: corrected',round(a-nl.mean(),4),'p',round(np.mean(nl>=a),4),'n',m.sum())

