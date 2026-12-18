import numpy as np
import f3_white as FW, fu_dupoue as F
W=FW.W
for c in 'SL':
    sub=[w for w in W if w['clade']==c]
    x=np.array([w['lm'] for w in sub]); y=np.array([w['lv'] for w in sub]); g=np.array([w['g2'] for w in sub]); T=np.array([w['T'] for w in sub])
    print('clade',c)
    for u in sorted(set(g)):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=0.3:
            print(f"  {u:15s} n={k.sum()} range={np.ptp(x[k]):.2f} slope={F.ols(x[k],y[k])[1]:.3f} :: "+'; '.join(f"{sub[j]['name']} {sub[j]['m']:.0f}g {sub[j]['T']:.0f}C" for j in np.where(k)[0]))
