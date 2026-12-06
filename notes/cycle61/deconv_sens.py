
exec(open('deconv.py').read().split("# intrinsic distribution")[0])
NB=40; edges=np.linspace(np.log10(0.5),1.0,NB+1); wid=edges[1]-edges[0]
obs_h=np.histogram(np.clip(obs_lr,edges[0],edges[-1]-1e-9),edges)[0].astype(float)
def run(thrfun,label,nsim=150):
    thr=np.concatenate([thrfun(P,lr,k) for P,lr,k in S])
    pdet=np.clip((edges[1:][None,:]-np.maximum(edges[:-1][None,:],thr[:,None]))/wid,0,1)
    w=np.ones(NB)/NB
    for it in range(2000):
        q=pdet*w; Z=q.sum(1,keepdims=True); Z[Z==0]=1; e=(q/Z).sum(0); w=w*(obs_h+1e-9)/(e+1e-9); w/=w.sum()
    rs=[]
    for i in range(nsim):
        a=[];b=[];pos=0
        for P,lr,k in S:
            n=len(P); rr=[]
            for j in range(n):
                t=thr[pos+j]; pr=w*pdet[pos+j]
                bb=rng.choice(NB,p=pr/pr.sum()); l=max(edges[bb],t); rr.append(l+rng.random()*(edges[bb+1]-l))
            pos+=n; a+=rr[:-1]; b+=rr[1:]
        rs.append(np.corrcoef(a,b)[0,1])
    print('%-45s null r_adj %.3f ± %.3f max %.3f'%(label,np.mean(rs),np.std(rs),np.max(rs)))
base=lambda P,lr,k: 0.5*np.log10(7.1*P**(1/3)/k)
run(base,'S/N 7.1, k from own planets (baseline)')
run(lambda P,lr,k: base(P,lr,k)+0.5*np.log10(10/7.1),'S/N 10')
run(lambda P,lr,k: base(P,lr,k)+0.5*np.log10(15/7.1),'S/N 15')
# extreme: per-system threshold placed AT the smallest detected planet (P^1/6 scaled) -> max truncation consistent with data
def extreme(P,lr,k):
    c=np.min(lr-np.log10(P)/6); return c+np.log10(P)/6-1e-6
run(extreme,'extreme: threshold = smallest detected planet')

