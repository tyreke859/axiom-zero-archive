
import numpy as np, pickle
seqs=pickle.load(open('../cycle37/seqs.pkl','rb'))
def H(k): return np.sum(1/np.arange(1,int(k)+1))
Mc=5.0; b=1.12
rows=[]
for Mm,ma,dt,mtm,mta in seqs:
    if Mm<8: continue
    x=ma>=Mc-1e-9; n=x.sum()
    if n==0: continue
    j=np.argmax(ma); pred=(Mc-0.05)+H(n)/(b*np.log(10))
    frac_mb=np.mean(np.array(mta)[x]=='mb')
    rows.append((ma[j]-pred,Mm,ma[j],str(mta[j]),dt[j],n,frac_mb))
rows.sort(reverse=True)
for r in rows: print(f"res {r[0]:+.2f} Mm {r[1]} maxAS {r[2]} ({r[3]}) t {r[4]:.2f} d n {r[5]} mb-share {r[6]:.2f}")
res=np.array([r[0] for r in rows]); print('mean',res.mean(),'median',np.median(res),'drop top2 mean',np.sort(res)[:-2].mean())
# magnitude type of largest AS by bin, all M
for lo,hi in [(7.0,7.6),(7.6,8.0),(8.0,9.5)]:
    t=[str(mta[np.argmax(ma)]) for Mm,ma,dt,mtm,mta in seqs if lo<=Mm<hi and len(ma)>0]
    print(lo,hi,'largest-AS magType share mb',np.mean([s=='mb' for s in t]).round(2),'mw*',np.mean([s.startswith('mw') for s in t]).round(2))
