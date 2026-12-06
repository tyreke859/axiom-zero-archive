# Fit simulated Jun-protocol mean work with Jun's Eq.3 form (free intercept, equal weights) and fixed ln2.
import numpy as np, re
pts={}
for fn in ['sim_tau05.out','sim_A0.5.out']:
    for line in open(fn):
        m=re.match(r"A=0.5 tau=([\d.]+): <W>=([\d.]+)±([\d.]+)",line)
        if m: pts.setdefault(float(m[1]),float(m[2]))
taus=np.array(sorted(pts)); W=np.array([pts[t] for t in taus])
print("points:",dict(zip(taus,W)))
X=np.vstack([np.ones_like(taus),1/taus]).T
for sel,name in [(taus>0,'all'),(taus>=1,'tau>=1'),(taus>=2,'tau>=2')]:
    b=np.linalg.lstsq(X[sel],W[sel],rcond=None)[0]
    afix=np.sum((W[sel]-np.log(2))/taus[sel])/np.sum(1/taus[sel]**2)
    print(f"{name}: free fit W_inf={b[0]:.3f}, a={b[1]:.3f}; fixed ln2 a={afix:.3f}")
