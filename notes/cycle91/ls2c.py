# LS-2c post hoc: lag profile of cross-basin pairs (>=1500 km) under season-swap null; same-agency vs different-agency pairs
import numpy as np
exec(open('ls2b.py').read().split('rng=np.random')[0].replace("cells=[(0,1500,0,3),(1500,3000,0,3),(3000,1e9,0,3),(0,1500,10,30),(3000,1e9,10,30)]",
 "cells=[(1500,1e9,0,1),(1500,1e9,1,3),(1500,1e9,3,7),(1500,1e9,7,14),(1500,1e9,14,30)]"))
rng=np.random.default_rng(9106); B=500
for A,Bb in [('NA','EP'),('SI','SP'),('NI','WP'),('WP','NA'),('WP','EP'),('NI','SI')]:
    obs=cnt(A,Bb,{y:y for y in Y}); s1=np.array([cnt(A,Bb,{y:rng.choice(Y[Y!=y]) for y in Y}) for _ in range(B)])
    print(f'{A}-{Bb} lags 0-1,1-3,3-7,7-14,14-30 d (>=1500 km): '+'  '.join(f'{obs[k]:.0f}/{s1[:,k].mean():.1f}={obs[k]/s1[:,k].mean():.2f}(P<= {np.mean(s1[:,k]<=obs[k]):.3f})' for k in range(len(cells))),flush=True)
