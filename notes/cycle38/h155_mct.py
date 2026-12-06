
import numpy as np, pickle
seqs=pickle.load(open('../cycle37/seqs.pkl','rb'))
rng=np.random.default_rng(7)
g=0.5772156649
def Hn(n):  # harmonic number, real n
    n=np.asarray(n,float); return np.where(n<50, [np.sum(1/np.arange(1,int(round(k))+1)) if k>=1 else 0 for k in np.atleast_1d(n)], np.log(np.maximum(n,1))+g+1/(2*np.maximum(n,1)))
def run(Mc, off, b=None, dtmin=1e-4):
    # completeness Mc_i = max(Mc, Mm-4.5+off-0.75log10 t); weight 10^{b(Mc_i-Mc)}
    if b is None:
        allas=np.concatenate([s[1][s[1]>=Mc-1e-9] for s in seqs]); b=np.log10(np.e)/(allas.mean()-(Mc-0.05))
    rows=[]
    for Mm,ma,dt,_,_ in seqs:
        t=np.maximum(dt,dtmin)
        mci=np.maximum(Mc, Mm-4.5+off-0.75*np.log10(t))
        keep=ma>=mci-1e-9
        if not (ma>=Mc-1e-9).any(): continue
        nraw=(ma>=Mc-1e-9).sum()
        neff=np.sum(10**(b*(mci[keep]-Mc)))
        mobs=ma.max()
        for n,lab in [(nraw,'raw'),(neff,'eff')]:
            pass
        rows.append((Mm,mobs,nraw,neff))
    R=np.array(rows)
    def pred(n): return np.array([(Mc-0.05)+ (np.sum(1/np.arange(1,int(round(k))+1)) if k<200 else np.log(k)+g+1/(2*k))/(b*np.log(10)) for k in np.maximum(n,1)])
    out={}
    for j,lab in [(2,'raw'),(3,'eff')]:
        d=(R[:,0]-R[:,1])-(R[:,0]-pred(R[:,j]))
        bins=[]
        for lo,hi in [(7.0,7.6),(7.6,8.0),(8.0,9.5)]:
            s=(R[:,0]>=lo)&(R[:,0]<hi); bins.append(f"{d[s].mean():+.2f}±{d[s].std()/np.sqrt(s.sum()):.2f}(n{s.sum()})")
        po=np.polyfit(R[:,0],R[:,0]-pred(R[:,j]),1)[0]
        # bootstrap slope diff
        bs=[]
        for _ in range(500):
            k=rng.integers(0,len(R),len(R)); bs.append(np.polyfit(R[k,0],d[k],1)[0])
        out[lab]=f"{lab}: "+" | ".join(bins)+f" pred slope {po:.3f}, obs-pred slope {np.polyfit(R[:,0],d,1)[0]:+.3f} [{np.percentile(bs,2.5):+.2f},{np.percentile(bs,97.5):+.2f}]"
    med_ratio=np.median(R[R[:,0]>=8,3]/R[R[:,0]>=8,2]); med_lo=np.median(R[R[:,0]<7.6,3]/R[R[:,0]<7.6,2])
    print(f"Mc {Mc} off {off:+.1f} b {b:.2f} neff/nraw median M<7.6 {med_lo:.2f} M>=8 {med_ratio:.2f}")
    for v in out.values(): print('   ',v)
for Mc in [5.0,5.3,5.8]:
    for off in [0.0,0.5,1.0,1.5]:
        run(Mc,off)
