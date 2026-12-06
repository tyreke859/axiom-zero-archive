
import numpy as np, pickle
seqs=pickle.load(open('../cycle37/seqs.pkl','rb'))
def H(k): return np.sum(1/np.arange(1,int(k)+1))
for Mc in [5.0,5.3,5.5,5.8]:
    m=np.concatenate([ma for _,ma,_,_,_ in seqs]); t=np.concatenate([np.array(mta).astype(str) for *_,mta in seqs])
    out=[]
    for lab,sel in [('all',np.ones(len(m),bool)),('mb',t=='mb'),('mw*',np.char.startswith(t,'mw'))]:
        x=m[sel&(m>=Mc-1e-9)]; bb=np.log10(np.e)/(x.mean()-(Mc-0.05)); out.append(f"{lab} b {bb:.2f} (n {len(x)}, ±{bb/np.sqrt(len(x)):.2f})")
    print(f"Mc {Mc}: "+"; ".join(out))
# residual vs H_n at Mc 5.0 with b=1.12, and the b that zeroes slope of residual vs H_n
Mc=5.0
R=[(Mm,ma[ma>=Mc-1e-9].max(),(ma>=Mc-1e-9).sum()) for Mm,ma,*_ in seqs if (ma>=Mc-1e-9).any()]
R=np.array(R); Hn=np.array([H(k) for k in R[:,2]])
for b in [1.12,1.05,1.0,0.95,0.9]:
    res=R[:,1]-((Mc-0.05)+Hn/(b*np.log(10)))
    sl=np.polyfit(Hn,res,1); sm=np.polyfit(R[:,0],res,1)[0]
    hi=R[:,0]>=8
    print(f"b {b}: mean res(obs max - pred) {res.mean():+.3f}, slope vs H_n {sl[0]:+.3f}, slope vs Mmain {sm:+.3f}, M>=8 {res[hi].mean():+.2f}, M<7.6 {res[R[:,0]<7.6].mean():+.2f}")
