
import numpy as np, pickle
seqs=pickle.load(open('seqs.pkl','rb'))
for Mc in [5.0,5.3,5.5,5.8]:
  allas=np.concatenate([s[1][s[1]>=Mc-1e-9] for s in seqs]); b=np.log10(np.e)/(allas.mean()-(Mc-0.05))
  out=[]
  for lo,hi in [(7.0,7.6),(7.6,8.0),(8.0,9.5)]:
    d=[]
    for Mm,ma,dt,_,_ in seqs:
      if not (lo<=Mm<hi): continue
      x=ma[ma>=Mc-1e-9]; n=len(x)
      if n==0: continue
      H=np.sum(1/np.arange(1,n+1)); d.append((Mm-x.max())-(Mm-(Mc-0.05)-H/(b*np.log(10))))
    d=np.array(d); out.append(f"[{lo},{hi}) n {len(d)} obs-pred {d.mean():+.2f}±{d.std()/np.sqrt(len(d)):.2f}")
  print(f"Mc {Mc} b {b:.2f} (nAS {len(allas)}): "+" | ".join(out))

