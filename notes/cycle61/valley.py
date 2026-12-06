
exec(open('deconv.py').read().split("# intrinsic distribution")[0])
# H24.4: radius-valley straddling. valley taken as 1.75 R_E (Fulton 2017 gap ~1.5-2.0); pairs classed both-below, both-above, straddle
V=np.log10(1.75)
a=[];b=[];cls=[]
for P,lr,k in S:
    for j in range(len(lr)-1):
        a.append(lr[j]);b.append(lr[j+1]);cls.append(int(lr[j]>V)+int(lr[j+1]>V))
a=np.array(a);b=np.array(b);cls=np.array(cls)
print('pairs: both-below %d both-above %d straddle %d'%((cls==0).sum(),(cls==2).sum(),(cls==1).sum()))
for c,nm in [(0,'both below'),(2,'both above')]:
    m=cls==c; print('%s: r_adj %.3f, mean|dlogR| %.3f'%(nm,np.corrcoef(a[m],b[m])[0,1],np.mean(np.abs(a[m]-b[m]))))
# expected fraction straddling if sizes were assigned independently from the multi pool (within-system shuffle across systems)
above=np.concatenate([lr for P,lr,k in S])>V; p=above.mean()
print('frac above valley %.3f; straddle frac obs %.3f vs independent 2p(1-p)=%.3f'%(p,(cls==1).mean(),2*p*(1-p)))
# |dlogP| regression excluding straddling pairs, pairs from >=3 systems, with system bootstrap
rows=[]
for sid,(P,lr,k) in enumerate(S):
    if len(lr)<3: continue
    for i in range(len(lr)):
        for j in range(i+1,len(lr)):
            rows.append((sid,abs(lr[j]-lr[i]),np.log10(P[j]/P[i]),1.0 if j==i+1 else 0.0,(lr[i]>V)!=(lr[j]>V)))
R=np.array(rows,dtype=float)
def fit(R):
    X=np.column_stack([np.ones(len(R)),R[:,2],R[:,3]]); return np.linalg.lstsq(X,R[:,1],rcond=None)[0]
for nm,m in [('all pairs',np.ones(len(R),bool)),('non-straddling',R[:,4]==0)]:
    Rm=R[m]; b0=fit(Rm); sids=np.unique(Rm[:,0]); idx={s:np.where(Rm[:,0]==s)[0] for s in sids}; bs=[]
    for _ in range(1500):
        pick=rng.choice(sids,len(sids)); bs.append(fit(Rm[np.concatenate([idx[s] for s in pick])]))
    bs=np.array(bs)
    print('%s (n=%d): |dlogP| coef %.3f (%.3f..%.3f), adjacency %.4f (%.4f..%.4f)'%(nm,len(Rm),b0[1],*np.percentile(bs[:,1],[2.5,97.5]),b0[2],*np.percentile(bs[:,2],[2.5,97.5])))
# straddle probability vs |dlogP|
for lo_,hi_ in [(0,0.2),(0.2,0.4),(0.4,0.7),(0.7,3)]:
    m=(R[:,2]>=lo_)&(R[:,2]<hi_); print('dlogP %.1f-%.1f: n %d straddle frac %.3f, mean|dlogR| non-straddle %.3f'%(lo_,hi_,m.sum(),R[m,4].mean(),R[m&(R[:,4]==0),1].mean()))

