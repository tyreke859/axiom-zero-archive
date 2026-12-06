
exec(open('peas2.py').read().split("print('observed")[0])

lo,hi=0.5,10.0
def draw(alpha,rmin):
    rmin=max(rmin,lo)
    if rmin>=hi: return np.nan
    u=rng.random()
    if abs(alpha)<1e-9: return np.exp(np.log(rmin)+u*(np.log(hi)-np.log(rmin)))
    a,b=rmin**(-alpha),hi**(-alpha)
    return (a+u*(b-a))**(-1/alpha)
rows=[]
for sid,(P,lr,k) in enumerate(S):
    n=len(lr)
    if n<3: continue
    for i in range(n):
        for j in range(i+1,n):
            rows.append((sid,abs(lr[j]-lr[i]),np.log10(P[j]/P[i]),1.0 if j==i+1 else 0.0))
R=np.array(rows)
def fit(R):
    X=np.column_stack([np.ones(len(R)),R[:,2],R[:,3]]); return np.linalg.lstsq(X,R[:,1],rcond=None)[0]
b=fit(R); sids=np.unique(R[:,0]); bs=[]
idx={s:np.where(R[:,0]==s)[0] for s in sids}
for _ in range(2000):
    pick=rng.choice(sids,len(sids)); bs.append(fit(R[np.concatenate([idx[s] for s in pick])]))
bs=np.array(bs)
print('pairs',len(R),'coef |dlogP| %.3f (%.3f..%.3f) adjacency %.4f (%.4f..%.4f)'%(b[1],*np.percentile(bs[:,1],[2.5,97.5]),b[2],*np.percentile(bs[:,2],[2.5,97.5])))
# same under power-law nulls
for alpha in [1.0,3.0]:
    cs=[]
    for it in range(200):
        rows=[]
        for sid,(P,lr,k) in enumerate(S):
            if len(lr)<3: continue
            rr=np.log10([draw(alpha,np.sqrt(7.1*p**(1/3)/k)) for p in P])
            if np.any(np.isnan(rr)): continue
            for i in range(len(rr)):
                for j in range(i+1,len(rr)):
                    rows.append((sid,abs(rr[j]-rr[i]),np.log10(P[j]/P[i]),1.0 if j==i+1 else 0.0))
        cs.append(fit(np.array(rows)))
    cs=np.array(cs); print('null alpha',alpha,'|dlogP| coef %.3f adj coef %.4f sd %.4f'%(cs[:,1].mean(),cs[:,2].mean(),cs[:,2].std()))
