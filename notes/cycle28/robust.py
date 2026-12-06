# robustness of S2 (Moby-Dick): seeds and smoothing window
import numpy as np, sys
sys.argv=['x']; exec(open('simon.py').read().split('for fn in sys.argv')[0])
w = load('../cycle27/pg2701.txt'); N=len(w)
seen=set(); isnew=np.zeros(N,bool)
for i,x in enumerate(w):
    if x not in seen: isnew[i]=True; seen.add(x)
cs=np.concatenate([[0],np.cumsum(isnew)]); idx=np.arange(N)
for k in (500,2000,8000):
    lo=np.maximum(0,idx-k//2); hi=np.minimum(N,idx+k//2); an=(cs[hi]-cs[lo])/(hi-lo)
    for seed in (1,2,3):
        rng=np.random.default_rng(seed)
        stats(simon(N, rng.random(N)<an, rng), f"S2 k={k} seed={seed}")
a=isnew.mean()
for seed in (1,2,3):
    rng=np.random.default_rng(seed); stats(simon(N, rng.random(N)<a, rng), f"S1 seed={seed}")
