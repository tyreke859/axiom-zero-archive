
import numpy as np
d=np.load('series.npy',allow_pickle=True).item()
for fn in ['CALS10k.2','ARCH10k.1','HFM.OL1.A1']:
    t,M,r=d[fn]
    for W in (100,150):
        m=(t>=-6000)&(t+W<=1590)
        idx=np.where(m)[0]
        ch=100*(M[idx+W]/M[idx]-1)
        cur=100*(M[t==1990][0]/M[t==1990-W][0]-1)
        o=np.argsort(ch)[:1]
        # distinct minima: find local minima of ch
        lm=[i for i in range(1,len(ch)-1) if ch[i]<=ch[i-1] and ch[i]<=ch[i+1] and ch[i]<-4]
        print(f"{fn:11s} W={W} -6000..1590: pct {np.percentile(ch,[1,5,50,95,99]).round(2)}, frac<=cur({cur:.2f}) {np.mean(ch<=cur):.4f}, episodes<-4%: {[(int(t[idx[i]]),round(ch[i],1)) for i in lm][:12]}")
    print(fn,'M range -6000..1590: %.2f-%.2f'%(M[(t>=-6000)&(t<=1590)].min(),M[(t>=-6000)&(t<=1590)].max()))
