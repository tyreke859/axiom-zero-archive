
import numpy as np, pickle
seqs=pickle.load(open('../cycle37/seqs.pkl','rb'))
g=0.5772156649
def H(k): return np.sum(1/np.arange(1,int(k)+1))
bins=[(7.0,7.6),(7.6,8.0),(8.0,9.5)]
rng=np.random.default_rng(3)
for Mc in [5.0,5.3,5.8]:
    line=[]
    for lo,hi in bins:
        S=[(Mm,ma[ma>=Mc-1e-9]) for Mm,ma,dt,_,_ in seqs if lo<=Mm<hi]
        allx=np.concatenate([x for _,x in S]); bb=np.log10(np.e)/(allx.mean()-(Mc-0.05))
        # bootstrap over sequences for b
        bs=[]
        for _ in range(300):
            k=rng.integers(0,len(S),len(S)); a=np.concatenate([S[i][1] for i in k]); bs.append(np.log10(np.e)/(a.mean()-(Mc-0.05)))
        S1=[(Mm,x) for Mm,x in S if len(x)>0]
        d=np.array([ (x.max()) - ((Mc-0.05)+H(len(x))/(bb*np.log(10))) for Mm,x in S1])  # pred - obs gap = obs max - pred max
        line.append(f"[{lo},{hi}) b {bb:.2f} [{np.percentile(bs,2.5):.2f},{np.percentile(bs,97.5):.2f}] obs-pred gap {-d.mean():+.2f}±{d.std()/np.sqrt(len(d)):.2f}")
    print(f"Mc {Mc}: "+" | ".join(line))
# early-window missing fraction for M>=8: day-1 counts >=5.0 vs extrapolation from >=6.0 using late b
for Mc,Mh in [(5.0,6.0),(5.0,6.3)]:
    for lo,hi in bins:
        S=[(Mm,ma,dt) for Mm,ma,dt,_,_ in seqs if lo<=Mm<hi]
        late=np.concatenate([ma[(dt>=1)&(ma>=Mc-1e-9)] for _,ma,dt in S]); bl=np.log10(np.e)/(late.mean()-(Mc-0.05))
        e5=sum(((dt<1)&(ma>=Mc-1e-9)).sum() for _,ma,dt in S); e6=sum(((dt<1)&(ma>=Mh-1e-9)).sum() for _,ma,dt in S)
        tot=sum((ma>=Mc-1e-9).sum() for _,ma,dt in S)
        exp5=e6*10**(bl*(Mh-Mc)); miss=max(exp5-e5,0)
        print(f"Mh {Mh} [{lo},{hi}) late b {bl:.2f} day1 n>=Mc obs {e5} vs extrap {exp5:.0f} (from n>={Mh}={e6}); implied missing share of total {miss/(tot+miss):.2f}")
