
import numpy as np, pickle
seqs=pickle.load(open('seqs.pkl','rb'))
rng=np.random.default_rng(2)
for Mc in [5.0,5.3]:
  b={5.0:1.123,5.3:1.084}[Mc]
  rows=[]
  for Mm,ma,dt,_,_ in seqs:
    x=ma[ma>=Mc-1e-9]; n=len(x)
    if n==0: continue
    H=np.sum(1/np.arange(1,n+1))
    rows.append((Mm,Mm-x.max(),Mm-(Mc-0.05)-H/(b*np.log(10)),n))
  r=np.array(rows); M,obs,pred,n=r.T
  def sl(y,M):
    c=np.polyfit(M,y,1); res=y-np.polyval(c,M); se=np.sqrt(res.var(ddof=2)/((M-M.mean())**2).sum()); return c[0],se
  so,seo=sl(obs,M); sp,sep=sl(pred,M); sd,sed=sl(obs-pred,M)
  bs=[]
  for _ in range(1000):
    k=rng.integers(0,len(M),len(M)); bs.append(np.polyfit(M[k],obs[k],1)[0]-np.polyfit(M[k],pred[k],1)[0])
  print(f"Mc {Mc}: N {len(M)} mean obs {obs.mean():.2f} mean pred {pred.mean():.2f} | slope obs {so:.3f}±{seo:.3f} pred {sp:.3f}±{sep:.3f} diff {sd:.3f}±{sed:.3f} boot95 {np.percentile(bs,2.5):.2f}..{np.percentile(bs,97.5):.2f} | slope log10 n {np.polyfit(M,np.log10(n),1)[0]:.3f}")
  for lo,hi in [(7.0,7.3),(7.3,7.6),(7.6,8.0),(8.0,9.5)]:
    s=(M>=lo)&(M<hi); print(f"   [{lo},{hi}) n {s.sum()} obs {obs[s].mean():.2f} pred {pred[s].mean():.2f} median n {np.median(n[s]):.0f}")
# observed slope SE over all 378 with AS>=4.5
Ms=np.array([s[0] for s in seqs if len(s[1])]); d=np.array([s[0]-s[1].max() for s in seqs if len(s[1])])
c=np.polyfit(Ms,d,1); res=d-np.polyval(c,Ms); print('all-378 slope',round(c[0],3),'se',round(np.sqrt(res.var(ddof=2)/((Ms-Ms.mean())**2).sum()),3))

