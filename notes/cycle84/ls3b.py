# LS3c: Bendick&Bilham-style smoothing (10-yr running means) of LOD rate and quake counts, 1963-2025; lags 0..8 (LOD leads)
import numpy as np
from couple import get, lagcorr, rng, phase_surr
Q=get('Quakes_M7_decl'); L=get('LOD'); dL={y:L[y]-L[y-1] for y in L if y-1 in L}
ys=range(1963,2026); a=np.array([dL[y] for y in ys]); b=np.array([Q[y] for y in ys])
sm=lambda v: np.convolve(v,np.ones(10)/10,'valid')
lags=list(range(0,9)); r=lagcorr(sm(a),sm(b),lags); i=np.argmax(np.abs(r))
S=np.array([np.abs(lagcorr(sm(phase_surr(a)),sm(b),lags)).max() for _ in range(5000)])
print('smoothed r by lag',np.round(r,2).tolist(),'best',lags[i],round(r[i],3),'p',(S>=abs(r[i])).mean())
