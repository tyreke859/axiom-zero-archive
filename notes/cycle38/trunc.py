
import numpy as np, pickle
seqs=pickle.load(open('../cycle37/seqs.pkl','rb'))
def H(k): return np.sum(1/np.arange(1,int(k)+1))
rng=np.random.default_rng(5)
def emax_trunc(n,Mc0,Mup,b):
    # E[max of n iid draws from GR on [Mc0, Mup)], Mc0 = Mc-0.05 (continuous approx)
    beta=b*np.log(10); F=lambda m:(1-np.exp(-beta*(m-Mc0)))/(1-np.exp(-beta*(Mup-Mc0)))
    g=np.linspace(Mc0,Mup,4001); return Mc0+np.trapezoid(1-F(g)**n,g)
for Mc in [5.0,5.3,5.8]:
    S=[(Mm,ma[ma>=Mc-1e-9]) for Mm,ma,*_ in seqs]
    allx=np.concatenate([x for _,x in S]); b=np.log10(np.e)/(allx.mean()-(Mc-0.05))
    R=[]
    for Mm,x in S:
        if len(x)==0: continue
        pu=(Mc-0.05)+H(len(x))/(b*np.log(10)); pt=emax_trunc(len(x),Mc-0.05,Mm,b)
        R.append((Mm,x.max(),pu,pt))
    R=np.array(R)
    for j,lab in [(2,'untrunc'),(3,'trunc<Mm')]:
        d=R[:,j]-R[:,1]   # obs gap - pred gap
        bins=[]
        for lo,hi in [(7.0,7.6),(7.6,8.0),(8.0,9.5)]:
            s=(R[:,0]>=lo)&(R[:,0]<hi); bins.append(f"{d[s].mean():+.2f}±{d[s].std()/np.sqrt(s.sum()):.2f}")
        bs=[np.polyfit(R[k,0],d[k],1)[0] for k in (rng.integers(0,len(R),len(R)) for _ in range(500))]
        print(f"Mc {Mc} b {b:.2f} {lab}: obs-pred gap "+" | ".join(bins)+f"; mean {d.mean():+.3f}; slope vs Mm {np.polyfit(R[:,0],d,1)[0]:+.3f} [{np.percentile(bs,2.5):+.2f},{np.percentile(bs,97.5):+.2f}]")
